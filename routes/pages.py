from flask import Blueprint, render_template, redirect, url_for, request
from models import Category, Product, Farmer, Order
from services.auth_helpers import get_current_user, login_required, role_required

pages_bp = Blueprint("pages", __name__)


@pages_bp.route("/")
def home():
    categories = Category.query.all()
    featured_products = (
        Product.query.filter_by(is_active=True, is_approved=True)
        .order_by(Product.created_at.desc())
        .limit(8)
        .all()
    )
    farmers = Farmer.query.filter_by(is_verified=True).limit(3).all()
    return render_template(
        "index.html",
        categories=categories,
        featured_products=featured_products,
        farmers=farmers,
    )


@pages_bp.route("/products")
def products_page():
    categories = Category.query.all()
    farmers = Farmer.query.filter_by(is_verified=True).all()
    return render_template("products.html", categories=categories, farmers=farmers)


@pages_bp.route("/products/<int:product_id>")
def product_details(product_id):
    product = Product.query.filter_by(id=product_id, is_active=True).first_or_404()
    related = (
        Product.query.filter(
            Product.category_id == product.category_id,
            Product.id != product.id,
            Product.is_active == True,
            Product.is_approved == True,
        )
        .limit(4)
        .all()
    )
    return render_template("product_details.html", product=product, related_products=related)


@pages_bp.route("/categories")
def categories_page():
    categories = Category.query.all()
    return render_template("categories.html", categories=categories)


@pages_bp.route("/cart")
def cart_page():
    return render_template("cart.html")


@pages_bp.route("/checkout")
@login_required
def checkout_page():
    return render_template("checkout.html")


@pages_bp.route("/login")
def login_page():
    user = get_current_user()
    if user:
        if user.role == "farmer":
            return redirect(url_for("pages.farmer_dashboard"))
        if user.role == "admin":
            return redirect(url_for("pages.admin_dashboard"))
        return redirect(url_for("pages.customer_dashboard"))
    role_hint = request.args.get("role", "customer")
    return render_template("login.html", role_hint=role_hint)


@pages_bp.route("/register")
def register_page():
    user = get_current_user()
    if user:
        return redirect(url_for("pages.home"))
    role_hint = request.args.get("role", "customer")
    return render_template("register.html", role_hint=role_hint)


@pages_bp.route("/customer/dashboard")
@role_required("customer", "admin")
def customer_dashboard():
    return render_template("customer_dashboard.html")


@pages_bp.route("/farmer/dashboard")
@role_required("farmer", "admin")
def farmer_dashboard():
    categories = Category.query.all()
    return render_template("farmer_dashboard.html", categories=categories)


@pages_bp.route("/admin/dashboard")
@role_required("admin")
def admin_dashboard():
    return render_template("admin_dashboard.html")


@pages_bp.route("/orders")
@login_required
def orders_page():
    return render_template("orders.html")


@pages_bp.route("/tracking")
@login_required
def tracking_page():
    order_number = request.args.get("order", "")
    return render_template("tracking.html", order_number=order_number)


@pages_bp.route("/order-confirmation/<order_number>")
@login_required
def order_confirmation(order_number):
    user = get_current_user()
    order = Order.query.filter_by(order_number=order_number, user_id=user.id).first_or_404()
    return render_template("order_confirmation.html", order=order)


@pages_bp.route("/about")
def about_page():
    farmers = Farmer.query.filter_by(is_verified=True).all()
    return render_template("about.html", farmers=farmers)


@pages_bp.route("/contact")
def contact_page():
    return render_template("contact.html")
