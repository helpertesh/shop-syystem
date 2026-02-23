# Admin Performance Charts Guide

## 📊 Shop Performance Dashboard

The Django admin now includes interactive charts to monitor shop performance!

## 🎯 Access the Dashboard

1. **Login to Admin Panel:**
   - URL: http://127.0.0.1:8000/admin/
   - Username: `admin`
   - Password: `admin123`

2. **Access Performance Dashboard:**
   - Click "View Shop Performance Dashboard" button on admin homepage
   - Or go directly to: http://127.0.0.1:8000/admin/shop-performance/

## 📈 Charts Available

### 1. **Net Profit by Shop (Bar Chart)**
- Shows net profit/loss for each shop
- Green bars = Profit
- Red bars = Loss
- Helps identify best and worst performing shops

### 2. **Total Sales vs Purchases (Bar Chart)**
- Compares total sales vs total purchases for each shop
- Blue bars = Total Sales
- Red bars = Total Purchases
- Shows which shops have better sales-to-expense ratios

### 3. **Shop Performance Comparison (Line Chart)**
- Shows daily profit trends for top 5 shops
- Tracks performance over time
- Helps identify trends and patterns

### 4. **Detailed Performance Table**
- Complete breakdown for each shop:
  - Total Profit
  - Total Loss
  - Net Profit
  - Average Daily Profit
  - Total Sales
  - Total Purchases
  - Number of Reports

## 📊 Summary Statistics

The dashboard shows:
- **Active Shops:** Total number of active shops
- **Total Profit:** Sum of all profits across shops
- **Total Loss:** Sum of all losses across shops
- **Net Profit:** Overall net profit (Profit - Loss)

## 📅 Date Range

- Default: Last 30 days
- Based on Daily Report submission dates
- Automatically updates as new reports are submitted

## 🎨 Features

- **Interactive Charts:** Hover to see detailed values
- **Color Coding:** Green for profit, red for loss
- **Responsive Design:** Works on all screen sizes
- **Real-time Data:** Updates based on latest reports

## 💡 How to Use

1. **View Overall Performance:**
   - Check summary statistics at the top
   - Review net profit chart to see which shops are profitable

2. **Compare Shops:**
   - Use the comparison line chart to see trends
   - Check the detailed table for specific metrics

3. **Identify Issues:**
   - Red bars indicate shops with losses
   - Check the detailed table for specific amounts

4. **Track Trends:**
   - Use the line chart to see if shops are improving
   - Compare sales vs purchases to identify efficiency

## 🔄 Data Updates

- Charts update automatically when new reports are submitted
- Data is calculated from Daily Reports
- Only includes shops with submitted reports

## 📝 Notes

- Charts require at least one Daily Report to display data
- Empty shops won't appear in charts
- All amounts are in KES (Kenyan Shillings)

## 🚀 Quick Access

**Direct URL:** http://127.0.0.1:8000/admin/shop-performance/

**From Admin Homepage:** Click the "View Shop Performance Dashboard" button




