# Quick Start Guide

## Frontend Only (No Backend Required)

1. Open `index.html` in your web browser
2. Start using the system immediately
3. All data is stored in browser's localStorage

## With Django Backend

### Step 1: Install Python Dependencies

```bash
pip install -r requirements.txt
```

### Step 2: Setup Database

```bash
python manage.py makemigrations
python manage.py migrate
```

### Step 3: Create Initial Shops

```bash
python manage.py shell
```

Then copy and paste the content from `create_initial_shops.py` or run:

```bash
python create_initial_shops.py
```

### Step 4: Create Admin User (Optional)

```bash
python manage.py createsuperuser
```

### Step 5: Start Django Server

```bash
python manage.py runserver
```

The API will be available at: `http://localhost:8000/api/`

### Step 6: Enable Backend in Frontend

Open `index.html` and find this line (around line 810):

```javascript
let useBackend = false; // Toggle to use backend or localStorage
```

Change it to:

```javascript
let useBackend = true; // Toggle to use backend or localStorage
```

Now the frontend will use the Django API instead of localStorage.

## Testing the API

### Get Shop Daily Data
```bash
curl http://localhost:8000/api/shops/001/daily-data/
```

### Update Shop Daily Data
```bash
curl -X POST http://localhost:8000/api/shops/001/daily-data/ \
  -H "Content-Type: application/json" \
  -d '{
    "cash_amount": 21000,
    "mpesa_float": 600,
    "opening_balance": 8000
  }'
```

### Submit Daily Report
```bash
curl -X POST http://localhost:8000/api/reports/ \
  -H "Content-Type: application/json" \
  -d '{
    "shopId": "001",
    "date": "2024-01-15",
    "cash_amount": 21000,
    "mpesa_float": 600,
    "total_purchases": 22705,
    "remaining": 6895
  }'
```

## Features Added

✅ **M-Pesa Float Tracking**: Now tracks both cash and M-Pesa float separately
✅ **Django Backend**: Full REST API with database persistence
✅ **Multi-Shop Support**: All 12 shops can be monitored
✅ **Admin Dashboard**: Django admin panel for managing data
✅ **API Endpoints**: RESTful API for all operations

## Calculation Example

Based on your ledger:
- Last Night Sales: 13,000
- Deductions: 5,000
- Opening Balance: 8,000
- Cash Amount: 21,000
- M-Pesa Float: 600
- Total Available: 21,600
- Goods Bought: 22,705
- Remaining: -1,105 (Shortfall)

The system now calculates this automatically!

