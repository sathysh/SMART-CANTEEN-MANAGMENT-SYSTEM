/* ─── Global App JavaScript ─── */

/* ══════════════════════════════════
   Toast Notification
   ══════════════════════════════════ */
function showToast(message, duration = 3000) {
  const toast = document.getElementById('toast');
  if (!toast) return;
  toast.textContent = message;
  toast.classList.add('show');
  clearTimeout(toast._timeout);
  toast._timeout = setTimeout(() => toast.classList.remove('show'), duration);
}

/* ══════════════════════════════════
   Cart Badge Update
   ══════════════════════════════════ */
function updateCartBadge(count) {
  const badge = document.getElementById('cartBadge');
  if (!badge) return;
  badge.textContent = count;
  badge.classList.add('pop');
  setTimeout(() => badge.classList.remove('pop'), 300);
}

/* ══════════════════════════════════
   Add to Cart (Menu Page)
   ══════════════════════════════════ */
function addToCart(itemId, btnEl) {
  if (!itemId) return;

  const originalHTML = btnEl.innerHTML;
  btnEl.disabled = true;
  btnEl.innerHTML = '⏳ Adding...';

  fetch('/add-to-cart', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ item_id: itemId })
  })
  .then(res => res.json())
  .then(data => {
    if (data.success) {
      updateCartBadge(data.cart_count);
      btnEl.innerHTML = '✅ Added!';
      btnEl.classList.add('added');
      showToast('🛒 ' + data.message);
      setTimeout(() => {
        btnEl.innerHTML = originalHTML;
        btnEl.classList.remove('added');
        btnEl.disabled = false;
      }, 1800);
    } else {
      showToast('⚠️ ' + (data.message || 'Could not add item'));
      btnEl.innerHTML = originalHTML;
      btnEl.disabled = false;
    }
  })
  .catch(() => {
    showToast('❌ Network error. Please try again.');
    btnEl.innerHTML = originalHTML;
    btnEl.disabled = false;
  });
}

/* ══════════════════════════════════
   Flash Message Auto-Dismiss
   ══════════════════════════════════ */
function initFlashMessages() {
  const flashes = document.querySelectorAll('.flash');
  flashes.forEach((f, i) => {
    setTimeout(() => {
      f.style.transition = 'opacity 0.5s ease, transform 0.5s ease';
      f.style.opacity = '0';
      f.style.transform = 'translateX(20px)';
      setTimeout(() => f.remove(), 500);
    }, 4000 + i * 500);
  });
}

/* ══════════════════════════════════
   Password Visibility Toggle
   ══════════════════════════════════ */
function togglePassword(btnEl) {
  const inputId = btnEl.dataset.target;
  const input = document.getElementById(inputId);
  if (!input) return;
  if (input.type === 'password') {
    input.type = 'text';
    btnEl.textContent = '🙈';
  } else {
    input.type = 'password';
    btnEl.textContent = '👁️';
  }
}

/* ══════════════════════════════════
   Password Strength Meter
   ══════════════════════════════════ */
function checkPasswordStrength(password) {
  let score = 0;
  if (password.length >= 6)  score++;
  if (password.length >= 10) score++;
  if (/[A-Z]/.test(password)) score++;
  if (/[0-9]/.test(password)) score++;
  if (/[^A-Za-z0-9]/.test(password)) score++;
  return score; // 0-5
}

function updateStrengthMeter(password, meterId) {
  const meter = document.getElementById(meterId);
  if (!meter) return;
  const score = checkPasswordStrength(password);
  const labels = ['', 'Weak', 'Fair', 'Good', 'Strong', 'Very Strong'];
  const colors = ['', '#FF5252', '#FFB74D', '#FFF176', '#4CAF82', '#00C896'];
  meter.textContent = password ? labels[score] || labels[1] : '';
  meter.style.color = password ? colors[score] || colors[1] : '';
}

/* ══════════════════════════════════
   Registration Form Validation
   ══════════════════════════════════ */
function initRegisterForm() {
  const form = document.getElementById('registerForm');
  if (!form) return;

  const nameInput   = document.getElementById('name');
  const emailInput  = document.getElementById('email');
  const passInput   = document.getElementById('password');
  const confInput   = document.getElementById('confirm_password');

  if (passInput) {
    passInput.addEventListener('input', () => {
      updateStrengthMeter(passInput.value, 'strengthLabel');
      if (confInput && confInput.value) validateConfirmPass();
    });
  }

  function validateConfirmPass() {
    if (!confInput || !passInput) return;
    if (confInput.value && confInput.value !== passInput.value) {
      confInput.classList.add('error');
      confInput.classList.remove('success');
    } else if (confInput.value) {
      confInput.classList.remove('error');
      confInput.classList.add('success');
    }
  }
  if (confInput) confInput.addEventListener('input', validateConfirmPass);

  form.addEventListener('submit', function(e) {
    let valid = true;

    [nameInput, emailInput, passInput, confInput].forEach(inp => {
      if (inp && !inp.value.trim()) {
        inp.classList.add('error');
        valid = false;
      }
    });

    if (passInput && confInput && passInput.value !== confInput.value) {
      confInput.classList.add('error');
      valid = false;
    }

    if (!valid) {
      e.preventDefault();
      showToast('❌ Please fill all required fields correctly.');
    }
  });
}

