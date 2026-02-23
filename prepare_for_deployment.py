"""
Helper script to prepare your Django app for deployment.
Run this before deploying to production.
"""
import os
import secrets
from pathlib import Path

def generate_secret_key():
    """Generate a secure secret key for Django"""
    return secrets.token_urlsafe(50)

def update_settings():
    """Update settings.py for production"""
    settings_path = Path('shop_system/settings.py')
    
    if not settings_path.exists():
        print("❌ settings.py not found!")
        return False
    
    # Read current settings
    with open(settings_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Generate new secret key
    new_secret_key = generate_secret_key()
    
    # Check if .env file exists
    env_path = Path('.env')
    if env_path.exists():
        print("✅ .env file exists - updating SECRET_KEY...")
        # Read .env
        with open(env_path, 'r', encoding='utf-8') as f:
            env_content = f.read()
        
        # Update or add SECRET_KEY
        if 'SECRET_KEY=' in env_content:
            lines = env_content.split('\n')
            updated_lines = []
            for line in lines:
                if line.startswith('SECRET_KEY='):
                    updated_lines.append(f'SECRET_KEY={new_secret_key}')
                else:
                    updated_lines.append(line)
            env_content = '\n'.join(updated_lines)
        else:
            env_content += f'\nSECRET_KEY={new_secret_key}\n'
        
        with open(env_path, 'w', encoding='utf-8') as f:
            f.write(env_content)
        print(f"✅ Updated SECRET_KEY in .env file")
    else:
        print("⚠️  .env file not found - creating one...")
        with open(env_path, 'w', encoding='utf-8') as f:
            f.write(f'SECRET_KEY={new_secret_key}\n')
            f.write('DEBUG=False\n')
            f.write('ALLOWED_HOSTS=*\n')
        print(f"✅ Created .env file with SECRET_KEY")
    
    print(f"\n📋 Your SECRET_KEY: {new_secret_key}")
    print("⚠️  Keep this secret! Don't share it publicly.")
    
    return True

def check_requirements():
    """Check if requirements.txt exists"""
    req_path = Path('requirements.txt')
    if req_path.exists():
        print("✅ requirements.txt exists")
        return True
    else:
        print("⚠️  requirements.txt not found")
        return False

def main():
    print("=" * 50)
    print("  Shop System - Deployment Preparation")
    print("=" * 50)
    print()
    
    # Check requirements.txt
    check_requirements()
    print()
    
    # Update settings
    if update_settings():
        print()
        print("=" * 50)
        print("✅ Preparation Complete!")
        print("=" * 50)
        print()
        print("Next steps:")
        print("1. Update ALLOWED_HOSTS in settings.py with your domain")
        print("2. Set DEBUG = False in .env or settings.py")
        print("3. Run: python manage.py collectstatic --noinput")
        print("4. Deploy to Railway/Render/your server")
        print("5. Share your URL!")
        print()
    else:
        print("❌ Preparation failed. Please check errors above.")

if __name__ == '__main__':
    main()

