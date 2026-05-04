# ✅ Acceptance Criteria — Smart Canteen Management System
### Sprint 1 | User Story Validation

---

## Overview

Acceptance criteria define the conditions that must be satisfied for each user story to be considered **Done** in Sprint 1. Each criterion is verified against the implemented system.

---

## User Story 1: User Registration (US-01)

> **"As a student, I want to register an account so I can access the Smart Canteen Management System."**

### Acceptance Criteria

| # | Criterion | Verification | Status |
|---|-----------|-------------|--------|
| AC-01 | The registration form must have fields for Full Name, Email, Password, and Confirm Password | Form includes all 4 fields | ✅ Met |
| AC-02 | All fields are mandatory; empty submission shows appropriate error messages | Server-side + client-side validation enforced | ✅ Met |
| AC-03 | Email must be in valid format (contains @) | Flask validation checks email format | ✅ Met |
| AC-04 | Password must be minimum 6 characters | Length check implemented | ✅ Met |
| AC-05 | Password and Confirm Password must match | Mismatch shows "Passwords do not match" | ✅ Met |
| AC-06 | Duplicate email shows "Email is already registered" error | Checked against user store | ✅ Met |
| AC-07 | On successful registration, user is redirected to Login page with success message | Flash message + redirect to /login | ✅ Met |
| AC-08 | Passwords are stored securely (hashed, not plain text) | Werkzeug `generate_password_hash` used | ✅ Met |

**Verdict: ✅ User Story 1 — ACCEPTED**

---

## User Story 2: User Login (US-02)

> **"As a registered student, I want to login so I can securely access my canteen ordering account."**

### Acceptance Criteria

| # | Criterion | Verification | Status |
|---|-----------|-------------|--------|
| AC-09 | Login form has Email and Password fields | Form has both fields | ✅ Met |
| AC-10 | Valid credentials create a user session and redirect to Menu | Session created on success, redirected to /menu | ✅ Met |
| AC-11 | Invalid email or password shows "Invalid email or password" error | Generic error message (security best practice) | ✅ Met |
| AC-12 | Empty form fields prevent submission | JS validation + toast notification | ✅ Met |
| AC-13 | Logged-in user visiting /login is redirected to /menu | Redirect guard implemented | ✅ Met |
| AC-14 | Logout clears session and redirects to login | `session.clear()` on /logout | ✅ Met |

**Verdict: ✅ User Story 2 — ACCEPTED**

---

## User Story 3: View Food Menu (US-03)

> **"As a logged-in user, I want to view the food menu so I can choose what to order from the canteen."**

### Acceptance Criteria

| # | Criterion | Verification | Status |
|---|-----------|-------------|--------|
| AC-15 | Menu is only accessible to logged-in users | Auth guard redirects to login if no session | ✅ Met |
| AC-16 | All food items are displayed with name, price, and description | 16 items shown with emoji, name, desc, price, rating | ✅ Met |
| AC-17 | Items can be filtered by category (All, Breakfast, Lunch, Snacks, Drinks) | Category tabs implemented | ✅ Met |
| AC-18 | Search bar allows searching by item name or description | Search query filters items case-insensitively | ✅ Met |
| AC-19 | Each food item card has an "Add to Cart" button | ✅ All cards have Add to Cart button |  ✅ Met |
| AC-20 | Menu layout is responsive and works on different screen sizes | CSS grid with responsive breakpoints | ✅ Met |

**Verdict: ✅ User Story 3 — ACCEPTED**

---

## User Story 4: Add Items to Cart (US-04)

> **"As a user, I want to add food items to my cart so I can manage my order before placing it."**

### Acceptance Criteria

| # | Criterion | Verification | Status |
|---|-----------|-------------|--------|
| AC-21 | Clicking "Add to Cart" adds the item to user's session cart | AJAX POST to /add-to-cart updates session | ✅ Met |
| AC-22 | Adding same item again increases quantity, not a duplicate entry | Check on item_id in session cart | ✅ Met |
| AC-23 | Cart badge in navbar updates in real-time after adding items | `updateCartBadge()` called on response | ✅ Met |
| AC-24 | Cart page shows all items with name, quantity, price × qty | Cart template renders all data | ✅ Met |
| AC-25 | User can increase (+) or decrease (-) item quantity from cart page | qty_btn controls with AJAX updates | ✅ Met |
| AC-26 | User can remove an item completely using the delete button | Remove action in /remove-from-cart | ✅ Met |
| AC-27 | Cart totals (subtotal, 5% GST, total) are correctly calculated | Server calculates; client re-renders dynamically | ✅ Met |
| AC-28 | Empty cart shows a friendly empty state with link to menu | Empty cart template with "Browse Menu" button | ✅ Met |

**Verdict: ✅ User Story 4 — ACCEPTED**

---

## 📊 Acceptance Criteria Summary

| User Story | Criteria Defined | Criteria Met | Acceptance Status |
|-----------|-----------------|-------------|------------------|
| US-01: Registration | 8 | 8 | ✅ ACCEPTED |
| US-02: Login | 6 | 6 | ✅ ACCEPTED |
| US-03: View Menu | 6 | 6 | ✅ ACCEPTED |
| US-04: Add to Cart | 8 | 8 | ✅ ACCEPTED |
| **TOTAL** | **28** | **28** | **✅ ALL ACCEPTED** |

---

## 📝 Definition of Done (DoD) Checklist

For each Sprint 1 user story, the following DoD criteria must be satisfied:

- [x] Code is written and reviewed
- [x] Feature is working without crashes
- [x] Manual test cases executed and passed (100%)
- [x] UI matches design specification
- [x] Acceptance criteria are all met
- [x] Task moved to "Awaiting Review" on Agile Board
- [ ] Mentor/Evaluator demo and sign-off → Pending
