import re
import uuid
from flask import Blueprint, request, jsonify, session
from models import (
    db,
    User,
    Farmer,
    Category,
    Product,
    Cart,
    CartItem,
    Address,
    Order,
    OrderItem,
    Payment,
    Review,
    ContactMessage,
    ORDER_STATUSES,
)
from services.auth_helpers import (
    get_current_user,
    login_required,
    role_required,
    slugify,
    save_uploaded_image,
)

api_bp = Blueprint("api", __name__, url_prefix="/api")

EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


@api_bp.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok", "service": "Farm2Home API"})


# -------------------- AUTH --------------------


@api_bp.route("/auth/register", methods=["POST"])
def register():
    data = request.get_json(silent=True) or {}
    name = (data.get("name") or "").strip()
    email = (data.get("email") or "").strip().lower()
    phone = (data.get("phone") or "").strip()
    password = data.get("password") or ""
    role = (data.get("role") or "customer").strip().lower()

    if role not in ("customer", "farmer"):
        return jsonify({"error": "Invalid role"}), 400
    if not name or not email or not password:
        return jsonify({"error": "Name, email, and password are required"}), 400
    if not EMAIL_RE.match(email):
        return jsonify({"error": "Invalid email format"}), 400
    if len(password) < 6:
        return jsonify({"error": "Password must be at least 6 characters"}), 400
    if User.query.filter_by(email=email).first():
        return jsonify({"error": "An account with this email already exists"}), 409

    user = User(name=name, email=email, phone=phone, role=role)
    user.set_password(password)
    db.session.add(user)
    db.session.flush()

    if role == "farmer":
        farm_name = (data.get("farm_name") or f"{name}'s Farm").strip()
        location = (data.get("location") or "India").strip()
        city = (data.get("city") or "").strip()
        state = (data.get("state") or "").strip()
        bio = (data.get("bio") or "").strip()
        farmer = Farmer(
            user_id=user.id,
            farm_name=farm_name,
            location=location,
            city=city,
            state=state,
            bio=bio,
        )
        db.session.add(farmer)

    db.session.commit()
    session.permanent = True
    session["user_id"] = user.id
    session["role"] = user.role

    return jsonify({"message": "Registration successful", "user": user.to_dict()}), 201


@api_bp.route("/auth/login", methods=["POST"])
def login():
    data = request.get_json(silent=True) or {}
    email = (data.get("email") or "").strip().lower()
    password = data.get("password") or ""

    if not email or not password:
        return jsonify({"error": "Email and password are required"}), 400

    user = User.query.filter_by(email=email).first()
    if not user or not user.check_password(password):
        return jsonify({"error": "Invalid email or password"}), 401
    if not user.is_active:
        return jsonify({"error": "Account is deactivated. Contact support."}), 403

    session.permanent = True
    session["user_id"] = user.id
    session["role"] = user.role

    return jsonify({"message": "Login successful", "user": user.to_dict()}), 200


@api_bp.route("/auth/logout", methods=["POST"])
def logout():
    session.clear()
    return jsonify({"message": "Logged out successfully"}), 200


@api_bp.route("/auth/me", methods=["GET"])
def auth_me():
    user = get_current_user()
    if not user:
        return jsonify({"authenticated": False, "user": None}), 200
    data = user.to_dict()
    if user.role == "farmer" and user.farmer_profile:
        data["farmer"] = user.farmer_profile.to_dict()
    return jsonify({"authenticated": True, "user": data}), 200


# -------------------- PRODUCTS & CATEGORIES --------------------


@api_bp.route("/categories", methods=["GET"])
def get_categories():
    categories = Category.query.order_by(Category.name.asc()).all()
    return jsonify({"categories": [c.to_dict() for c in categories]})


