"""
Script to create initial shops in the database
Run: python init_shops.py
"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'shop_system.settings')
django.setup()

from api.models import Shop

shops_data = [
    {'shop_id': '001', 'name': 'Shop 001 - Mombasa Main', 'location': 'Mombasa'},
    {'shop_id': '002', 'name': 'Shop 002 - Nairobi Westgate', 'location': 'Nairobi'},
    {'shop_id': '003', 'name': 'Shop 003 - Kisumu Central', 'location': 'Kisumu'},
    {'shop_id': '004', 'name': 'Shop 004 - Nakuru Plaza', 'location': 'Nakuru'},
    {'shop_id': '005', 'name': 'Shop 005 - Eldoret Market', 'location': 'Eldoret'},
    {'shop_id': '006', 'name': 'Shop 006 - Thika Road', 'location': 'Thika'},
    {'shop_id': '007', 'name': 'Shop 007 - Mombasa Road', 'location': 'Mombasa'},
    {'shop_id': '008', 'name': 'Shop 008 - Westlands', 'location': 'Nairobi'},
    {'shop_id': '009', 'name': 'Shop 009 - Karen', 'location': 'Nairobi'},
    {'shop_id': '010', 'name': 'Shop 010 - Rongai', 'location': 'Nairobi'},
    {'shop_id': '011', 'name': 'Shop 011 - Ngong', 'location': 'Nairobi'},
    {'shop_id': '012', 'name': 'Shop 012 - Kasarani', 'location': 'Nairobi'},
]

for shop_data in shops_data:
    shop, created = Shop.objects.get_or_create(
        shop_id=shop_data['shop_id'],
        defaults={
            'name': shop_data['name'],
            'location': shop_data['location'],
            'is_active': True
        }
    )
    if created:
        print(f"Created: {shop.name}")
    else:
        print(f"Already exists: {shop.name}")

print("\nAll shops initialized!")

