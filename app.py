"""
Smart Canteen Management System — Flask Backend
Sprint 1 & 2: User Registration, Login, View Menu, Add to Cart, Payment & Confirmation
"""

from flask import Flask, render_template, request, redirect, url_for, session, jsonify, flash
from werkzeug.security import generate_password_hash, check_password_hash
import json
import random
import string
from datetime import datetime

app = Flask(__name__)
app.secret_key = "canteen_secret_key_2024"

# ──────────────────────────────────────────────
# In-Memory Data Store
# ──────────────────────────────────────────────

# Users: { email: { name, email, password_hash } }
users = {}

# Food Menu Items
MENU_ITEMS = [
    # Breakfast
    {"id": 1, "name": "Masala Dosa",        "category": "Breakfast", "price": 45,  "rating": 4.5, "desc": "Crispy dosa with spiced potato filling",   "emoji": "🫓"},
    {"id": 2, "name": "Idli Sambar",         "category": "Breakfast", "price": 30,  "rating": 4.3, "desc": "Soft steamed idlis with sambar & chutney",  "emoji": "🍚"},
    {"id": 3, "name": "Poha",                "category": "Breakfast", "price": 25,  "rating": 4.1, "desc": "Flattened rice with peas and spices",       "emoji": "🍛"},
    {"id": 4, "name": "Upma",                "category": "Breakfast", "price": 25,  "rating": 4.0, "desc": "Semolina cooked with vegetables",           "emoji": "🥣"},
    # Lunch
    {"id": 5, "name": "Veg Thali",           "category": "Lunch",     "price": 80,  "rating": 4.7, "desc": "Complete meal with roti, dal, sabji, rice", "emoji": "🍽️"},
    {"id": 6, "name": "Chicken Biryani",     "category": "Lunch",     "price": 120, "rating": 4.8, "desc": "Aromatic basmati rice with spiced chicken",  "emoji": "🍗"},
    {"id": 7, "name": "Paneer Butter Masala","category": "Lunch",     "price": 90,  "rating": 4.6, "desc": "Creamy tomato gravy with paneer cubes",     "emoji": "🧀"},
    {"id": 8, "name": "Dal Tadka + Rice",    "category": "Lunch",     "price": 60,  "rating": 4.4, "desc": "Yellow dal tempered with spices",           "emoji": "🫕"},
    # Snacks
    {"id": 9,  "name": "Samosa (2 pcs)",     "category": "Snacks",    "price": 20,  "rating": 4.5, "desc": "Crispy pastry with spiced potato filling",  "emoji": "🥟"},
    {"id": 10, "name": "Vada Pav",           "category": "Snacks",    "price": 25,  "rating": 4.6, "desc": "Mumbai street food with spicy chutney",     "emoji": "🍔"},
    {"id": 11, "name": "Bread Omelette",     "category": "Snacks",    "price": 35,  "rating": 4.3, "desc": "Egg omelette with toasted bread slices",    "emoji": "🍳"},
    {"id": 12, "name": "French Fries",       "category": "Snacks",    "price": 40,  "rating": 4.4, "desc": "Crispy golden fries with ketchup",          "emoji": "🍟"},
    # Drinks
    {"id": 13, "name": "Masala Chai",        "category": "Drinks",    "price": 15,  "rating": 4.7, "desc": "Indian spiced milk tea",                   "emoji": "☕"},
    {"id": 14, "name": "Cold Coffee",        "category": "Drinks",    "price": 50,  "rating": 4.5, "desc": "Blended iced coffee with milk",             "emoji": "🧋"},
    {"id": 15, "name": "Fresh Lime Soda",    "category": "Drinks",    "price": 30,  "rating": 4.3, "desc": "Refreshing lime with soda & mint",          "emoji": "🥤"},
    {"id": 16, "name": "Mango Lassi",        "category": "Drinks",    "price": 45,  "rating": 4.8, "desc": "Creamy yogurt drink with mango pulp",       "emoji": "🥭"},
]

# ──────────────────────────────────────────────
# Helper
# ──────────────────────────────────────────────

def get_cart():
    return session.get("cart", [])

def save_cart(cart):
    session["cart"] = cart
    session.modified = True

def cart_count():
    return sum(item["qty"] for item in get_cart())

def get_item_by_id(item_id):
    for item in MENU_ITEMS:
        if item["id"] == item_id:
            return item
    return None

# ──────────────────────────────────────────────
# Routes
# ──────────────────────────────────────────────

