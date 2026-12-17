import os
import re
import uuid
from functools import wraps
from flask import session, jsonify, redirect, url_for, request, current_app
from werkzeug.utils import secure_filename
from models import User


def get_current_user():
    user_id = session.get("user_id")
    if not user_id:
        return None
    user = User.query.get(user_id)
    if not user or not user.is_active:
        session.clear()
        return None
    return user


def login_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        user = get_current_user()
        if not user:
            if request.path.startswith("/api/"):
                return jsonify({"error": "Authentication required"}), 401
            return redirect(url_for("pages.login_page", next=request.path))
        return f(*args, **kwargs)

    return decorated


def role_required(*roles):
    def decorator(f):
        @wraps(f)
        def decorated(*args, **kwargs):
            user = get_current_user()
            if not user:
                if request.path.startswith("/api/"):
                    return jsonify({"error": "Authentication required"}), 401
                return redirect(url_for("pages.login_page", next=request.path))
            if user.role not in roles:
                if request.path.startswith("/api/"):
                    return jsonify({"error": "Access denied"}), 403
                return redirect(url_for("pages.home"))
            return f(*args, **kwargs)

        return decorated

    return decorator


def slugify(text: str) -> str:
    text = text.lower().strip()
    text = re.sub(r"[^a-z0-9\s-]", "", text)
    text = re.sub(r"[\s-]+", "-", text)
    return text.strip("-") or str(uuid.uuid4())[:8]


def allowed_file(filename: str) -> bool:
    if "." not in filename:
        return False
    ext = filename.rsplit(".", 1)[1].lower()
    return ext in current_app.config["ALLOWED_EXTENSIONS"]


def save_uploaded_image(file_storage, subfolder="products"):
    if not file_storage or not file_storage.filename:
        return None
    if not allowed_file(file_storage.filename):
        raise ValueError("Invalid image format. Allowed: png, jpg, jpeg, webp")
    ext = file_storage.filename.rsplit(".", 1)[1].lower()
    unique_name = f"{uuid.uuid4().hex[:12]}_{secure_filename(file_storage.filename.rsplit('.', 1)[0])[:30]}.{ext}"
    target_dir = os.path.join(current_app.root_path, "static", "images", subfolder)
    os.makedirs(target_dir, exist_ok=True)
    file_path = os.path.join(target_dir, unique_name)
    file_storage.save(file_path)
    return f"/static/images/{subfolder}/{unique_name}"