/* ══════════════════════════════════
   Cart Page — Quantity Controls
   ══════════════════════════════════ */
function initCartPage() {
  // Delegated events
  const list = document.getElementById('cartItemsList');
  if (!list) return;

  list.addEventListener('click', function(e) {
    const btn = e.target.closest('[data-action]');
    if (!btn) return;

    const action  = btn.dataset.action;
    const itemId  = btn.dataset.id;
    if (!itemId) return;

    if (action === 'decrease' || action === 'remove') {
      cartAjax(itemId, action);
    } else if (action === 'increase') {
      // increase: call add-to-cart
      fetch('/add-to-cart', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ item_id: parseInt(itemId) })
      })
      .then(r => r.json())
      .then(data => {
        if (data.success) {
          updateCartBadge(data.cart_count);
          refreshCartView();
        }
      });
    }
  });
}

function cartAjax(itemId, action) {
  fetch('/remove-from-cart', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ item_id: parseInt(itemId), action: action })
  })
  .then(r => r.json())
  .then(data => {
    if (data.success) {
      updateCartBadge(data.cart_count);
      renderCartItems(data);
    }
  });
}

function renderCartItems(data) {
  const list = document.getElementById('cartItemsList');
  const summaryEl = document.getElementById('cartSummaryBox');

  if (data.cart.length === 0) {
    location.reload(); // let server render empty state
    return;
  }

  // Re-render each row
  list.querySelectorAll('.cart-item').forEach(row => {
    const id   = row.dataset.id;
    const item = data.cart.find(c => String(c.id) === String(id));
    if (!item) {
      row.style.opacity = '0';
      setTimeout(() => row.remove(), 300);
    } else {
      row.querySelector('.qty-num').textContent = item.qty;
      row.querySelector('.cart-item-price').innerHTML =
        `₹${(item.price * item.qty).toFixed(0)} <span class="cart-item-unit">₹${item.price} × ${item.qty}</span>`;
    }
  });

  // Update summary
  if (summaryEl) {
    summaryEl.querySelector('#sumSubtotal').textContent = '₹' + data.subtotal.toFixed(0);
    summaryEl.querySelector('#sumTax').textContent      = '₹' + data.tax.toFixed(2);
    summaryEl.querySelector('#sumTotal').textContent    = '₹' + data.total.toFixed(0);
  }
}

function refreshCartView() {
  location.reload();
}

/* ══════════════════════════════════
   Place Order
   ══════════════════════════════════ */
function placeOrder() {
  // Redirect to payment page (matches the backend route /payment and cart.html flow)
  window.location.href = '/payment';
}

/* ══════════════════════════════════
   Navbar scroll effect
   ══════════════════════════════════ */
function initNavbar() {
  const nav = document.getElementById('mainNavbar');
  if (!nav) return;
  window.addEventListener('scroll', () => {
    nav.style.background = window.scrollY > 10
      ? 'rgba(15,15,26,0.97)'
      : 'rgba(15,15,26,0.9)';
  }, { passive: true });
}

/* ══════════════════════════════════
   Category Filter (Menu)
   ══════════════════════════════════ */
function filterCategory(category) {
  const url = new URL(window.location.href);
  url.searchParams.set('category', category);
  url.searchParams.delete('search');
  window.location.href = url.toString();
}

/* ══════════════════════════════════
   Search (Menu)
   ══════════════════════════════════ */
function initMenuSearchSubmit() {
  // Called on explicit form submit (Enter key) — navigate immediately
  const searchInput = document.getElementById('menuSearch');
  if (!searchInput) return;
  const url = new URL(window.location.href);
  url.searchParams.set('search', searchInput.value);
  if (!url.searchParams.get('category')) {
    url.searchParams.set('category', 'All');
  }
  window.location.href = url.toString();
}

function initMenuSearch() {
  const searchInput = document.getElementById('menuSearch');
  if (!searchInput) return;
  let searchTimer;
  searchInput.addEventListener('input', () => {
    clearTimeout(searchTimer);
    searchTimer = setTimeout(() => {
      initMenuSearchSubmit();
    }, 600);
  });
}

/* ══════════════════════════════════
   Init on DOM ready
   ══════════════════════════════════ */
document.addEventListener('DOMContentLoaded', () => {
  initFlashMessages();
  initNavbar();
  initRegisterForm();
  initCartPage();
  initMenuSearch();
});
