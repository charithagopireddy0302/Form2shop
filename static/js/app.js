function getCsrfToken() {
  const meta = document.querySelector('meta[name="csrf-token"]');
  return meta ? meta.getAttribute('content') : '';
}

async function apiFetch(url, options = {}) {
  const headers = options.headers || {};
  if (!(options.body instanceof FormData)) {
    headers['Content-Type'] = headers['Content-Type'] || 'application/json';
  }
  headers['X-CSRFToken'] = getCsrfToken();

  const res = await fetch(url, { ...options, headers });
  const data = await res.json().catch(() => ({}));
  if (!res.ok) {
    throw new Error(data.error || 'Request failed');
  }
  return data;
}

function showToast(message, showCartLink = false) {
  const toast = document.getElementById('f2h-toast');
  if (!toast) return;
  const viewText = typeof t === 'function' ? t('btn_view_cart') : 'View Cart';
  toast.innerHTML = showCartLink
    ? `<span>${message}</span> <a href="/cart">${viewText}</a>`
    : `<span>${message}</span>`;
  toast.classList.add('show');
  clearTimeout(window._toastTimer);
  window._toastTimer = setTimeout(() => toast.classList.remove('show'), 3200);
}

function syncCartToLocalStorage(cartData) {
  const map = {};
  const fullCart = {};
  (cartData.items || []).forEach(i => {
    map[i.product_id] = i.quantity;
    fullCart[i.product_id] = {
      id: i.product_id,
      name_en: i.name_en || i.name,
      name_te: i.name_te || i.name,
      name_hi: i.name_hi || i.name,
      price: i.price,
      unit: i.unit,
      image: i.image_url,
      qty: i.quantity,
    };
  });
  localStorage.setItem('f2h_cart_map', JSON.stringify(map));
  localStorage.setItem('farm2home_cart', JSON.stringify(fullCart));

  const badge = document.getElementById('nav-cart-count');
  if (badge) badge.textContent = cartData.count || 0;

  const bar = document.getElementById('floating-cart-bar');
  const summary = document.getElementById('floating-cart-summary');
  if (bar && summary) {
    if ((cartData.count || 0) > 0 && window.location.pathname !== '/cart' && window.location.pathname !== '/checkout') {
      summary.textContent = `${cartData.count} item${cartData.count > 1 ? 's' : ''} • ₹${cartData.subtotal}`;
      bar.style.display = 'flex';
    } else {
      bar.style.display = 'none';
    }
  }
  renderAllSteppers();
}

function getCartQty(productId) {
  try {
    const map = JSON.parse(localStorage.getItem('f2h_cart_map') || '{}');
    return map[productId] || 0;
  } catch {
    return 0;
  }
}

function renderStepperHtml(productId, qty) {
  const addLabel = typeof t === 'function' ? t('btn_add') : 'ADD';
  if (qty <= 0) {
    return `<button class="btn btn-primary btn-sm" onclick="addToCart(${productId}, 1)">${addLabel}</button>`;
  }
  return `
    <div class="qty-stepper" style="display:inline-flex;align-items:center;border:1.5px solid var(--green-dark);border-radius:8px;overflow:hidden;background:var(--white);">
      <button type="button" onclick="updateStepperQty(${productId}, ${qty - 1})" style="border:none;background:var(--green-light);color:var(--green-dark);padding:5px 10px;font-weight:700;cursor:pointer;">-</button>
      <span style="padding:0 10px;font-weight:700;font-size:0.9rem;color:var(--green-dark);">${qty}</span>
      <button type="button" onclick="updateStepperQty(${productId}, ${qty + 1})" style="border:none;background:var(--green-light);color:var(--green-dark);padding:5px 10px;font-weight:700;cursor:pointer;">+</button>
    </div>
  `;
}

function renderAllSteppers() {
  document.querySelectorAll('[data-stepper-pid]').forEach(el => {
    const pid = parseInt(el.getAttribute('data-stepper-pid'), 10);
    el.innerHTML = renderStepperHtml(pid, getCartQty(pid));
  });
}

async function updateCartCount() {
  try {
    const data = await apiFetch('/api/cart');
    syncCartToLocalStorage(data);
  } catch (e) {
    // ignore
  }
}

async function addToCart(productId, quantity = 1) {
  try {
    const data = await apiFetch('/api/cart/add', {
      method: 'POST',
      body: JSON.stringify({ product_id: productId, quantity }),
    });
    syncCartToLocalStorage(data);
    showToast(data.message || 'Added to cart', true);
  } catch (err) {
    showToast(err.message, false);
  }
}

async function updateStepperQty(productId, newQty) {
  try {
    const data = await apiFetch('/api/cart/update', {
      method: 'POST',
      body: JSON.stringify({ product_id: productId, quantity: newQty }),
    });
    syncCartToLocalStorage(data);
  } catch (err) {
    showToast(err.message, false);
  }
}

async function logoutUser() {
  try {
    await apiFetch('/api/auth/logout', { method: 'POST' });
    window.location.href = '/';
  } catch (err) {
    showToast(err.message);
  }
}

document.addEventListener('DOMContentLoaded', updateCartCount);
window.addEventListener('f2h:langchange', renderAllSteppers);
