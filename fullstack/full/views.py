from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.views import PasswordResetView, PasswordResetConfirmView
from django.urls import reverse_lazy
from django.db import models
from .forms import UserRegistrationForm, UserLoginForm, CustomPasswordResetForm, UserProfileForm
from .email_utils import send_registration_email, send_welcome_email

def home(request):
    """Render the Sol-EV homepage"""
    return render(request, 'home.html')

def register_view(request):
    """Handle user registration"""
    if request.user.is_authenticated:
        return redirect('full:home')
    
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            # Send welcome and registration emails in background
            try:
                send_welcome_email(user)
                send_registration_email(user)
                messages.success(request, 'Registration successful! Welcome to Sol-EV. Check your email for confirmation.')
            except Exception as e:
                print(f"Email error: {e}")
                messages.success(request, 'Registration successful! Welcome to Sol-EV.')
            return redirect('full:home')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = UserRegistrationForm()
    
    return render(request, 'auth/register.html', {'form': form})

def login_view(request):
    """Handle user login"""
    if request.user.is_authenticated:
        return redirect('full:home')
    
    if request.method == 'POST':
        form = UserLoginForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f'Welcome back, {user.first_name or user.username}!')
                return redirect('full:home')
        else:
            messages.error(request, 'Invalid username or password.')
    else:
        form = UserLoginForm()
    
    return render(request, 'auth/login.html', {'form': form})

@login_required
def logout_view(request):
    """Handle user logout"""
    logout(request)
    messages.success(request, 'You have been logged out successfully.')
    return redirect('full:home')

@login_required
def profile_view(request):
    """Display user profile"""
    from .models import UserProfile, Booking
    from datetime import date, datetime
    
    # Get or create profile if it doesn't exist
    profile, created = UserProfile.objects.get_or_create(user=request.user)
    
    # Get bookings
    today = date.today()
    now = datetime.now().time()
    
    # Upcoming bookings (future dates or today but future time)
    upcoming_bookings = Booking.objects.filter(
        user=request.user,
        status__in=['pending', 'confirmed']
    ).filter(
        models.Q(booking_date__gt=today) |
        models.Q(booking_date=today, start_time__gt=now)
    ).select_related('station').order_by('booking_date', 'start_time')[:5]
    
    # Previous bookings (past dates or completed/cancelled)
    previous_bookings = Booking.objects.filter(
        user=request.user
    ).filter(
        models.Q(booking_date__lt=today) |
        models.Q(booking_date=today, end_time__lt=now) |
        models.Q(status__in=['completed', 'cancelled'])
    ).select_related('station').order_by('-booking_date', '-start_time')[:5]
    
    # Total bookings count
    total_bookings = Booking.objects.filter(user=request.user).count()
    completed_bookings = Booking.objects.filter(user=request.user, status='completed').count()
    
    context = {
        'profile': profile,
        'upcoming_bookings': upcoming_bookings,
        'previous_bookings': previous_bookings,
        'total_bookings': total_bookings,
        'completed_bookings': completed_bookings,
    }
    
    return render(request, 'profile/profile.html', context)

@login_required
def edit_profile_view(request):
    """Edit user profile"""
    from .models import UserProfile
    # Get or create profile if it doesn't exist
    profile, created = UserProfile.objects.get_or_create(user=request.user)
    
    if request.method == 'POST':
        form = UserProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profile updated successfully!')
            return redirect('full:profile')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = UserProfileForm(instance=profile)
    
    return render(request, 'profile/edit_profile.html', {'form': form})

class CustomPasswordResetView(PasswordResetView):
    form_class = CustomPasswordResetForm
    template_name = 'auth/password_reset.html'
    email_template_name = 'auth/password_reset_email.html'
    subject_template_name = 'auth/password_reset_subject.txt'
    success_url = reverse_lazy('full:password_reset_done')
    
    def form_valid(self, form):
        email = form.cleaned_data['email']
        print(f"Password reset email will be sent to: {email}")
        return super().form_valid(form)
    
class CustomPasswordResetConfirmView(PasswordResetConfirmView):
    template_name = 'auth/password_reset_confirm.html'
    success_url = reverse_lazy('full:password_reset_complete')
    
    def get_form(self, form_class=None):
        form = super().get_form(form_class)
        form.fields['new_password1'].widget.attrs.update({
            'class': 'form-input',
            'placeholder': 'New Password'
        })
        form.fields['new_password2'].widget.attrs.update({
            'class': 'form-input',
            'placeholder': 'Confirm New Password'
        })
        return form


# New page views
def how_it_works(request):
    """How It Works page"""
    return render(request, 'pages/how_it_works.html')

def locations(request):
    """Locations page - show all stations"""
    from .models import ChargingStation
    stations = ChargingStation.objects.filter(is_active=True)
    cities = stations.values_list('city', flat=True).distinct()
    return render(request, 'pages/locations.html', {'stations': stations, 'cities': cities})

def pricing(request):
    """Pricing page"""
    return render(request, 'pages/pricing.html')