@api_bp.route("/products", methods=["GET"])
def get_products():
    query = Product.query.filter_by(is_active=True, is_approved=True)

    search = (request.args.get("q") or "").strip()
    if search:
        like_term = f"%{search}%"
        query = query.filter(
            db.or_(
                Product.name.ilike(like_term),
                Product.name_te.ilike(like_term),
                Product.name_hi.ilike(like_term),
                Product.description.ilike(like_term),
            )
        )

    category_slug = (request.args.get("category") or "").strip()
    if category_slug:
        cat = Category.query.filter_by(slug=category_slug).first()
        if cat:
            query = query.filter_by(category_id=cat.id)

    farmer_id = request.args.get("farmer_id", type=int)
    if farmer_id:
        query = query.filter_by(farmer_id=farmer_id)

    min_price = request.args.get("min_price", type=float)
    if min_price is not None:
        query = query.filter(Product.price >= min_price)

    max_price = request.args.get("max_price", type=float)
    if max_price is not None:
        query = query.filter(Product.price <= max_price)

    in_stock = request.args.get("in_stock")
    if in_stock == "true":
        query = query.filter(Product.stock > 0)

    sort = request.args.get("sort", "newest")
    if sort == "price_asc":
        query = query.order_by(Product.price.asc())
    elif sort == "price_desc":
        query = query.order_by(Product.price.desc())
    else:
        query = query.order_by(Product.created_at.desc())

    products = query.all()
    return jsonify({"products": [p.to_dict() for p in products]})


@api_bp.route("/products/<int:product_id>", methods=["GET"])
def get_product(product_id):
    product = Product.query.filter_by(id=product_id, is_active=True).first_or_404()
    reviews = [r.to_dict() for r in product.reviews.order_by(Review.created_at.desc()).all()]
    data = product.to_dict()
    data["reviews"] = reviews
    return jsonify({"product": data})


@api_bp.route("/products/<int:product_id>/reviews", methods=["POST"])
@login_required
def add_review(product_id):
    user = get_current_user()
    product = Product.query.filter_by(id=product_id, is_active=True).first_or_404()
    data = request.get_json(silent=True) or {}
    rating = data.get("rating")
    comment = (data.get("comment") or "").strip()

    try:
        rating = int(rating)
    except (TypeError, ValueError):
        return jsonify({"error": "Rating must be between 1 and 5"}), 400

    if rating < 1 or rating > 5:
        return jsonify({"error": "Rating must be between 1 and 5"}), 400

    review = Review(product_id=product.id, user_id=user.id, rating=rating, comment=comment)
    db.session.add(review)
    db.session.commit()
    return jsonify({"message": "Review added", "review": review.to_dict()}), 201


# -------------------- SHOPPING CART --------------------


def _get_or_create_user_cart(user):
    cart = Cart.query.filter_by(user_id=user.id).first()
    if not cart:
        cart = Cart(user_id=user.id)
        db.session.add(cart)
        db.session.commit()
    return cart


def _serialize_cart(user):
    if user:
        cart = _get_or_create_user_cart(user)
        items = [item.to_dict() for item in cart.items.all() if item.product and item.product.is_active]
    else:
        guest_cart = session.get("guest_cart", {})
        items = []
        for pid_str, qty in guest_cart.items():
            product = Product.query.filter_by(id=int(pid_str), is_active=True).first()
            if product:
                items.append(
                    {
                        "id": product.id,
                        "product_id": product.id,
                        "name": product.name,
                        "name_en": product.name,
                        "name_te": product.name_te or product.name,
                        "name_hi": product.name_hi or product.name,
                        "price": product.price,
                        "unit": product.unit,
                        "stock": product.stock,
                        "image_url": product.image_url,
                        "farmer_name": product.farmer.farm_name if product.farmer else "",
                        "quantity": qty,
                        "subtotal": round(product.price * qty, 2),
                    }
                )
    subtotal = round(sum(i["subtotal"] for i in items), 2)
    delivery = 0.0 if subtotal == 0 or subtotal >= 499 else 40.0
    total = round(subtotal + delivery, 2)
    count = sum(i["quantity"] for i in items)
    return {
        "items": items,
        "count": count,
        "subtotal": subtotal,
        "delivery_charge": delivery,
        "total": total,
    }


@api_bp.route("/cart", methods=["GET"])
def get_cart():
    user = get_current_user()
    return jsonify(_serialize_cart(user))