@app.route("/")
def index():
    if "user" in session:
        return redirect(url_for("menu"))
    return redirect(url_for("login"))


@app.route("/register", methods=["GET", "POST"])
def register():
    if "user" in session:
        return redirect(url_for("menu"))

    if request.method == "POST":
        name     = request.form.get("name", "").strip()
        email    = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        confirm  = request.form.get("confirm_password", "")

        # Validation
        errors = []
        if not name:
            errors.append("Full name is required.")
        if not email or "@" not in email:
            errors.append("Valid email is required.")
        if len(password) < 6:
            errors.append("Password must be at least 6 characters.")
        if password != confirm:
            errors.append("Passwords do not match.")
        if email in users:
            errors.append("Email is already registered.")

        if errors:
            for e in errors:
                flash(e, "error")
            return render_template("register.html",
                                   form_data={"name": name, "email": email})

        # Save user
        users[email] = {
            "name": name,
            "email": email,
            "password_hash": generate_password_hash(password)
        }
        flash("Registration successful! Please login.", "success")
        return redirect(url_for("login"))

    return render_template("register.html", form_data={})


@app.route("/login", methods=["GET", "POST"])
def login():
    if "user" in session:
        return redirect(url_for("menu"))

    if request.method == "POST":
        email    = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        user = users.get(email)
        if user and check_password_hash(user["password_hash"], password):
            session["user"] = {"name": user["name"], "email": user["email"]}
            flash(f"Welcome back, {user['name']}! 👋", "success")
            return redirect(url_for("menu"))
        else:
            flash("Invalid email or password.", "error")
            return render_template("login.html", form_email=email)

    return render_template("login.html", form_email="")


@app.route("/menu")
def menu():
    if "user" not in session:
        flash("Please login to view the menu.", "error")
        return redirect(url_for("login"))

    category = request.args.get("category", "All")
    search_raw = request.args.get("search", "").strip()
    search   = search_raw.lower()

    items = MENU_ITEMS
    if category != "All":
        items = [i for i in items if i["category"] == category]
    if search:
        items = [i for i in items if search in i["name"].lower() or search in i["desc"].lower()]

    categories = ["All", "Breakfast", "Lunch", "Snacks", "Drinks"]
    return render_template("menu.html",
                           items=items,
                           categories=categories,
                           active_category=category,
                           search=search_raw,
                           cart_count=cart_count(),
                           user=session["user"])


@app.route("/add-to-cart", methods=["POST"])
def add_to_cart():
    if "user" not in session:
        return jsonify({"success": False, "message": "Not logged in"}), 401

    data    = request.get_json()
    item_id = int(data.get("item_id", 0))
    item    = get_item_by_id(item_id)

    if not item:
        return jsonify({"success": False, "message": "Item not found"}), 404

    cart = get_cart()
    for c in cart:
        if c["id"] == item_id:
            c["qty"] += 1
            save_cart(cart)
            return jsonify({"success": True, "cart_count": cart_count(),
                            "message": f"{item['name']} quantity updated!"})

    cart.append({"id": item_id, "name": item["name"],
                 "price": item["price"], "emoji": item["emoji"], "qty": 1})
    save_cart(cart)
    return jsonify({"success": True, "cart_count": cart_count(),
                    "message": f"{item['name']} added to cart!"})


@app.route("/remove-from-cart", methods=["POST"])
def remove_from_cart():
    if "user" not in session:
        return jsonify({"success": False, "message": "Not logged in"}), 401

    data    = request.get_json()
    item_id = int(data.get("item_id", 0))
    action  = data.get("action", "remove")  # 'remove' | 'decrease'

    cart = get_cart()
    for i, c in enumerate(cart):
        if c["id"] == item_id:
            if action == "decrease" and c["qty"] > 1:
                c["qty"] -= 1
            else:
                cart.pop(i)
            break

    save_cart(cart)
    subtotal = sum(c["price"] * c["qty"] for c in cart)
    tax      = round(subtotal * 0.05, 2)
    total    = subtotal + tax

    return jsonify({"success": True, "cart_count": cart_count(),
                    "cart": cart, "subtotal": subtotal,
                    "tax": tax, "total": total})


@app.route("/cart")
def cart():
    if "user" not in session:
        flash("Please login to view your cart.", "error")
        return redirect(url_for("login"))

    cart_items = get_cart()
    subtotal   = sum(c["price"] * c["qty"] for c in cart_items)
    tax        = round(subtotal * 0.05, 2)
    total      = subtotal + tax

    return render_template("cart.html",
                           cart_items=cart_items,
                           subtotal=subtotal,
                           tax=tax,
                           total=total,
                           cart_count=cart_count(),
                           user=session["user"])