def contact(request):
    """Contact Us page with form"""
    from .forms import ContactForm
    from django.core.mail import send_mail
    from django.conf import settings
    
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            contact_msg = form.save()
            # Send email to admin
            try:
                subject = f"New Contact Message: {contact_msg.subject}"
                message = f"""
New contact message received:

Name: {contact_msg.name}
Email: {contact_msg.email}
Phone: {contact_msg.phone}
Subject: {contact_msg.subject}

Message:
{contact_msg.message}

---
Sent from Sol-EV Contact Form
                """
                send_mail(
                    subject,
                    message,
                    settings.EMAIL_HOST_USER,
                    [settings.EMAIL_HOST_USER],
                    fail_silently=False,
                )
                messages.success(request, 'Thank you! Your message has been sent successfully. We will get back to you soon.')
            except Exception as e:
                print(f"Email error: {e}")
                messages.success(request, 'Thank you! Your message has been received.')
            return redirect('full:contact')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = ContactForm()
    
    return render(request, 'pages/contact.html', {'form': form})

def search_stations(request):
    """Search stations by location"""
    from .models import ChargingStation
    
    query = request.GET.get('location', '')
    stations = ChargingStation.objects.filter(is_active=True)
    
    if query:
        stations = stations.filter(
            models.Q(city__icontains=query) |
            models.Q(state__icontains=query) |
            models.Q(address__icontains=query) |
            models.Q(name__icontains=query)
        )
    
    return render(request, 'pages/search_results.html', {'stations': stations, 'query': query})

def station_detail(request, station_id):
    """Station detail page"""
    from .models import ChargingStation
    from django.shortcuts import get_object_or_404
    
    station = get_object_or_404(ChargingStation, id=station_id, is_active=True)
    return render(request, 'pages/station_detail.html', {'station': station})

@login_required
def create_booking(request, station_id):
    """Create a booking for a station"""
    from .models import ChargingStation, Booking
    from .forms import BookingForm
    from django.shortcuts import get_object_or_404
    from datetime import datetime, timedelta
    from decimal import Decimal
    
    station = get_object_or_404(ChargingStation, id=station_id, is_active=True)
    
    if request.method == 'POST':
        form = BookingForm(request.POST)
        charging_speed = request.POST.get('charging_speed', '80')
        
        if form.is_valid():
            booking = form.save(commit=False)
            booking.user = request.user
            booking.station = station
            
            # Validate time
            if booking.end_time <= booking.start_time:
                messages.error(request, 'End time must be after start time!')
                return render(request, 'pages/create_booking.html', {'form': form, 'station': station})
            
            # Check for slot conflicts
            start_datetime = datetime.combine(booking.booking_date, booking.start_time)
            end_datetime = datetime.combine(booking.booking_date, booking.end_time)
            
            # Check if there are overlapping bookings
            overlapping_bookings = Booking.objects.filter(
                station=station,
                booking_date=booking.booking_date,
                status__in=['pending', 'confirmed']
            ).exclude(
                # Exclude bookings that don't overlap
                models.Q(end_time__lte=booking.start_time) | 
                models.Q(start_time__gte=booking.end_time)
            ).count()
            
            # Check if slots are available
            if overlapping_bookings >= station.total_slots:
                messages.error(request, 'Sorry! No slots available for this time. Please choose a different time.')
                return render(request, 'pages/create_booking.html', {'form': form, 'station': station})
            
            # Calculate duration and price based on selected charging speed
            duration = (end_datetime - start_datetime).total_seconds() / 3600
            booking.duration_hours = Decimal(str(duration))
            
            # Use selected charging speed price
            price_per_hour = Decimal(charging_speed)
            booking.total_price = booking.duration_hours * price_per_hour
            booking.status = 'confirmed'
            
            booking.save()
            
            # Update available slots
            if station.available_slots > 0:
                station.available_slots -= 1
                station.save()
            
            messages.success(request, f'Booking confirmed! Total: ₹{booking.total_price}. Duration: {duration:.1f} hours')
            return redirect('full:my_bookings')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = BookingForm()
    
    return render(request, 'pages/create_booking.html', {'form': form, 'station': station})

@login_required
def my_bookings(request):
    """View user's bookings"""
    from .models import Booking
    
    bookings = Booking.objects.filter(user=request.user).select_related('station')
    return render(request, 'pages/my_bookings.html', {'bookings': bookings})

@login_required
def cancel_booking(request, booking_id):
    """Cancel a booking"""
    from .models import Booking
    from django.shortcuts import get_object_or_404
    
    booking = get_object_or_404(Booking, id=booking_id, user=request.user)
    
    if booking.status in ['pending', 'confirmed']:
        booking.status = 'cancelled'
        booking.save()
        
        # Restore available slot (but don't exceed total slots)
        if booking.station.available_slots < booking.station.total_slots:
            booking.station.available_slots += 1
            booking.station.save()
        
        messages.success(request, f'Booking cancelled successfully. Refund: ₹{booking.total_price}')
    else:
        messages.info(request, 'This booking is already cancelled.')
    
    return redirect('full:my_bookings')
