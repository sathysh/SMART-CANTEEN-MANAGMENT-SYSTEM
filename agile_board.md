# 📋 Agile Board — Smart Canteen Management System
### Microsoft Planner Simulation | Sprint 1

---

## 🗂️ Product Backlog (All Features)

| Story ID | User Story | Priority | Story Points |
|----------|-----------|----------|-------------|
| US-01 | As a student, I want to register an account so I can access the canteen system | Must Have | 3 |
| US-02 | As a registered student, I want to login so I can place orders | Must Have | 2 |
| US-03 | As a logged-in user, I want to view the food menu so I can choose what to eat | Must Have | 3 |
| US-04 | As a user, I want to add items to my cart so I can manage my order | Must Have | 3 |
| US-05 | As a user, I want to view and edit my cart so I can confirm or change my order | Should Have | 2 |
| US-06 | As a user, I want to place an order and get confirmation | Should Have | 3 |
| US-07 | As an admin, I want to manage food items (CRUD) | Could Have | 5 |
| US-08 | As a user, I want to track my order status in real-time | Could Have | 5 |
| US-09 | As a user, I want to view my order history | Could Have | 3 |
| US-10 | As an admin, I want to generate daily sales reports | Won't Have | 8 |

---

## 🏃 Sprint 1 Backlog (Selected for Sprint 1)

**Sprint Duration:** 2 Weeks  
**Sprint Goal:** Implement core user authentication and food browsing features

| Task ID | Task | User Story | Assigned To | Label | Story Points |
|---------|------|-----------|-------------|-------|-------------|
| T-01 | Design Registration UI screen | US-01 | Priya S. | Must Have | 1 |
| T-02 | Implement registration backend logic | US-01 | Rahul K. | Must Have | 2 |
| T-03 | Test user registration feature | US-01 | Anita M. | Must Have | 1 |
| T-04 | Design Login UI screen | US-02 | Priya S. | Must Have | 1 |
| T-05 | Implement login validation backend | US-02 | Rahul K. | Must Have | 1 |
| T-06 | Test login feature | US-02 | Anita M. | Must Have | 1 |
| T-07 | Design Menu page UI with food cards | US-03 | Priya S. | Must Have | 2 |
| T-08 | Implement menu display with categories | US-03 | Rahul K. | Must Have | 2 |
| T-09 | Test menu display and filtering | US-03 | Anita M. | Must Have | 1 |
| T-10 | Design Cart page UI | US-04 | Priya S. | Must Have | 1 |
| T-11 | Implement Add to Cart and cart management | US-04 | Rahul K. | Must Have | 2 |
| T-12 | Test Add to Cart functionality | US-04 | Anita M. | Must Have | 1 |

---

## 📌 AGILE BOARD COLUMNS

---

### ✅ COMPLETED (Initial Setup Tasks)

*(These tasks were completed before Sprint 1 kickoff — environment, project structure)*

| Task | Details |
|------|---------|
| Project repository setup | GitHub repo created, team access granted |
| Technology stack finalized | Flask + HTML/CSS/JS decided |
| Development environment setup | Python venv, Flask installed |

---

### 🔵 IN PROGRESS

*(Currently active during Sprint 1 execution)*

| Task ID | Task | Assigned To | Started |
|---------|------|-------------|---------|
| T-08 | Implement menu display | Rahul K. | Day 6 |
| T-11 | Implement Add to Cart | Rahul K. | Day 7 |

---

### 🟡 AWAITING REVIEW ← **Current Sprint 1 Status**

> All Sprint 1 tasks are in "Awaiting Review" pending demo and mentor evaluation.

---

#### 🃏 Task Card: T-01 & T-02 | User Registration

```
┌─────────────────────────────────────────────────────────┐
│  📝 USER REGISTRATION                    [Must Have]     │
│─────────────────────────────────────────────────────────│
│  Assigned: Priya S. (UI) + Rahul K. (Backend)          │
│  Story Points: 3                                        │
│─────────────────────────────────────────────────────────│
│  User Story:                                            │
│  "As a student, I want to register an account so I     │
│   can access the Smart Canteen Management System."     │
│─────────────────────────────────────────────────────────│
│  Notes:                                                 │
│  - Form: Name, Email, Password, Confirm Password       │
│  - Validate all fields before submission               │
│  - Show error/success feedback                         │
│  - Hash passwords for security                         │
│─────────────────────────────────────────────────────────│
│  Checklist:                                             │
│  [x] UI Designed (register.html + CSS)                 │
│  [x] Feature Implemented (Flask /register route)       │
│  [x] Tested Functionality (Manual test cases TC-01-04) │
└─────────────────────────────────────────────────────────┘
```