@api_bp.route("/cart/add", methods=["POST"])
def add_to_cart():
    data = request.get_json(silent=True) or {}
    product_id = data.get("product_id")
    quantity = data.get("quantity", 1)

    try:
        product_id = int(product_id)
        quantity = int(quantity)
    except (TypeError, ValueError):
        return jsonify({"error": "Invalid product or quantity"}), 400

    if quantity < 1:
        return jsonify({"error": "Quantity must be at least 1"}), 400

    product = Product.query.filter_by(id=product_id, is_active=True, is_approved=True).first()
    if not product:
        return jsonify({"error": "Product not found"}), 404
    if product.stock < quantity:
        return jsonify({"error": f"Only {product.stock} units available in stock"}), 400

    user = get_current_user()
    if user:
        cart = _get_or_create_user_cart(user)
        item = CartItem.query.filter_by(cart_id=cart.id, product_id=product.id).first()
        if item:
            new_qty = item.quantity + quantity
            if new_qty > product.stock:
                return jsonify({"error": f"Only {product.stock} units available in stock"}), 400
            item.quantity = new_qty
        else:
            item = CartItem(cart_id=cart.id, product_id=product.id, quantity=quantity)
            db.session.add(item)
        db.session.commit()
    else:
        guest_cart = session.get("guest_cart", {})
        pid_key = str(product.id)
        new_qty = guest_cart.get(pid_key, 0) + quantity
        if new_qty > product.stock:
            return jsonify({"error": f"Only {product.stock} units available in stock"}), 400
        guest_cart[pid_key] = new_qty
        session["guest_cart"] = guest_cart
        session.modified = True

    cart_data = _serialize_cart(user)
    cart_data["message"] = f"{product.name} added to cart"
    return jsonify(cart_data), 200


@api_bp.route("/cart/update", methods=["POST"])
def update_cart_item():
    data = request.get_json(silent=True) or {}
    product_id = data.get("product_id")
    quantity = data.get("quantity")

    try:
        product_id = int(product_id)
        quantity = int(quantity)
    except (TypeError, ValueError):
        return jsonify({"error": "Invalid product or quantity"}), 400

    product = Product.query.filter_by(id=product_id, is_active=True).first()
    if not product:
        return jsonify({"error": "Product not found"}), 404

    if quantity > product.stock:
        return jsonify({"error": f"Only {product.stock} units available in stock"}), 400

    user = get_current_user()
    if user:
        cart = _get_or_create_user_cart(user)
        item = CartItem.query.filter_by(cart_id=cart.id, product_id=product.id).first()
        if not item:
            return jsonify({"error": "Item not in cart"}), 404
        if quantity <= 0:
            db.session.delete(item)
        else:
            item.quantity = quantity
        db.session.commit()
    else:
        guest_cart = session.get("guest_cart", {})
        pid_key = str(product.id)
        if quantity <= 0:
            guest_cart.pop(pid_key, None)
        else:
            guest_cart[pid_key] = quantity
        session["guest_cart"] = guest_cart
        session.modified = True

    return jsonify(_serialize_cart(user)), 200


@api_bp.route("/cart/clear", methods=["POST"])
def clear_cart():
    user = get_current_user()
    if user:
        cart = _get_or_create_user_cart(user)
        CartItem.query.filter_by(cart_id=cart.id).delete()
        db.session.commit()
    else:
        session["guest_cart"] = {}
        session.modified = True
    return jsonify(_serialize_cart(user)), 200


@api_bp.route("/cart/remove", methods=["POST"])
def remove_cart_item():
    data = request.get_json(silent=True) or {}
    try:
        product_id = int(data.get("product_id"))
    except (TypeError, ValueError):
        return jsonify({"error": "Invalid product ID"}), 400

    user = get_current_user()
    if user:
        cart = _get_or_create_user_cart(user)
        item = CartItem.query.filter_by(cart_id=cart.id, product_id=product_id).first()
        if item:
            db.session.delete(item)
            db.session.commit()
    else:
        guest_cart = session.get("guest_cart", {})
        guest_cart.pop(str(product_id), None)
        session["guest_cart"] = guest_cart
        session.modified = True

    return jsonify(_serialize_cart(user)), 200


# -------------------- CHECKOUT & ORDERS --------------------


