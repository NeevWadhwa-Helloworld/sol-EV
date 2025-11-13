from django.core.management.base import BaseCommand
from full.models import ChargingStation

class Command(BaseCommand):
    help = 'Add sample charging stations'

    def handle(self, *args, **kwargs):
        stations_data = [
            {
                'name': 'Sol-EV Meerut Central',
                'address': 'Garh Road, Near City Mall',
                'city': 'Meerut',
                'state': 'Uttar Pradesh',
                'zip_code': '250001',
                'latitude': 28.9845,
                'longitude': 77.7064,
                'total_slots': 15,
                'available_slots': 12,
                'price_per_hour': 80.00,
                'amenities': 'WiFi, Restroom, Cafe, Waiting Area, 24/7 Security',
            },
            {
                'name': 'Sol-EV Meerut Bypass',
                'address': 'Delhi-Meerut Expressway, Partapur',
                'city': 'Meerut',
                'state': 'Uttar Pradesh',
                'zip_code': '250103',
                'latitude': 28.9931,
                'longitude': 77.7085,
                'total_slots': 20,
                'available_slots': 18,
                'price_per_hour': 120.00,
                'amenities': 'Fast Charging, WiFi, Restaurant, Restroom, Parking',
            },
            {
                'name': 'Sol-EV Delhi Connaught Place',
                'address': 'Connaught Place, Block A',
                'city': 'New Delhi',
                'state': 'Delhi',
                'zip_code': '110001',
                'latitude': 28.6315,
                'longitude': 77.2167,
                'total_slots': 25,
                'available_slots': 20,
                'price_per_hour': 100.00,
                'amenities': 'WiFi, Restroom, Shopping Mall, Food Court, Valet',
            },
            {
                'name': 'Sol-EV Ghaziabad Indirapuram',
                'address': 'Ahinsa Khand 2, Indirapuram',
                'city': 'Ghaziabad',
                'state': 'Uttar Pradesh',
                'zip_code': '201014',
                'latitude': 28.6410,
                'longitude': 77.3782,
                'total_slots': 12,
                'available_slots': 10,
                'price_per_hour': 70.00,
                'amenities': 'WiFi, Restroom, Cafe, Covered Parking',
            },
            {
                'name': 'Sol-EV Noida Sector 18',
                'address': 'Atta Market, Sector 18',
                'city': 'Noida',
                'state': 'Uttar Pradesh',
                'zip_code': '201301',
                'latitude': 28.5677,
                'longitude': 77.3210,
                'total_slots': 18,
                'available_slots': 15,
                'price_per_hour': 90.00,
                'amenities': 'WiFi, Restroom, Shopping Complex, Metro Access',
            },
            {
                'name': 'Sol-EV Greater Noida Pari Chowk',
                'address': 'Pari Chowk, Knowledge Park',
                'city': 'Greater Noida',
                'state': 'Uttar Pradesh',
                'zip_code': '201310',
                'latitude': 28.4744,
                'longitude': 77.4943,
                'total_slots': 22,
                'available_slots': 19,
                'price_per_hour': 85.00,
                'amenities': 'Fast Charging, WiFi, Restroom, Food Court, 24/7',
            },
            {
                'name': 'Sol-EV Hapur Highway Station',
                'address': 'NH-9, Hapur Road',
                'city': 'Hapur',
                'state': 'Uttar Pradesh',
                'zip_code': '245101',
                'latitude': 28.7306,
                'longitude': 77.7761,
                'total_slots': 10,
                'available_slots': 8,
                'price_per_hour': 60.00,
                'amenities': 'WiFi, Restroom, Dhaba, Parking',
            },
            {
                'name': 'Sol-EV Muzaffarnagar City',
                'address': 'Delhi Road, Near Bus Stand',
                'city': 'Muzaffarnagar',
                'state': 'Uttar Pradesh',
                'zip_code': '251001',
                'latitude': 29.4727,
                'longitude': 77.7085,
                'total_slots': 8,
                'available_slots': 6,
                'price_per_hour': 55.00,
                'amenities': 'WiFi, Restroom, Waiting Area',
            },
            {
                'name': 'Sol-EV Baghpat Station',
                'address': 'Main Market, Baghpat',
                'city': 'Baghpat',
                'state': 'Uttar Pradesh',
                'zip_code': '250609',
                'latitude': 28.9476,
                'longitude': 77.2189,
                'total_slots': 6,
                'available_slots': 5,
                'price_per_hour': 50.00,
                'amenities': 'WiFi, Restroom, Basic Amenities',
            },
            {
                'name': 'Sol-EV Delhi Dwarka',
                'address': 'Sector 21, Dwarka',
                'city': 'New Delhi',
                'state': 'Delhi',
                'zip_code': '110075',
                'latitude': 28.5521,
                'longitude': 77.0590,
                'total_slots': 20,
                'available_slots': 16,
                'price_per_hour': 95.00,
                'amenities': 'Fast Charging, WiFi, Mall, Metro, Food Court',
            },
        ]

        for data in stations_data:
            station, created = ChargingStation.objects.get_or_create(
                name=data['name'],
                defaults=data
            )
            if created:
                self.stdout.write(self.style.SUCCESS(f'Created: {station.name}'))
            else:
                self.stdout.write(self.style.WARNING(f'Already exists: {station.name}'))

        self.stdout.write(self.style.SUCCESS('\nSuccessfully added all stations!'))