# ──────────────────────────────────────────────
# Payment Routes
# ──────────────────────────────────────────────

@app.route("/payment")
def payment():
    if "user" not in session:
        flash("Please login to continue.", "error")
        return redirect(url_for("login"))

    cart_items = get_cart()
    if not cart_items:
        flash("Your cart is empty. Add items before proceeding to payment.", "error")
        return redirect(url_for("cart"))

    subtotal = sum(c["price"] * c["qty"] for c in cart_items)
    tax      = round(subtotal * 0.05, 2)
    total    = round(subtotal + tax, 2)

    return render_template("payment.html",
                           cart_items=cart_items,
                           subtotal=subtotal,
                           tax=tax,
                           total=total,
                           cart_count=cart_count(),
                           user=session["user"])


@app.route("/process-payment", methods=["POST"])
def process_payment():
    if "user" not in session:
        flash("Please login to continue.", "error")
        return redirect(url_for("login"))

    cart_items = get_cart()
    if not cart_items:
        flash("Your cart is empty.", "error")
        return redirect(url_for("cart"))

    payment_method = request.form.get("payment_method", "Cash on Delivery")

    # Calculate totals
    subtotal = sum(c["price"] * c["qty"] for c in cart_items)
    tax      = round(subtotal * 0.05, 2)
    total    = round(subtotal + tax, 2)

    # Generate Order ID
    order_id = "SCM" + "".join(random.choices(string.digits, k=6))
    order_time = datetime.now().strftime("%d %b %Y, %I:%M %p")

    # Save order snapshot in session (before clearing cart)
    session["last_order"] = {
        "order_id": order_id,
        "order_time": order_time,
        "items": list(cart_items),
        "subtotal": subtotal,
        "tax": tax,
        "total": total,
        "payment_method": payment_method,
        "user_name": session["user"]["name"]
    }
    session.modified = True

    # If GPay selected → show QR page (do NOT clear cart yet — clear after confirmation)
    if payment_method == "GPay (UPI)":
        return redirect(url_for("gpay_qr"))

    # For Card / Cash — clear cart and go straight to confirmation
    save_cart([])
    return redirect(url_for("confirmation"))


# ──────────────────────────────────────────────
# GPay QR Route
# ──────────────────────────────────────────────

@app.route("/gpay-qr")
def gpay_qr():
    if "user" not in session:
        flash("Please login to continue.", "error")
        return redirect(url_for("login"))

    order = session.get("last_order")
    if not order:
        flash("No pending order found.", "error")
        return redirect(url_for("payment"))

    return render_template("gpay_qr.html",
                           order=order,
                           cart_count=0,
                           user=session["user"])


@app.route("/confirm-gpay", methods=["POST"])
def confirm_gpay():
    """Called when user clicks 'I Have Paid' on the GPay QR page."""
    if "user" not in session:
        flash("Please login to continue.", "error")
        return redirect(url_for("login"))

    order = session.get("last_order")
    if not order:
        flash("No pending order found.", "error")
        return redirect(url_for("menu"))

    # Now clear the cart
    save_cart([])
    return redirect(url_for("confirmation"))


@app.route("/confirmation")
def confirmation():
    if "user" not in session:
        flash("Please login to continue.", "error")
        return redirect(url_for("login"))

    order = session.get("last_order")
    if not order:
        flash("No recent order found.", "error")
        return redirect(url_for("menu"))

    return render_template("confirmation.html",
                           order=order,
                           cart_count=0,
                           user=session["user"])


@app.route("/logout")
def logout():
    session.clear()
    flash("You've been logged out. See you soon! 👋", "success")
    return redirect(url_for("login"))


# ──────────────────────────────────────────────
# Run
# ──────────────────────────────────────────────

if __name__ == "__main__":
    import sys, io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    # Pre-register a demo user for easy testing
    demo_email = "demo@college.edu"
    users[demo_email] = {
        "name": "Demo Student",
        "email": demo_email,
        "password_hash": generate_password_hash("demo123")
    }
    print("\n" + "="*55)
    print("  Smart Canteen Management System  |  Sprint 1 & 2")
    print("="*55)
    print(f"  Demo Login -> Email: {demo_email} | Pass: demo123")
    print("  URL: http://127.0.0.1:5000")
    print("="*55 + "\n")
    app.run(debug=True)