@api_bp.route("/orders/checkout", methods=["POST"])
@login_required
def checkout():
    user = get_current_user()
    data = request.get_json(silent=True) or {}

    full_name = (data.get("full_name") or "").strip()
    phone = (data.get("phone") or "").strip()
    address_line = (data.get("address_line") or "").strip()
    city = (data.get("city") or "").strip()
    state = (data.get("state") or "").strip()
    pincode = (data.get("pincode") or "").strip()
    payment_method = (data.get("payment_method") or "COD").strip()

    if not all([full_name, phone, address_line, city, state, pincode]):
        return jsonify({"error": "All delivery address fields are required"}), 400

    cart = _get_or_create_user_cart(user)
    cart_items = cart.items.all()
    if not cart_items:
        return jsonify({"error": "Your cart is empty"}), 400

    # Server-side stock & price calculation
    subtotal = 0.0
    order_items_to_create = []
    for ci in cart_items:
        product = ci.product
        if not product or not product.is_active or not product.is_approved:
            return jsonify({"error": "One or more products are no longer available"}), 400
        if product.stock < ci.quantity:
            return jsonify({"error": f"Insufficient stock for {product.name} (available: {product.stock})"}), 400
        item_sub = round(product.price * ci.quantity, 2)
        subtotal += item_sub
        order_items_to_create.append((product, ci.quantity, item_sub))

    subtotal = round(subtotal, 2)
    delivery_charge = 0.0 if subtotal >= 499 else 40.0
    total_amount = round(subtotal + delivery_charge, 2)
    order_number = f"F2H-{uuid.uuid4().hex[:8].upper()}"

    order = Order(
        order_number=order_number,
        user_id=user.id,
        full_name=full_name,
        phone=phone,
        address_line=address_line,
        city=city,
        state=state,
        pincode=pincode,
        subtotal=subtotal,
        delivery_charge=delivery_charge,
        total_amount=total_amount,
        status="Order Placed",
        payment_method=payment_method,
        payment_status="Pending" if payment_method == "COD" else "Awaiting Verification",
    )
    db.session.add(order)
    db.session.flush()

    for product, qty, item_sub in order_items_to_create:
        product.stock -= qty
        oi = OrderItem(
            order_id=order.id,
            product_id=product.id,
            farmer_id=product.farmer_id,
            product_name=product.name,
            price=product.price,
            quantity=qty,
            subtotal=item_sub,
            item_status="Order Placed",
        )
        db.session.add(oi)

    payment = Payment(
        order_id=order.id,
        method=payment_method,
        status=order.payment_status,
        amount=total_amount,
    )
    db.session.add(payment)

    # Clear cart
    for ci in cart_items:
        db.session.delete(ci)

    db.session.commit()
    return jsonify({"message": "Order placed successfully", "order": order.to_dict()}), 201


@api_bp.route("/orders", methods=["GET"])
@login_required
def get_my_orders():
    user = get_current_user()
    orders = Order.query.filter_by(user_id=user.id).order_by(Order.created_at.desc()).all()
    return jsonify({"orders": [o.to_dict() for o in orders]})


@api_bp.route("/orders/<order_number>", methods=["GET"])
@login_required
def get_order_by_number(order_number):
    user = get_current_user()
    order = Order.query.filter_by(order_number=order_number).first_or_404()
    if order.user_id != user.id and user.role != "admin":
        return jsonify({"error": "Access denied"}), 403
    return jsonify({"order": order.to_dict(), "statuses": ORDER_STATUSES})


# -------------------- CUSTOMER DASHBOARD --------------------


@api_bp.route("/customer/profile", methods=["PUT"])
@login_required
def update_customer_profile():
    user = get_current_user()
    data = request.get_json(silent=True) or {}
    name = (data.get("name") or "").strip()
    phone = (data.get("phone") or "").strip()
    if not name:
        return jsonify({"error": "Name is required"}), 400
    user.name = name
    user.phone = phone
    db.session.commit()
    return jsonify({"message": "Profile updated", "user": user.to_dict()})


@api_bp.route("/customer/addresses", methods=["GET", "POST"])
@login_required
def customer_addresses():
    user = get_current_user()
    if request.method == "GET":
        addrs = Address.query.filter_by(user_id=user.id).order_by(Address.created_at.desc()).all()
        return jsonify({"addresses": [a.to_dict() for a in addrs]})

    data = request.get_json(silent=True) or {}
    required = ["full_name", "phone", "address_line", "city", "state", "pincode"]
    if not all((data.get(k) or "").strip() for k in required):
        return jsonify({"error": "All address fields are required"}), 400

    addr = Address(
        user_id=user.id,
        full_name=data["full_name"].strip(),
        phone=data["phone"].strip(),
        address_line=data["address_line"].strip(),
        city=data["city"].strip(),
        state=data["state"].strip(),
        pincode=data["pincode"].strip(),
        is_default=bool(data.get("is_default", False)),
    )
    db.session.add(addr)
    db.session.commit()
    return jsonify({"message": "Address saved", "address": addr.to_dict()}), 201


@api_bp.route("/customer/addresses/<int:addr_id>", methods=["DELETE"])
@login_required
def delete_address(addr_id):
    user = get_current_user()
    addr = Address.query.filter_by(id=addr_id, user_id=user.id).first_or_404()
    db.session.delete(addr)
    db.session.commit()
    return jsonify({"message": "Address deleted"})


# -------------------- FARMER DASHBOARD --------------------


