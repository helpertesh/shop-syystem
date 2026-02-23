# 🔗 How Code Connects - Visual Guide

## 🎯 Quick Overview

```
┌─────────────────────────────────────────────────────────────┐
│                    USER BROWSER                            │
│  http://127.0.0.1:8000/                                    │
└────────────────────┬────────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────────┐
│              shop_system/urls.py                            │
│  • Routes URLs to correct views                            │
│  • Entry point for all requests                            │
└────────────────────┬────────────────────────────────────────┘
                     │
        ┌────────────┼────────────┐
        │            │            │
        ▼            ▼            ▼
    index.html   admin/      api/
    (Frontend)   (Admin)     (REST API)
```

---

## 📍 1. URL Routing (The Traffic Director)

**File**: `shop_system/urls.py`

```python
urlpatterns = [
    path('', index, name='index'),           # Homepage
    path('admin/', admin_site.urls),         # Admin panel
    path('api/', include('api.urls')),       # API endpoints
]
```

**What happens:**
- User visits `/` → Django calls `index()` function
- User visits `/admin/` → Django shows admin panel
- User visits `/api/shops/` → Django routes to API

---

## 🖥️ 2. Frontend (Worker Interface)

**File**: `index.html`

**How it connects:**

```javascript
// 1. Load shops list
fetch('/api/shops/')
  ↓
  Goes to: api/urls.py → ShopViewSet → Returns JSON

// 2. Save daily data
fetch('/api/shops/SHOP001/daily-data/', {
    method: 'POST',
    body: JSON.stringify({mpesa_float: 5000, ...})
})
  ↓
  Goes to: api/views.py → ShopViewSet.daily_data() → Saves to database

// 3. Submit report
fetch('/api/reports/', {
    method: 'POST',
    body: JSON.stringify({shopId: 'SHOP001', ...})
})
  ↓
  Goes to: api/views.py → DailyReportViewSet.create() → Creates report
```

**Key Functions:**
- `loadShopData()` - Fetches from API
- `saveShopData()` - Saves to API
- `submitDailyReport()` - Creates report

---

## 🔌 3. API Layer (Backend Logic)

### A. API URLs (`api/urls.py`)

```python
router.register(r'shops', ShopViewSet)           # Creates: /api/shops/
router.register(r'reports', DailyReportViewSet)  # Creates: /api/reports/
```

**Auto-generated endpoints:**
- `GET /api/shops/` - List all shops
- `GET /api/shops/{id}/` - Get one shop
- `GET /api/shops/{id}/daily-data/` - Get daily data (custom)
- `POST /api/shops/{id}/daily-data/` - Save daily data (custom)
- `GET /api/reports/` - List reports
- `POST /api/reports/` - Create report

### B. API Views (`api/views.py`)

**ShopViewSet** - Handles shop operations:

```python
class ShopViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Shop.objects.all()  # Gets data from database
    
    @action(detail=True, methods=['get', 'post'])
    def daily_data(self, request, pk=None):
        # GET: Return shop's daily data
        # POST: Update shop's daily data
        shop = Shop.objects.get(shop_id=pk)
        daily_data = DailyData.objects.get_or_create(shop=shop)
        # ... process and return
```

**DailyReportViewSet** - Handles reports:

```python
class DailyReportViewSet(viewsets.ModelViewSet):
    def create(self, request):
        # Validates data using serializer
        serializer = DailyReportSerializer(data=request.data)
        serializer.is_valid()
        # Saves to database
        serializer.save()
```

**Flow:**
```
Request → View → Serializer (validates) → Model (saves) → Response
```

### C. Serializers (`api/serializers.py`)

**Purpose**: Convert JSON ↔ Python objects

**Example:**

```python
# Frontend sends JSON:
{"mpesa_float": "5000", "shop_cash": "3000"}

# Serializer converts to Python:
DailyData(mpesa_float=5000, shop_cash=3000)

# Model saves to database
```

**Key Serializers:**
- `ShopSerializer` - Shop data
- `DailyDataSerializer` - Daily data (includes calculated fields)
- `DailyReportSerializer` - Report data

---

## 🗄️ 4. Database Models (Data Structure)

**File**: `api/models.py`

**Models:**

### Shop Model
```python
class Shop(models.Model):
    shop_id = models.CharField(primary_key=True)
    name = models.CharField(max_length=200)
    location = models.CharField(max_length=200)
```

