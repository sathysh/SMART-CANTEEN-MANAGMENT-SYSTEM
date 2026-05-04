# 🎓 Viva / Review Guide — Smart Canteen Management System

---

## 🔍 Simple Project Explanation

**What is the Smart Canteen Management System?**

> A web application that allows college students to register, login, browse the canteen food menu, and add items to a cart — simulating a real-world food ordering system for a college canteen.

**Technology Stack:**
- **Frontend:** HTML5, CSS3, JavaScript (Vanilla)
- **Backend:** Python Flask
- **Data Storage:** Session-based (in-memory for Sprint 1)
- **Methodology:** Agile (Scrum framework, Microsoft Planner simulation)

---

## 🏗️ How the System Works

```
User Opens Browser
       │
       ▼
   Login Page
  (/ → /login)
       │
  Successful Login
       │
       ▼
   Menu Page (/menu)
       │
  Click "Add to Cart"
       │
       ▼
   Cart Page (/cart)
       │
  Place Order Button
       │
       ▼
  Order Confirmed 🎉
```

---

## 🃏 Feature Explanations (For Viva)

### 1. User Registration
**What it does:** Allows new students to create an account.  
**How to explain:**  
*"The registration page takes name, email, and password. We validate that all fields are filled, the email is unique, and both passwords match. Passwords are hashed using Werkzeug's `generate_password_hash()` for security. On success, the user is redirected to login."*

**Key points:**
- Server-side + client-side validation
- Password hashing (not stored as plain text)
- Flash message feedback
- Duplicate email check

---

### 2. User Login
**What it does:** Verifies credentials and creates a session.  
**How to explain:**  
*"The login form checks if the email exists in our user store and uses `check_password_hash()` to verify the password. On success, we store the user data in Flask's session so we can identify them across pages. Invalid credentials show a generic error — this is a security best practice to avoid revealing which field is wrong."*

**Key points:**
- Session-based authentication
- `check_password_hash()` comparison
- Generic error message (security)
- Redirect guard (already logged-in → go to menu)

---

### 3. View Food Menu
**What it does:** Displays the canteen food items in a filterable grid.  
**How to explain:**  
*"The menu page fetches items from our MENU_ITEMS list (16 items across 4 categories). Users can filter by clicking category tabs (All, Breakfast, Lunch, Snacks, Drinks) or search by name. The page is only accessible if the user is logged in — otherwise they're redirected to login."*

**Key points:**
- Auth guard (session check)
- Category filtering via URL query params
- Search by name/description
- Responsive card grid

---

### 4. Add Items to Cart
**What it does:** Adds selected food items to a user-specific cart.  
**How to explain:**  
*"When a user clicks 'Add to Cart', it sends an AJAX POST request to `/add-to-cart` with the item ID. The backend checks if the item already exists in the cart (stored in the session) — if yes, it increases quantity; if no, it adds a new entry. The cart badge in the navbar updates in real-time without a page reload."*

**Key points:**
- AJAX (no page reload)
- Session-based cart
- Duplicate items → quantity increase
- Real-time cart badge counter
- Cart page: quantity controls, price breakdown, GST calculation

---

## 📋 Agile Board Explanation

**What is the Agile Board?**  
*"We used the Scrum framework with Microsoft Planner-style board. The columns represent the workflow of each task."*

### Columns:
| Column | Meaning |
|--------|---------|
| **Product Backlog** | All user stories for the entire project |
| **Sprint Backlog** | Tasks selected for Sprint 1 (this sprint) |
| **In Progress** | Tasks developers are currently working on |
| **Awaiting Review** | Tasks done but waiting for mentor/evaluator review |
| **Completed** | Tasks fully approved after demo |

### Task Movement:
```
Product Backlog → Sprint Planning → In Progress → Awaiting Review → Completed
                                         ↑                ↑
                              (Dev working on it)   (Dev done, waiting for review)
```

**Why "Awaiting Review" and not "Completed"?**  
*"In Agile, a task is 'Completed' only after it's been reviewed and approved by the Product Owner or evaluator. Since Sprint 1 is currently being evaluated, all tasks are in 'Awaiting Review'. After your approval/demo sign-off, they move to 'Completed'."*

---

## ❓ Common Viva Questions & Answers

**Q: Why did you choose Flask for backend?**  
A: Flask is lightweight, beginner-friendly, and perfect for small-scale Sprint 1 scope. It's quick to set up with minimal boilerplate, making it ideal for college projects.

**Q: Where is data stored?**  
A: In Sprint 1, users and cart data are stored in Python in-memory (dict + session). This is suitable for demo purposes. In future sprints, we would integrate a database like SQLite or PostgreSQL.

**Q: How is the cart data maintained across pages?**  
A: Flask's `session` object (backed by a signed cookie) stores the cart list. When the user navigates between pages, Flask reads the session to maintain cart state.

**Q: What happens when the user logs out?**  
A: `session.clear()` removes all session data including the cart and login info, effectively logging them out.

**Q: How did you ensure the menu page is secure?**  
A: We check `if "user" not in session` at the start of the `/menu` route. If not logged in, the user is redirected to login with an error flash message.

**Q: What is AJAX and why did you use it for Add to Cart?**  
A: AJAX (Asynchronous JavaScript and XML) allows the browser to communicate with the server without reloading the page. We use `fetch()` in JavaScript to send a POST request — this gives a smooth user experience with real-time cart badge updates.

**Q: What is the difference between Sprint Backlog and Product Backlog?**  
A: The **Product Backlog** contains ALL features for the entire project. The **Sprint Backlog** contains only the features selected for the current sprint (Sprint 1 in our case). This is core Scrum: you break work into time-boxed sprints.

---

## 🧪 How to Demo (During Evaluation)

1. Open browser → `http://127.0.0.1:5000`
2. You'll be redirected to **Login** page
3. Show **Register** page → register a new user
4. Show **Login** with new credentials
5. Navigate to **Menu** → demonstrate category filters and search
6. Click **Add to Cart** on multiple items → show badge counter
7. Go to **Cart** page → show items, quantity controls, price breakdown
8. Click **Place Order** → show success screen

**Show documentation:**
- `docs/agile_board.md` — Agile board with task cards
- `docs/test_cases.md` — 16 manual test cases
- `docs/acceptance_criteria.md` — 28 acceptance criteria

---

## 📁 Project File Structure

```
SMART CANTEEN MANAGMENT SYSTEM/
├── app.py                     ← Flask backend (all routes)
├── requirements.txt           ← Python dependencies
├── static/
│   ├── css/style.css          ← Complete design system
│   └── js/app.js              ← Cart, validation, AJAX logic
├── templates/
│   ├── base.html              ← Shared layout, navbar, footer
│   ├── register.html          ← User Registration page
│   ├── login.html             ← User Login page
│   ├── menu.html              ← Food Menu page
│   └── cart.html              ← Cart page
└── docs/
    ├── agile_board.md         ← Agile board simulation
    ├── test_cases.md          ← 16 manual test cases
    ├── acceptance_criteria.md ← 28 acceptance criteria
    └── viva_guide.md          ← This file
```
