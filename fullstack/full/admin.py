from django.contrib import admin
from .models import UserProfile, ChargingStation, Booking, ContactMessage

@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'phone_number', 'city', 'state', 'created_at']
    list_filter = ['created_at', 'state']
    search_fields = ['user__username', 'user__email', 'phone_number', 'city']
    readonly_fields = ['created_at', 'updated_at']
    
    fieldsets = (
        ('User Information', {
            'fields': ('user',)
        }),
        ('Profile Image', {
            'fields': ('profile_image',)
        }),
        ('Contact Information', {
            'fields': ('phone_number', 'address', 'city', 'state', 'zip_code')
        }),
        ('Personal Information', {
            'fields': ('date_of_birth', 'bio')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

@admin.register(ChargingStation)
class ChargingStationAdmin(admin.ModelAdmin):
    list_display = ['name', 'city', 'state', 'total_slots', 'available_slots', 'price_per_hour', 'is_active']
    list_filter = ['is_active', 'city', 'state']
    search_fields = ['name', 'city', 'address']
    list_editable = ['is_active', 'available_slots']
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'image', 'is_active')
        }),
        ('Location', {
            'fields': ('address', 'city', 'state', 'zip_code', 'latitude', 'longitude')
        }),
        ('Capacity & Pricing', {
            'fields': ('total_slots', 'available_slots', 'price_per_hour')
        }),
        ('Additional Info', {
            'fields': ('amenities',)
        }),
    )

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ['user', 'station', 'booking_date', 'start_time', 'end_time', 'total_price', 'status', 'created_at']
    list_filter = ['status', 'booking_date', 'created_at']
    search_fields = ['user__username', 'station__name', 'vehicle_number']
    list_editable = ['status']
    readonly_fields = ['created_at', 'updated_at']
    
    fieldsets = (
        ('Booking Information', {
            'fields': ('user', 'station', 'status')
        }),
        ('Schedule', {
            'fields': ('booking_date', 'start_time', 'end_time', 'duration_hours')
        }),
        ('Vehicle & Payment', {
            'fields': ('vehicle_number', 'total_price')
        }),
        ('Additional', {
            'fields': ('special_requests', 'created_at', 'updated_at')
        }),
    )

@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'subject', 'is_read', 'created_at']
    list_filter = ['is_read', 'created_at']
    search_fields = ['name', 'email', 'subject', 'message']
    list_editable = ['is_read']
    readonly_fields = ['created_at']
    
    fieldsets = (
        ('Contact Information', {
            'fields': ('name', 'email', 'phone')
        }),
        ('Message', {
            'fields': ('subject', 'message', 'is_read')
        }),
        ('Timestamp', {
            'fields': ('created_at',)
        }),
    )