@api_bp.route("/farmer/products", methods=["GET", "POST"])
@role_required("farmer", "admin")
def farmer_products():
    user = get_current_user()
    farmer = user.farmer_profile
    if not farmer and user.role != "admin":
        return jsonify({"error": "Farmer profile not found"}), 404

    if request.method == "GET":
        products = Product.query.filter_by(farmer_id=farmer.id, is_active=True).order_by(Product.created_at.desc()).all()
        return jsonify({"products": [p.to_dict() for p in products]})

    # Handle multipart/form-data or JSON
    if request.content_type and "multipart/form-data" in request.content_type:
        name = (request.form.get("name") or "").strip()
        description = (request.form.get("description") or "").strip()
        price = request.form.get("price", type=float)
        unit = (request.form.get("unit") or "1 kg").strip()
        stock = request.form.get("stock", type=int)
        category_id = request.form.get("category_id", type=int)
        image_file = request.files.get("image")
        try:
            image_url = save_uploaded_image(image_file, "products") if image_file and image_file.filename else None
        except ValueError as e:
            return jsonify({"error": str(e)}), 400
        if not image_url:
            image_url = (request.form.get("image_url") or "/static/images/products/tomatoes.jpg").strip()
    else:
        data = request.get_json(silent=True) or {}
        name = (data.get("name") or "").strip()
        description = (data.get("description") or "").strip()
        price = data.get("price")
        unit = (data.get("unit") or "1 kg").strip()
        stock = data.get("stock")
        category_id = data.get("category_id")
        image_url = (data.get("image_url") or "/static/images/products/tomatoes.jpg").strip()

    if not name or not description or price is None or stock is None or not category_id:
        return jsonify({"error": "Name, description, price, stock, and category are required"}), 400

    base_slug = slugify(name)
    slug = f"{base_slug}-{uuid.uuid4().hex[:6]}"

    product = Product(
        farmer_id=farmer.id,
        category_id=int(category_id),
        name=name,
        slug=slug,
        description=description,
        price=float(price),
        unit=unit,
        stock=int(stock),
        image_url=image_url,
        is_organic=True,
        is_approved=True,
        is_active=True,
    )
    db.session.add(product)
    db.session.commit()
    return jsonify({"message": "Product added successfully", "product": product.to_dict()}), 201


@api_bp.route("/farmer/products/<int:product_id>", methods=["PUT", "DELETE"])
@role_required("farmer", "admin")
def farmer_product_detail(product_id):
    user = get_current_user()
    product = Product.query.filter_by(id=product_id, is_active=True).first_or_404()
    if user.role != "admin" and (not user.farmer_profile or product.farmer_id != user.farmer_profile.id):
        return jsonify({"error": "Access denied"}), 403

    if request.method == "DELETE":
        product.is_active = False
        db.session.commit()
        return jsonify({"message": "Product deleted"})

    data = request.get_json(silent=True) or {}
    if "name" in data and data["name"].strip():
        product.name = data["name"].strip()
    if "description" in data and data["description"].strip():
        product.description = data["description"].strip()
    if "price" in data:
        product.price = float(data["price"])
    if "stock" in data:
        product.stock = int(data["stock"])
    if "unit" in data and data["unit"].strip():
        product.unit = data["unit"].strip()
    db.session.commit()
    return jsonify({"message": "Product updated", "product": product.to_dict()})


@api_bp.route("/farmer/orders", methods=["GET"])
@role_required("farmer", "admin")
def farmer_orders():
    user = get_current_user()
    farmer = user.farmer_profile
    if not farmer:
        return jsonify({"orders": []})

    order_items = OrderItem.query.filter_by(farmer_id=farmer.id).order_by(OrderItem.id.desc()).all()
    results = []
    for oi in order_items:
        results.append(
            {
                "order_item_id": oi.id,
                "order_id": oi.order_id,
                "order_number": oi.order.order_number if oi.order else "",
                "customer_name": oi.order.full_name if oi.order else "",
                "city": oi.order.city if oi.order else "",
                "product_name": oi.product_name,
                "quantity": oi.quantity,
                "subtotal": oi.subtotal,
                "status": oi.order.status if oi.order else oi.item_status,
                "created_at": oi.order.created_at.isoformat() if (oi.order and oi.order.created_at) else None,
            }
        )
    return jsonify({"orders": results, "statuses": ORDER_STATUSES})