---

#### 🃏 Task Card: T-04 & T-05 | User Login

```
┌─────────────────────────────────────────────────────────┐
│  🔑 USER LOGIN                           [Must Have]     │
│─────────────────────────────────────────────────────────│
│  Assigned: Priya S. (UI) + Rahul K. (Backend)          │
│  Story Points: 2                                        │
│─────────────────────────────────────────────────────────│
│  User Story:                                            │
│  "As a registered student, I want to login so I can    │
│   securely access my canteen ordering account."        │
│─────────────────────────────────────────────────────────│
│  Notes:                                                 │
│  - Form: Email, Password                               │
│  - Validate credentials against registered users       │
│  - Create session on successful login                  │
│  - Show error for invalid credentials                  │
│─────────────────────────────────────────────────────────│
│  Checklist:                                             │
│  [x] UI Designed (login.html + CSS)                    │
│  [x] Feature Implemented (Flask /login route + session)│
│  [x] Tested Functionality (Manual test cases TC-05-08) │
└─────────────────────────────────────────────────────────┘
```

---

#### 🃏 Task Card: T-07 & T-08 | View Food Menu

```
┌─────────────────────────────────────────────────────────┐
│  🍽️ VIEW FOOD MENU                       [Must Have]     │
│─────────────────────────────────────────────────────────│
│  Assigned: Priya S. (UI) + Rahul K. (Backend)          │
│  Story Points: 3                                        │
│─────────────────────────────────────────────────────────│
│  User Story:                                            │
│  "As a logged-in user, I want to view the food menu    │
│   so I can choose what to order from the canteen."     │
│─────────────────────────────────────────────────────────│
│  Notes:                                                 │
│  - Display items in a responsive card grid             │
│  - Show: name, emoji, price, rating, description       │
│  - Category filter: All, Breakfast, Lunch, Snacks,     │
│    Drinks                                               │
│  - Search functionality                                │
│  - Only accessible if logged in                        │
│─────────────────────────────────────────────────────────│
│  Checklist:                                             │
│  [x] UI Designed (menu.html + responsive grid CSS)     │
│  [x] Feature Implemented (Flask /menu + categories)    │
│  [x] Tested Functionality (Manual test cases TC-09-12) │
└─────────────────────────────────────────────────────────┘
```

---

#### 🃏 Task Card: T-10 & T-11 | Add Items to Cart

```
┌─────────────────────────────────────────────────────────┐
│  🛒 ADD ITEMS TO CART                    [Must Have]     │
│─────────────────────────────────────────────────────────│
│  Assigned: Priya S. (UI) + Rahul K. (Backend)          │
│  Story Points: 3                                        │
│─────────────────────────────────────────────────────────│
│  User Story:                                            │
│  "As a user, I want to add food items to my cart so    │
│   I can manage my order before placing it."            │
│─────────────────────────────────────────────────────────│
│  Notes:                                                 │
│  - Add to Cart button on each food card                │
│  - Cart stored in user session                         │
│  - Quantity controls (+/-) on cart page               │
│  - Price breakdown: subtotal, GST, total              │
│  - Real-time cart badge counter in navbar             │
│─────────────────────────────────────────────────────────│
│  Checklist:                                             │
│  [x] UI Designed (cart.html + summary box CSS)         │
│  [x] Feature Implemented (/add-to-cart + /cart routes) │
│  [x] Tested Functionality (Manual test cases TC-13-16) │
└─────────────────────────────────────────────────────────┘
```

---

## 🔄 How Tasks Move on the Board

```
Product Backlog  →  Sprint Backlog  →  In Progress  →  Awaiting Review  →  Completed
      │                  │                 │                  │                  │
   All ideas        Planned for       Developer          Ready for          After demo
   listed           Sprint 1          working on         mentor review      & approval
```

**Current State:** All Sprint 1 tasks are in **Awaiting Review** column.

**To move to Completed:** Mentor/evaluator reviews the working demo and approves.

---

## 👥 Team Members

| Name | Role | Tasks |
|------|------|-------|
| Priya S. | UI/UX Designer | T-01, T-04, T-07, T-10 |
| Rahul K. | Backend Developer | T-02, T-05, T-08, T-11 |
| Anita M. | Tester / QA | T-03, T-06, T-09, T-12 |

---

## 📊 Sprint 1 Velocity

| Metric | Value |
|--------|-------|
| Total Story Points Planned | 11 |
| Story Points Completed | 11 |
| Sprint Velocity | 11 pts |
| Tasks in Awaiting Review | 12 |
