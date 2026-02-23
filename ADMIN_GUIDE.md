# Admin Login & Daily Profit Calculation Guide

## 🔐 Admin Login

### Login Credentials:
- **URL:** http://127.0.0.1:8000/admin/
- **Username:** `admin`
- **Password:** `admin123`

### Steps to Login:
1. Open your browser
2. Go to: http://127.0.0.1:8000/admin/
3. Enter username: `admin`
4. Enter password: `admin123`
5. Click "Log in"

### Change Password (Recommended):
After logging in:
1. Click on your username (top right)
2. Click "Change password"
3. Enter your new secure password
4. Save

---

## 💰 Daily Profit/Earning Calculation System

### Understanding the Calculation Flow

Based on your ledger system, here's how daily profit is calculated:

#### Step 1: Opening Balance (Last Night Sales)
```
Opening Balance = Last Night Sales - Deductions
```

**Example:**
- Last Night Sales: 13,000 KES
- Deductions: 5,000 KES
- **Opening Balance: 8,000 KES**

#### Step 2: Total Available Money
```
Total Available = Cash Amount + M-Pesa Float
```

**Example:**
- Cash Amount: 21,000 KES
- M-Pesa Float: 600 KES
- **Total Available: 21,600 KES**

#### Step 3: Goods Bought (Expenses)
Add up all purchases made during the day:
- Item 1: 7,600 KES
- Item 2: 250 KES
- Item 3: 860 KES
- ... (all items)
- **Total Goods Bought: 22,705 KES**

#### Step 4: Remaining Amount (Profit/Loss)
```
Remaining = Total Available - Goods Bought
```

**Example:**
- Total Available: 21,600 KES
- Goods Bought: 22,705 KES
- **Remaining: -1,105 KES** (Shortfall/Loss)

If positive, it's profit. If negative, it's a shortfall.

---

## 📊 How to View Daily Reports in Admin Panel

### Method 1: View All Reports
1. Login to admin panel
2. Click on "Daily Reports" in the left sidebar
3. You'll see all submitted daily reports
4. Click on any report to see full details including:
   - Opening Balance
   - Cash Amount
   - M-Pesa Float
   - Total Purchases
   - Remaining Amount (Profit/Loss)

### Method 2: Filter by Date/Shop
1. In Daily Reports page
2. Use the filters at the top:
   - Filter by date
   - Filter by shop
   - Search by shop name

### Method 3: View Shop Daily Data
1. Click on "Daily Data" in admin panel
2. See current status of each shop:
   - Opening Balance
   - Cash Amount
   - M-Pesa Float
   - All purchases for the day

---

## 📈 Profit Calculation Examples

### Example 1: Profitable Day
- Opening Balance: 8,000 KES
- Cash Amount: 25,000 KES
- M-Pesa Float: 1,000 KES
- Total Available: 26,000 KES
- Goods Bought: 20,000 KES
- **Remaining (Profit): 6,000 KES** ✅

### Example 2: Day with Shortfall
- Opening Balance: 8,000 KES
- Cash Amount: 21,000 KES
- M-Pesa Float: 600 KES
- Total Available: 21,600 KES
- Goods Bought: 22,705 KES
- **Remaining (Loss): -1,105 KES** ⚠️

### Example 3: Break Even
- Opening Balance: 5,000 KES
- Cash Amount: 15,000 KES
- M-Pesa Float: 500 KES
- Total Available: 20,500 KES
- Goods Bought: 20,500 KES
- **Remaining: 0 KES** (Break even)

---

## 🔄 Daily Workflow

### For Workers (Using Frontend):
1. **Morning:** Set Last Night Sales
   - Enter last night's total sales
   - Enter any deductions
   - System calculates opening balance

2. **Throughout Day:** Record Purchases
   - Add each item bought
   - System tracks total goods bought

3. **End of Day:** Update Cash & M-Pesa
   - Enter current cash amount
   - Enter M-Pesa float
   - System calculates remaining amount

4. **Submit Report:**
   - Review all calculations
   - Add notes if needed
   - Submit daily report
   - Remaining amount becomes next day's opening balance

### For Admin (Using Admin Panel):
1. **Monitor Shops:**
   - View all shops' daily data
   - Check which shops have submitted reports
   - See real-time calculations

2. **Review Reports:**
   - View historical daily reports
   - Filter by date or shop
   - Export data if needed

3. **Analyze Performance:**
   - Compare profits across shops
   - Identify trends
   - Spot issues early

---

## 📱 Using the Frontend Application

### Access Frontend:
- **URL:** http://127.0.0.1:8000/
- Or open `index.html` directly in browser

### Enable Backend Connection:
1. Open `index.html` in a code editor
2. Find line ~810: `let useBackend = false;`
3. Change to: `let useBackend = true;`
4. Save and refresh browser

Now the frontend will save data to Django database instead of browser storage.

---

## 🎯 Key Metrics to Monitor

1. **Daily Profit/Loss:** Remaining amount after expenses
2. **Cash Flow:** Cash + M-Pesa Float
3. **Expense Ratio:** Goods Bought vs Total Available
4. **Opening Balance Trend:** Track if it's increasing/decreasing
5. **Shop Performance:** Compare across different shops

---

## 💡 Tips for Better Profit Tracking

1. **Record Everything:** Don't skip small purchases
2. **Update Regularly:** Update cash/M-Pesa throughout the day
3. **Review Daily:** Check reports at end of each day
4. **Compare Shops:** Identify best performing locations
5. **Track Trends:** Look for patterns over time

---

## 🆘 Troubleshooting

### Can't Login?
- Check username/password are correct
- Make sure server is running
- Try: `python create_admin.py` to reset password

### Reports Not Showing?
- Check if workers submitted reports
- Verify data is being saved
- Check Daily Reports section in admin

### Calculations Wrong?
- Verify all inputs are correct
- Check opening balance is set
- Ensure cash and M-Pesa are updated

---

## 📞 Need Help?

- Check API endpoints: http://127.0.0.1:8000/api/shops/
- View admin panel: http://127.0.0.1:8000/admin/
- Check Django logs in terminal where server is running




