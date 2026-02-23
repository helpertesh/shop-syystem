"""
Script to create admin user
Run: python create_admin.py
"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'shop_system.settings')
django.setup()

from django.contrib.auth.models import User

# Default admin credentials
username = 'admin'
email = 'admin@shopsystem.com'
password = 'admin123'  # Change this to a secure password

# Check if user exists
if User.objects.filter(username=username).exists():
    user = User.objects.get(username=username)
    user.set_password(password)
    user.is_staff = True
    user.is_superuser = True
    user.save()
    print(f"SUCCESS: Admin user '{username}' password updated!")
else:
    user = User.objects.create_superuser(username=username, email=email, password=password)
    print(f"SUCCESS: Admin user '{username}' created successfully!")

print(f"\nLogin Details:")
print(f"   Username: {username}")
print(f"   Password: {password}")
print(f"\nAdmin URL: http://127.0.0.1:8000/admin/")
print(f"\nIMPORTANT: Change the password after first login for security!")

