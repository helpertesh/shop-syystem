# Quick Reference Card

## 🔐 Admin Login
- **URL:** http://127.0.0.1:8000/admin/
- **Username:** `admin`
- **Password:** `admin123`

---

## 💰 Profit Calculation Formula

```
1. Opening Balance = Last Night Sales - Deductions

2. Total Available = Cash Amount + M-Pesa Float

3. Remaining (Profit/Loss) = Total Available - Goods Bought
```

---

## 📊 Example Calculation

**Input:**
- Last Night Sales: 13,000 KES
- Deductions: 5,000 KES
- Cash Amount: 21,000 KES
- M-Pesa Float: 600 KES
- Goods Bought: 22,705 KES

**Calculation:**
1. Opening Balance = 13,000 - 5,000 = **8,000 KES**
2. Total Available = 21,000 + 600 = **21,600 KES**
3. Remaining = 21,600 - 22,705 = **-1,105 KES** (Loss)

---

## 🎯 What to Check Daily

✅ Opening Balance (should carry from previous day)
✅ Cash Amount (physical cash in shop)
✅ M-Pesa Float (mobile money balance)
✅ Goods Bought (all purchases)
✅ Remaining Amount (profit or loss)

---

## 📱 Quick Links

- Frontend: http://127.0.0.1:8000/
- Admin Panel: http://127.0.0.1:8000/admin/
- API: http://127.0.0.1:8000/api/shops/

---

## 🔄 Daily Workflow

1. **Morning:** Set last night sales → Get opening balance
2. **During Day:** Record all purchases → Track goods bought
3. **End of Day:** Update cash & M-Pesa → Calculate remaining
4. **Submit:** Save report → Next day starts with remaining as opening balance