### DailyData Model
```python
class DailyData(models.Model):
    shop = models.OneToOneField(Shop)  # One shop = One daily data
    mpesa_float = models.DecimalField()
    shop_cash = models.DecimalField()
    
    @property
    def total_mpesa(self):
        return self.mpesa_float + self.mpesa_balance  # Calculated!
```

**Relationships:**
- `Shop` → `DailyData` (One-to-One)
- `Shop` → `DailyReport` (One-to-Many)
- `DailyData` → `Purchase` (One-to-Many)

---

## 👨‍💼 5. Admin Panel (Management Interface)

**File**: `api/admin.py`

### Custom Admin Site

```python
class CustomAdminSite(admin.AdminSite):
    def get_urls(self):
        urls = super().get_urls()
        # Add custom URL BEFORE catch-all pattern
        custom_urls = [
            path('shop-performance/', shop_performance_view),
        ]
        return custom_urls + urls  # Custom URLs come first!
```

**Why Custom Admin Site?**
- Default Django admin has a catch-all URL pattern
- Custom URLs must come BEFORE it
- We override `get_urls()` to add our custom dashboard

### Admin Classes

```python
@admin.register(DailyData, site=admin_site)
class DailyDataAdmin(admin.ModelAdmin):
    list_display = ['shop', 'total_mpesa_display', ...]
    
    def total_mpesa_display(self, obj):
        # Custom display method
        total = obj.mpesa_float + obj.mpesa_balance
        return format_html('<strong>KES {:,}</strong>', total)
```

**What it does:**
- Controls how models appear in admin
- Adds custom display methods
- Formats data with colors/HTML

---

## 📊 6. Performance Dashboard

**File**: `api/admin_charts.py`

**Function**: `shop_performance_view(request)`

**Flow:**

```
1. Get date range (default: 30 days)
   ↓
2. Fetch shops and reports from database
   ↓
3. Calculate metrics:
   - Total profit/loss per shop
   - Sales vs purchases
   - M-Pesa vs Phone totals
   ↓
4. Prepare data for Chart.js (convert to JSON)
   ↓
5. Render template: templates/admin/shop_performance.html
```

**Template**: `templates/admin/shop_performance.html`
- Receives JSON data from view
- Uses Chart.js to render graphs
- Shows statistics and tables

---

## 🔄 Complete Request Flow Example

### Example: Worker submits daily report

```
┌─────────────────────────────────────────────────────────────┐
│ STEP 1: User clicks "Submit Report" button                  │
│ Location: index.html (JavaScript)                            │
└────────────────────┬────────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────────┐
│ STEP 2: JavaScript makes API call                           │
│ fetch('/api/reports/', {method: 'POST', body: {...}})       │
└────────────────────┬────────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────────┐
│ STEP 3: URL Routing                                         │
│ shop_system/urls.py → path('api/', include('api.urls'))     │
└────────────────────┬────────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────────┐
│ STEP 4: API URL Routing                                     │
│ api/urls.py → router.register('reports', DailyReportViewSet)│
└────────────────────┬────────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────────┐
│ STEP 5: View Processing                                     │
│ api/views.py → DailyReportViewSet.create()                  │
│   - Gets shop from shopId                                   │
│   - Validates data                                          │
└────────────────────┬────────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────────┐
│ STEP 6: Serializer Validation                               │
│ api/serializers.py → DailyReportSerializer                  │
│   - Converts JSON to Python object                          │
│   - Validates fields                                        │
│   - Calculates totals                                       │
└────────────────────┬────────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────────┐
│ STEP 7: Save to Database                                    │
│ api/models.py → DailyReport.save()                          │
│   - Creates database record                                 │
│   - Stores all fields                                       │
└────────────────────┬────────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────────┐
│ STEP 8: Response                                            │
│ Returns JSON with created report data                       │
│ Frontend shows success message                              │
└─────────────────────────────────────────────────────────────┘
```

---

## 🎨 Visual Architecture Diagram