@api_bp.route("/farmer/orders/<int:order_id>/status", methods=["PUT"])
@role_required("farmer", "admin")
def farmer_update_order_status(order_id):
    user = get_current_user()
    order = Order.query.get_or_404(order_id)
    if user.role != "admin":
        farmer = user.farmer_profile
        has_item = OrderItem.query.filter_by(order_id=order.id, farmer_id=farmer.id).first()
        if not has_item:
            return jsonify({"error": "Access denied"}), 403

    data = request.get_json(silent=True) or {}
    new_status = data.get("status")
    if new_status not in ORDER_STATUSES:
        return jsonify({"error": "Invalid order status"}), 400

    order.status = new_status
    for oi in order.items:
        oi.item_status = new_status
    db.session.commit()
    return jsonify({"message": "Order status updated", "order": order.to_dict()})


# -------------------- ADMIN DASHBOARD --------------------


@api_bp.route("/admin/overview", methods=["GET"])
@role_required("admin")
def admin_overview():
    total_customers = User.query.filter_by(role="customer").count()
    total_farmers = Farmer.query.count()
    total_products = Product.query.filter_by(is_active=True).count()
    total_orders = Order.query.count()
    total_sales = db.session.query(db.func.coalesce(db.func.sum(Order.total_amount), 0.0)).scalar()

    return jsonify(
        {
            "total_customers": total_customers,
            "total_farmers": total_farmers,
            "total_products": total_products,
            "total_orders": total_orders,
            "total_sales": round(float(total_sales or 0.0), 2),
        }
    )


@api_bp.route("/admin/users", methods=["GET"])
@role_required("admin")
def admin_users():
    users = User.query.order_by(User.created_at.desc()).all()
    return jsonify({"users": [u.to_dict() for u in users]})


@api_bp.route("/admin/users/<int:user_id>/toggle", methods=["PUT"])
@role_required("admin")
def admin_toggle_user(user_id):
    user = User.query.get_or_404(user_id)
    if user.role == "admin":
        return jsonify({"error": "Cannot deactivate admin"}), 400
    user.is_active = not user.is_active
    db.session.commit()
    return jsonify({"message": "User status updated", "user": user.to_dict()})


@api_bp.route("/admin/products", methods=["GET"])
@role_required("admin")
def admin_products():
    products = Product.query.filter_by(is_active=True).order_by(Product.created_at.desc()).all()
    return jsonify({"products": [p.to_dict() for p in products]})


@api_bp.route("/admin/products/<int:product_id>/approve", methods=["PUT"])
@role_required("admin")
def admin_approve_product(product_id):
    product = Product.query.get_or_404(product_id)
    product.is_approved = not product.is_approved
    db.session.commit()
    return jsonify({"message": "Product approval updated", "product": product.to_dict()})


@api_bp.route("/admin/orders", methods=["GET"])
@role_required("admin")
def admin_orders():
    orders = Order.query.order_by(Order.created_at.desc()).all()
    return jsonify({"orders": [o.to_dict() for o in orders], "statuses": ORDER_STATUSES})


@api_bp.route("/admin/orders/<int:order_id>/status", methods=["PUT"])
@role_required("admin")
def admin_update_order_status(order_id):
    order = Order.query.get_or_404(order_id)
    data = request.get_json(silent=True) or {}
    new_status = data.get("status")
    if new_status not in ORDER_STATUSES:
        return jsonify({"error": "Invalid order status"}), 400
    order.status = new_status
    for oi in order.items:
        oi.item_status = new_status
    db.session.commit()
    return jsonify({"message": "Order status updated", "order": order.to_dict()})


@api_bp.route("/admin/messages", methods=["GET"])
@role_required("admin")
def admin_messages():
    msgs = ContactMessage.query.order_by(ContactMessage.created_at.desc()).all()
    return jsonify({"messages": [m.to_dict() for m in msgs]})


# -------------------- CONTACT --------------------


@api_bp.route("/contact", methods=["POST"])
def submit_contact():
    data = request.get_json(silent=True) or {}
    name = (data.get("name") or "").strip()
    email = (data.get("email") or "").strip()
    phone = (data.get("phone") or "").strip()
    subject = (data.get("subject") or "").strip()
    message = (data.get("message") or "").strip()

    if not all([name, email, subject, message]):
        return jsonify({"error": "Name, email, subject, and message are required"}), 400

    msg = ContactMessage(name=name, email=email, phone=phone, subject=subject, message=message)
    db.session.add(msg)
    db.session.commit()
    return jsonify({"message": "Thank you! Your message has been received."}), 201
