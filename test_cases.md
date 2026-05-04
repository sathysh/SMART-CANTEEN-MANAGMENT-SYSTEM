# 🧪 Manual Test Cases — Smart Canteen Management System
### Sprint 1 | Feature: Registration, Login, Menu, Cart

---

## 📋 Test Case Table

### Feature 1: User Registration

| Test Case ID | Feature | Test Description | Input | Expected Result | Actual Result | Status |
|-------------|---------|-----------------|-------|----------------|---------------|--------|
| TC-01 | User Registration | Valid registration with all fields | Name: "Arjun Sharma", Email: "arjun@college.edu", Password: "pass123", Confirm: "pass123" | User is registered successfully. Redirected to Login page. Flash message: "Registration successful!" | User registered. Redirected to Login. Success message displayed. | ✅ Pass |
| TC-02 | User Registration | Duplicate email registration | Name: "Test User", Email: "arjun@college.edu" (already registered), Password: "test123" | Error message: "Email is already registered." Form reloaded with data preserved. | Error shown: "Email is already registered." | ✅ Pass |
| TC-03 | User Registration | Password mismatch | Name: "Test User", Email: "test@college.edu", Password: "abc123", Confirm: "xyz999" | Error message: "Passwords do not match." User stays on register page. | Error message displayed. Form not submitted. | ✅ Pass |
| TC-04 | User Registration | Empty required field | Name: "" (blank), all other fields filled | Error: "Full name is required." Registration blocked. | Validation error shown. Form not submitted. | ✅ Pass |

---

### Feature 2: User Login

| Test Case ID | Feature | Test Description | Input | Expected Result | Actual Result | Status |
|-------------|---------|-----------------|-------|----------------|---------------|--------|
| TC-05 | User Login | Valid login with registered credentials | Email: "demo@college.edu", Password: "demo123" | Login successful. Redirected to Menu page. Welcome message shown. | Logged in. Redirected to /menu. Flash: "Welcome back, Demo Student!" | ✅ Pass |
| TC-06 | User Login | Login with wrong password | Email: "demo@college.edu", Password: "wrongpass" | Error: "Invalid email or password." User stays on login page. | Error message shown. Not logged in. | ✅ Pass |
| TC-07 | User Login | Login with unregistered email | Email: "notexist@test.com", Password: "any123" | Error: "Invalid email or password." | Error message displayed. | ✅ Pass |
| TC-08 | User Login | Login with empty fields | Email: "", Password: "" | Browser/JS validation fires. Error toast shown. Form not submitted. | Toast: "Please enter both email and password." | ✅ Pass |

---

### Feature 3: View Food Menu

| Test Case ID | Feature | Test Description | Input | Expected Result | Actual Result | Status |
|-------------|---------|-----------------|-------|----------------|---------------|--------|
| TC-09 | View Food Menu | View all items (default) | Logged in. Navigate to /menu. Category: "All" | All 16 food items displayed in a responsive grid. Each card shows name, emoji, price, rating, and Add to Cart button. | All 16 items displayed correctly in the card grid. | ✅ Pass |
| TC-10 | View Food Menu | Filter by category | Click "Breakfast" category tab | Only Breakfast items displayed (Masala Dosa, Idli Sambar, Poha, Upma — 4 items). | 4 Breakfast items shown. Other items hidden. | ✅ Pass |
| TC-11 | View Food Menu | Search food by name | Type "biryani" in search box | Only "Chicken Biryani" item appears in results. | Chicken Biryani card displayed. Count: 1 item found. | ✅ Pass |
| TC-12 | View Food Menu | Access menu without login | Navigate to /menu without session | Redirected to Login page. Flash: "Please login to view the menu." | Redirected to /login with error message. | ✅ Pass |

---

### Feature 4: Add Items to Cart

| Test Case ID | Feature | Test Description | Input | Expected Result | Actual Result | Status |
|-------------|---------|-----------------|-------|----------------|---------------|--------|
| TC-13 | Add to Cart | Add single item to cart | Click "Add to Cart" on "Masala Dosa" (₹45) | Item added. Cart badge in navbar increments to 1. Toast: "Masala Dosa added to cart!" Button turns green briefly. | Cart badge = 1. Toast shown. Button confirmed with green. | ✅ Pass |
| TC-14 | Add to Cart | Add same item again (quantity update) | Click "Add to Cart" on "Masala Dosa" a second time | Quantity of Masala Dosa in cart becomes 2 (not 2 separate entries). Cart badge = 2. | Cart correctly shows qty=2 for Masala Dosa. | ✅ Pass |
| TC-15 | Add to Cart | View cart with added items | Navigate to /cart after adding items | Cart page shows all added items with: emoji, name, quantity, individual price × qty, subtotal, 5% GST, total. | Cart displayed correctly with all items and price breakdown. | ✅ Pass |
| TC-16 | Add to Cart | Remove item from cart | Click 🗑️ remove button on cart item | Item removed from cart list. Totals recalculate instantly without page reload. | Item removed. Summary updated (subtotal, tax, total recalculated). | ✅ Pass |

---

## 📊 Test Summary

| Feature | Total Tests | Passed | Failed | Pass Rate |
|---------|------------|--------|--------|-----------|
| User Registration | 4 | 4 | 0 | 100% |
| User Login | 4 | 4 | 0 | 100% |
| View Food Menu | 4 | 4 | 0 | 100% |
| Add Items to Cart | 4 | 4 | 0 | 100% |
| **TOTAL** | **16** | **16** | **0** | **100%** ✅ |

---

## ⚙️ Test Environment

| Parameter | Value |
|-----------|-------|
| Testing Type | Manual Black-Box Testing |
| Browser | Google Chrome (Latest) |
| OS | Windows 11 |
| Backend | Python Flask (localhost:5000) |
| Test Date | Sprint 1 End |
| Tester | Anita M. (QA) |
