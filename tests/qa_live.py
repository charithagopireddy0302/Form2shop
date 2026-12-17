import re
import requests

BASE = "http://127.0.0.1:5000"
s = requests.Session()

for path in ["/", "/products", "/categories", "/cart", "/login", "/register", "/about", "/contact", "/products/1"]:
    r = s.get(BASE + path)
    assert r.status_code == 200, f"{path} returned {r.status_code}"
print("PASS: All public pages return 200")

prods = s.get(BASE + "/api/products").json()["products"]
assert len(prods) >= 13, "Expected at least 13 products"
for p in prods:
    img_r = s.get(BASE + p["image_url"])
    assert img_r.status_code == 200 and len(img_r.content) > 5000, f"Broken image for {p['name']}: {p['image_url']}"
print(f"PASS: All {len(prods)} product images load cleanly")


def get_csrf(sess):
    html = sess.get(BASE + "/login").text
    m = re.search(r'name="csrf-token" content="([^"]+)"', html)
    return m.group(1) if m else ""


cs = requests.Session()
csrf = get_csrf(cs)
r = cs.post(BASE + "/api/auth/login", json={"email": "customer@farm2home.in", "password": "Customer@123"}, headers={"X-CSRFToken": csrf})
assert r.status_code == 200, f"Customer login failed: {r.text}"

tomato = next(p for p in prods if "Tomatoes" in p["name"])
r = cs.post(BASE + "/api/cart/add", json={"product_id": tomato["id"], "quantity": 2}, headers={"X-CSRFToken": csrf})
assert r.status_code == 200 and r.json()["count"] >= 2

r = cs.get(BASE + "/api/cart")
assert r.status_code == 200 and r.json()["count"] >= 2
print("PASS: Customer cart persisted in DB")

r = cs.get(BASE + "/api/admin/overview")
assert r.status_code == 403, f"Expected 403 for customer on admin, got {r.status_code}"
print("PASS: Role-based access control blocks customer from admin")

r = cs.post(BASE + "/api/orders/checkout", json={
    "full_name": "Aarav Sharma",
    "phone": "9811223344",
    "address_line": "42 Green Park",
    "city": "Pune",
    "state": "Maharashtra",
    "pincode": "411001",
    "payment_method": "COD",
}, headers={"X-CSRFToken": csrf})
assert r.status_code == 201, f"Checkout failed: {r.text}"
order = r.json()["order"]
print("PASS: Checkout created order", order["order_number"])

r = cs.get(BASE + "/api/orders")
assert any(o["order_number"] == order["order_number"] for o in r.json()["orders"])
print("PASS: Order appears in customer order history")

fs = requests.Session()
fcsrf = get_csrf(fs)
r = fs.post(BASE + "/api/auth/login", json={"email": "rameshwar@farm2home.in", "password": "Farmer@123"}, headers={"X-CSRFToken": fcsrf})
assert r.status_code == 200
r = fs.get(BASE + "/api/farmer/orders")
assert any(o["order_number"] == order["order_number"] for o in r.json()["orders"])
r = fs.put(BASE + f"/api/farmer/orders/{order['id']}/status", json={"status": "Order Confirmed"}, headers={"X-CSRFToken": fcsrf})
assert r.status_code == 200 and r.json()["order"]["status"] == "Order Confirmed"
print("PASS: Farmer sees order and updated status to Order Confirmed")

ads = requests.Session()
acsrf = get_csrf(ads)
r = ads.post(BASE + "/api/auth/login", json={"email": "admin@farm2home.in", "password": "Admin@123"}, headers={"X-CSRFToken": acsrf})
assert r.status_code == 200
r = ads.get(BASE + "/api/admin/overview")
assert r.status_code == 200 and r.json()["total_orders"] >= 1
print("PASS: Admin overview verified:", r.json())