```
┌──────────────────────────────────────────────────────────────┐
│                        USER BROWSER                          │
│              http://127.0.0.1:8000/                          │
└───────────────────────────┬──────────────────────────────────┘
                            │
                            ▼
        ┌───────────────────────────────────────┐
        │     shop_system/urls.py               │
        │     (Main URL Router)                 │
        └───────────┬───────────────────────────┘
                    │
        ┌───────────┼───────────┐
        │           │           │
        ▼           ▼           ▼
    ┌──────┐   ┌────────┐   ┌─────────┐
    │index │   │ admin/ │   │  api/   │
    │.html │   │        │   │         │
    └──┬───┘   └───┬────┘   └────┬────┘
       │           │              │
       │           │              │
       │           │              ▼
       │           │      ┌──────────────┐
       │           │      │  api/urls.py │
       │           │      └──────┬───────┘
       │           │             │
       │           │             ▼
       │           │      ┌──────────────┐
       │           │      │ api/views.py │
       │           │      └──────┬───────┘
       │           │             │
       │           │             ▼
       │           │      ┌──────────────┐
       │           │      │api/serializers│
       │           │      └──────┬───────┘
       │           │             │
       │           │             ▼
       │           │      ┌──────────────┐
       │           │      │ api/models.py│
       │           │      └──────┬───────┘
       │           │             │
       │           │             ▼
       │           │      ┌──────────────┐
       │           │      │   DATABASE   │
       │           │      │   (SQLite)   │
       │           │      └──────────────┘
       │           │
       │           ▼
       │      ┌──────────────┐
       │      │  api/admin.py│
       │      └──────┬───────┘
       │             │
       │             ▼
       │      ┌──────────────┐
       │      │admin_charts.py│
       │      └──────┬───────┘
       │             │
       │             ▼
       │      ┌──────────────┐
       │      │  templates/   │
       │      │admin/shop_   │
       │      │performance.html│
       │      └──────────────┘
       │
       │ (Frontend JavaScript)
       │ Makes API calls
       │ Displays data
       └─────────────────────┘
```

---

## 🔑 Key Connection Points

### 1. **URLs Connect Everything**
- `shop_system/urls.py` is the main router
- Routes requests to correct handlers

### 2. **Views Process Requests**
- `api/views.py` contains business logic
- Calls serializers and models

### 3. **Serializers Convert Data**
- `api/serializers.py` converts JSON ↔ Python
- Validates incoming data

### 4. **Models Store Data**
- `api/models.py` defines database structure
- Properties calculate values automatically

### 5. **Admin Customizes Interface**
- `api/admin.py` controls admin appearance
- Adds custom URLs and displays

---

## 💡 Understanding the Flow

**Think of it like a restaurant:**

1. **URLs** = Host (directs you to table)
2. **Views** = Waiter (takes your order)
3. **Serializers** = Chef (prepares food)
4. **Models** = Kitchen (stores ingredients)
5. **Database** = Pantry (where food is stored)
6. **Admin** = Manager (oversees everything)
7. **Frontend** = Customer (places order)

**Request Flow:**
```
Customer (Frontend) 
  → Host (URLs) 
    → Waiter (Views) 
      → Chef (Serializers) 
        → Kitchen (Models) 
          → Pantry (Database)
```

---

## 🛠️ How to Modify the System

### Add a new field to Shop:
1. **Model**: `api/models.py` → Add field to `Shop` class
2. **Serializer**: `api/serializers.py` → Add to `ShopSerializer.fields`
3. **Admin**: `api/admin.py` → Add to `ShopAdmin.list_display`
4. **Database**: Run `python manage.py makemigrations` and `migrate`

### Add a new API endpoint:
1. **View**: `api/views.py` → Create new ViewSet or action
2. **URL**: `api/urls.py` → Register with router
3. **Serializer**: `api/serializers.py` → Create serializer if needed

### Add a new admin page:
1. **View**: `api/admin_charts.py` → Create view function
2. **Admin**: `api/admin.py` → Add URL in `CustomAdminSite.get_urls()`
3. **Template**: `templates/admin/` → Create HTML template

---

## 📚 File Dependencies

```
shop_system/urls.py
  ├── shop_system/views.py (index function)
  ├── api/admin.py (admin_site)
  └── api/urls.py (API routes)

api/urls.py
  └── api/views.py (ViewSets)

api/views.py
  ├── api/serializers.py (data conversion)
  └── api/models.py (database access)

api/admin.py
  ├── api/models.py (register models)
  └── api/admin_charts.py (custom views)

api/admin_charts.py
  ├── api/models.py (fetch data)
  └── templates/admin/shop_performance.html (render)

index.html
  └── Makes API calls to /api/ endpoints
```

---

This structure ensures:
- ✅ **Separation**: Each file has a specific purpose
- ✅ **Organization**: Related code is grouped together
- ✅ **Maintainability**: Easy to find and modify code
- ✅ **Scalability**: Can add features without breaking existing code


