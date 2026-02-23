# 🏗️ Shop System Architecture Guide

## 📋 Table of Contents
1. [Overview](#overview)
2. [System Flow](#system-flow)
3. [Component Breakdown](#component-breakdown)
4. [Data Flow](#data-flow)
5. [URL Routing](#url-routing)
6. [Database Models](#database-models)
7. [API Endpoints](#api-endpoints)
8. [Admin Panel](#admin-panel)

---

## 🎯 Overview

This is a **Django-based web application** that tracks shop sales, purchases, and balances. It has:
- **Frontend**: HTML/CSS/JavaScript (`index.html`) - for shop workers
- **Backend**: Django REST API - handles data storage and retrieval
- **Admin Panel**: Django Admin - for monitoring and management

---

## 🔄 System Flow

```
User (Worker) → Frontend (index.html) → API Requests → Django Backend → Database (SQLite)
                                                              ↓
                                                      Admin Panel (Monitoring)
```

### Step-by-Step Flow:

1. **Worker opens website** (`http://127.0.0.1:8000/`)
   - Django serves `index.html` via `shop_system/views.py` → `index()` function

2. **Worker enters data** (sales, purchases, balances)
   - JavaScript in `index.html` collects form data
   - Makes API calls to Django backend

3. **API processes request**
   - `api/views.py` receives the request
   - Validates data using `api/serializers.py`
   - Saves to database using `api/models.py`

4. **Admin views data**
   - Accesses `/admin/` panel
   - Views reports, charts, and statistics
   - Custom dashboard at `/admin/shop-performance/`

---

## 🧩 Component Breakdown

### 1. **URL Routing** (`shop_system/urls.py`)

This is the **entry point** - Django uses this to decide which code runs for each URL.

```python
urlpatterns = [
    path('', index, name='index'),                    # Homepage → serves index.html
    path('admin/', admin_site.urls),                  # Admin panel → custom admin site
    path('api/', include('api.urls')),               # API endpoints → REST API
]
```

**How it works:**
- When user visits `/` → calls `index()` function
- When user visits `/admin/` → shows admin panel
- When user visits `/api/shops/` → shows API data

---

### 2. **Frontend** (`index.html`)

**Purpose**: User interface for shop workers

**Key JavaScript Functions:**
- `loadShopData()` - Fetches shop data from API
- `saveShopData()` - Saves data to API
- `submitDailyReport()` - Submits final daily report

**API Calls Made:**
```javascript
// Get shop list
GET /api/shops/

// Get shop's daily data
GET /api/shops/{shop_id}/daily-data/

// Save shop's daily data
POST /api/shops/{shop_id}/daily-data/

// Submit daily report
POST /api/reports/
```

---

### 3. **API URLs** (`api/urls.py`)

Routes API requests to the correct view:

```python
router.register(r'shops', ShopViewSet)        # /api/shops/
router.register(r'reports', DailyReportViewSet)  # /api/reports/
```

**Endpoints Created:**
- `GET /api/shops/` - List all shops
- `GET /api/shops/{id}/` - Get one shop
- `GET /api/shops/{id}/daily-data/` - Get shop's daily data
- `POST /api/shops/{id}/daily-data/` - Update shop's daily data
- `GET /api/reports/` - List all reports
- `POST /api/reports/` - Create new report

---

### 4. **API Views** (`api/views.py`)

**ShopViewSet**: Handles shop-related operations
- `daily_data()` - Custom action to get/update daily data for a shop

**DailyReportViewSet**: Handles daily reports
- `create()` - Creates a new daily report with calculations

**Flow:**
```
Request → View → Serializer (validates) → Model (saves) → Response
```

---

### 5. **Serializers** (`api/serializers.py`)

**Purpose**: Convert between JSON (API) and Python objects (Database)

**Why needed:**
- Frontend sends JSON: `{"mpesa_float": 5000, "shop_cash": 3000}`
- Database needs Python objects: `DailyData(mpesa_float=5000, shop_cash=3000)`
- Serializers handle this conversion automatically

**Key Serializers:**
- `ShopSerializer` - Shop data
- `DailyDataSerializer` - Daily data with calculated fields
- `DailyReportSerializer` - Daily report data

---

### 6. **Database Models** (`api/models.py`)

**Purpose**: Define database structure (tables and columns)

**Models:**

#### **Shop**
- Stores shop information (ID, name, location)
- One shop can have many reports

#### **DailyData**
- Stores current day's data for a shop
- One-to-one with Shop (each shop has one DailyData)
- Fields: `mpesa_float`, `mpesa_balance`, `phone_balance`, `shop_cash`
- **Properties** (calculated fields):
  - `total_mpesa` = `mpesa_float + mpesa_balance`
  - `total_phone` = `phone_balance + shop_cash`
  - `total_available` = `total_mpesa + total_phone`

#### **Purchase**
- Stores individual purchases/goods bought
- Many-to-one with DailyData (one day can have many purchases)

#### **DailyReport**
- Stores submitted daily reports (historical data)
- Many-to-one with Shop (one shop can have many reports)
- Similar fields to DailyData but for historical tracking

**Relationships:**
```
Shop (1) ──→ (Many) DailyReport
Shop (1) ──→ (1) DailyData
DailyData (1) ──→ (Many) Purchase
```

---

### 7. **Admin Panel** (`api/admin.py`)

**Purpose**: Django's built-in admin interface for managing data

**Custom Admin Site:**
- Created `CustomAdminSite` class
- Overrides `get_urls()` to add custom URL: `/admin/shop-performance/`
- Registers all models for admin interface

**Admin Classes:**
- `ShopAdmin` - How shops appear in admin
- `DailyDataAdmin` - Custom display methods for calculated fields
- `DailyReportAdmin` - Shows profit/loss with color coding

**Custom Display Methods:**
```python
def total_mpesa_display(self, obj):
    """Shows total M-Pesa in purple"""
    total = obj.mpesa_float + obj.mpesa_balance
    return format_html('<strong style="color: #8b5cf6;">KES {:,}</strong>', total)
```

---

### 8. **Performance Dashboard** (`api/admin_charts.py`)

**Purpose**: Custom admin view showing charts and statistics

**Function: `shop_performance_view()`**
1. Gets date range (default: last 30 days)
2. Fetches all shops and their reports
3. Calculates metrics:
   - Total profit/loss per shop
   - Total sales vs purchases
   - M-Pesa vs Phone balance totals
   - Daily trends
4. Prepares data for Chart.js (JavaScript charts)
5. Renders template: `templates/admin/shop_performance.html`

**Template**: `templates/admin/shop_performance.html`
- Uses Chart.js library
- Receives JSON data from Django view
- Renders 5 different charts

---

## 📊 Data Flow Example

### Scenario: Worker submits daily report

1. **Frontend** (`index.html`)
   ```javascript
   // User clicks "Submit Report"
   submitDailyReport() {
       const data = {
           shopId: "SHOP001",
           mpesa_float: 5000,
           shop_cash: 3000,
           // ... other fields
       }
       fetch('/api/reports/', {
           method: 'POST',
           body: JSON.stringify(data)
       })
   }
   ```

2. **URL Routing** (`shop_system/urls.py`)
   ```
   /api/reports/ → api.urls → DailyReportViewSet
   ```

3. **API View** (`api/views.py`)
   ```python
   class DailyReportViewSet:
       def create(self, request):
           # Get shop from shopId
           shop = Shop.objects.get(shop_id=request.data['shopId'])
           # Validate data
           serializer = DailyReportSerializer(data=request.data)
           serializer.is_valid()
           # Save to database
           serializer.save(shop=shop)
   ```

4. **Serializer** (`api/serializers.py`)
   ```python
   class DailyReportSerializer:
       # Converts JSON to Python object
       # Validates data
       # Calculates total_available
   ```

5. **Model** (`api/models.py`)
   ```python
   class DailyReport:
       # Saves to database
       # Properties calculate totals automatically
   ```

6. **Database** (SQLite)
   ```
   DailyReport table:
   - shop_id: "SHOP001"
   - mpesa_float: 5000
   - shop_cash: 3000
   - total_available: 8000
   - date: 2026-01-22
   ```

---

## 🔗 URL Routing Deep Dive

### Main URLs (`shop_system/urls.py`)
```
/ → index view → serves index.html
/admin/ → admin_site.urls → Django admin
/api/ → api.urls → REST API
```

### Admin URLs (auto-generated by Django)
```
/admin/ → Admin index page
/admin/api/shop/ → Shop list
/admin/api/dailydata/ → DailyData list
/admin/api/dailyreport/ → DailyReport list
/admin/shop-performance/ → Custom performance dashboard
```

### API URLs (`api/urls.py`)
```
/api/shops/ → ShopViewSet (list, retrieve)
/api/shops/{id}/ → ShopViewSet (retrieve one)
/api/shops/{id}/daily-data/ → ShopViewSet.daily_data() (custom action)
/api/reports/ → DailyReportViewSet (list, create)
/api/reports/{id}/ → DailyReportViewSet (retrieve, update, delete)
```

---

## 🗄️ Database Schema

```
┌─────────────┐
│    Shop     │
├─────────────┤
│ shop_id (PK)│
│ name        │
│ location    │
│ is_active   │
└──────┬──────┘
       │
       │ One-to-One
       │
       ▼
┌─────────────┐
│  DailyData  │
├─────────────┤
│ shop (FK)   │
│ mpesa_float │
│ shop_cash   │
│ ...         │
└──────┬──────┘
       │
       │ One-to-Many
       │
       ▼
┌─────────────┐
│  Purchase   │
├─────────────┤
│ daily_data  │
│ item_name   │
│ total_cost  │
└─────────────┘

┌─────────────┐
│    Shop     │
└──────┬──────┘
       │
       │ One-to-Many
       │
       ▼
┌─────────────┐
│DailyReport  │
├─────────────┤
│ shop (FK)   │
│ date        │
│ mpesa_float │
│ remaining   │
│ ...         │
└─────────────┘
```

---

## 🔑 Key Concepts

### 1. **MVC Pattern** (Model-View-Controller)
- **Model**: `api/models.py` - Database structure
- **View**: `api/views.py` - Business logic
- **Controller**: `api/serializers.py` - Data conversion
- **Template**: `index.html`, `templates/admin/` - User interface

### 2. **REST API**
- **GET**: Retrieve data (read)
- **POST**: Create new data
- **PUT/PATCH**: Update existing data
- **DELETE**: Remove data

### 3. **Django Admin**
- Auto-generated interface for models
- Customizable with `admin.py`
- Can add custom views and URLs

### 4. **Properties vs Fields**
- **Fields**: Stored in database (`mpesa_float`, `shop_cash`)
- **Properties**: Calculated on-the-fly (`total_mpesa`, `total_phone`)
- Properties use `@property` decorator

---

## 🚀 How to Trace a Request

### Example: View shop performance dashboard

1. **User clicks link**: `/admin/shop-performance/`

2. **URL Routing** (`shop_system/urls.py`)
   ```python
   path('admin/', admin_site.urls)  # Matches /admin/
   ```

3. **Admin Site** (`api/admin.py`)
   ```python
   class CustomAdminSite:
       def get_urls(self):
           # Custom URL added here
           path('shop-performance/', shop_performance_view)
   ```

4. **View Function** (`api/admin_charts.py`)
   ```python
   def shop_performance_view(request):
       # Fetch data from database
       shops = Shop.objects.all()
       reports = DailyReport.objects.filter(...)
       # Calculate metrics
       # Prepare chart data
       # Render template
   ```

5. **Template** (`templates/admin/shop_performance.html`)
   - Receives data from view
   - Uses Chart.js to render graphs
   - Displays statistics

---

## 📝 Summary

**Frontend → Backend Flow:**
```
index.html (JavaScript) 
  → API Request (fetch)
    → api/urls.py (routing)
      → api/views.py (logic)
        → api/serializers.py (validation)
          → api/models.py (database)
```

**Admin Panel Flow:**
```
/admin/ (URL)
  → api/admin.py (CustomAdminSite)
    → Django Admin (built-in)
      → api/models.py (database)
```

**Performance Dashboard Flow:**
```
/admin/shop-performance/ (URL)
  → api/admin.py (CustomAdminSite.get_urls)
    → api/admin_charts.py (shop_performance_view)
      → api/models.py (fetch data)
        → templates/admin/shop_performance.html (render)
```

---

## 🎓 Learning Points

1. **URLs are the entry point** - Everything starts with URL routing
2. **Models define data structure** - Database tables and relationships
3. **Views contain logic** - What happens when a URL is accessed
4. **Serializers convert data** - Between JSON and Python objects
5. **Admin is customizable** - Can add custom views and URLs
6. **Frontend talks to backend** - Via API calls (fetch/AJAX)

---

## 🔧 Common Tasks & Where to Find Code

| Task | File Location |
|------|---------------|
| Add new field to shop | `api/models.py` → `Shop` model |
| Change API endpoint | `api/urls.py` → router registration |
| Modify data validation | `api/serializers.py` → serializer classes |
| Change admin display | `api/admin.py` → admin classes |
| Add new chart | `api/admin_charts.py` → `shop_performance_view()` |
| Modify frontend UI | `index.html` → HTML/CSS/JavaScript |
| Add new URL route | `shop_system/urls.py` → urlpatterns |

---

This architecture allows for:
- ✅ Separation of concerns (frontend/backend)
- ✅ Scalability (can add more shops/models)
- ✅ Maintainability (organized code structure)
- ✅ Extensibility (easy to add features)


