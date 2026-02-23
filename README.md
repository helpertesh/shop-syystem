# Shop Management System

A digital system to replace paperwork for tracking daily shop operations including sales, purchases, cash, and M-Pesa float.

## Features

- **Last Night Sales Tracking**: Record previous night's sales and deductions
- **Goods Bought Tracking**: Record all purchases throughout the day
- **Cash & M-Pesa Float Monitoring**: Track both cash and mobile money balances
- **Multi-Shop Support**: Monitor 12+ shops from a single dashboard
- **Admin Dashboard**: Real-time monitoring of all shops
- **Shift Handover**: Automatic calculation of remaining amounts for next shift

## Setup Instructions

### Frontend (HTML/JavaScript)

1. Open `index.html` in a web browser
2. The system works with localStorage by default
3. To use Django backend, set `useBackend = true` in the JavaScript (line ~810)

### Backend (Django)

1. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run migrations:**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

3. **Create superuser (optional):**
   ```bash
   python manage.py createsuperuser
   ```

4. **Load initial shop data:**
   ```bash
   python manage.py loaddata initial_shops.json
   ```
   (You may need to create this fixture first)

5. **Run the development server:**
   ```bash
   python manage.py runserver
   ```

6. **Access admin panel:**
   - Go to `http://localhost:8000/admin/`
   - Login with superuser credentials

7. **API endpoints:**
   - Shops: `http://localhost:8000/api/shops/`
   - Daily Data: `http://localhost:8000/api/shops/{shop_id}/daily-data/`
   - Reports: `http://localhost:8000/api/reports/`

## API Usage

### Get Daily Data for a Shop
```bash
GET /api/shops/{shop_id}/daily-data/
```

### Update Daily Data
```bash
POST /api/shops/{shop_id}/daily-data/
Content-Type: application/json

{
  "opening_balance": 8000,
  "last_night_sales": 13000,
  "last_night_deductions": 5000,
  "cash_amount": 21000,
  "mpesa_float": 600,
  "purchases": [
    {
      "name": "Bread",
      "qty": "10",
      "price": 50,
      "total": 500,
      "supplier": "Local Market"
    }
  ]
}
```

### Submit Daily Report
```bash
POST /api/reports/
Content-Type: application/json

{
  "shopId": "001",
  "date": "2024-01-15",
  "opening_balance": 8000,
  "cash_amount": 21000,
  "mpesa_float": 600,
  "total_purchases": 22705,
  "remaining": 6895,
  "notes": "All good"
}
```

## Project Structure

```
shopsystem/
├── index.html              # Frontend application
├── manage.py               # Django management script
├── requirements.txt        # Python dependencies
├── shop_system/            # Django project settings
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
└── api/                    # Django API app
    ├── models.py           # Database models
    ├── views.py            # API views
    ├── serializers.py      # Data serializers
    ├── urls.py             # API URLs
    └── admin.py            # Admin configuration
```

## Calculation Logic

The system follows this calculation workflow:

1. **Opening Balance** = Last Night Sales - Deductions
2. **Total Available** = Cash Amount + M-Pesa Float
3. **Remaining** = Total Available - Goods Bought

Example:
- Last Night Sales: 13,000
- Deductions: 5,000
- Opening Balance: 8,000
- Cash Amount: 21,000
- M-Pesa Float: 600
- Total Available: 21,600
- Goods Bought: 22,705
- Remaining: -1,105 (Shortfall)

## Notes

- The system uses SQLite by default (for development)
- For production, configure PostgreSQL or MySQL in `settings.py`
- CORS is enabled for all origins in development (change in production)
- All monetary values are stored with 2 decimal places

