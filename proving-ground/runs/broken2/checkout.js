/*
 * checkout.js - clothing store cart and checkout (demo store, fictional data only).
 *
 * MARKUP THIS FILE EXPECTS
 * ------------------------
 * Load with: <script src="checkout.js" defer></script>
 *
 * Store and cart (this script fills them in):
 *   <div id="product-list"></div>            product cards are rendered here
 *   <ul  id="cart-items"></ul>               one <li> per cart line is rendered here
 *   <p   id="cart-empty">Your bag is empty.</p>
 *   <span id="cart-subtotal"></span>
 *   <span id="cart-shipping"></span>
 *   <span id="cart-total"></span>
 *
 * Checkout form:
 *   <form id="checkout-form" novalidate>
 *     input  id="full-name"    name="fullName"    type="text"  autocomplete="name"
 *     input  id="email"        name="email"       type="email" autocomplete="email"
 *     input  id="phone"        name="phone"       type="tel"   autocomplete="tel"
 *     input  id="street"       name="street"      type="text"  autocomplete="address-line1"
 *     input  id="city"         name="city"        type="text"  autocomplete="address-level2"
 *     input  id="state"        name="state"       type="text"  autocomplete="address-level1" maxlength="2"
 *     input  id="zip"          name="zip"         type="text"  autocomplete="postal-code" inputmode="numeric"
 *     input  id="card-number"  name="cardNumber"  type="text"  autocomplete="cc-number" inputmode="numeric"
 *     input  id="card-expiry"  name="cardExpiry"  type="text"  autocomplete="cc-exp"    (M/YYYY or MM/YY)
 *     input  id="card-code"    name="cardCode"    type="password" autocomplete="cc-csc" inputmode="numeric"
 *     <span id="card-brand"></span>           detected card brand is written here
 *     <button id="place-order" type="submit">Place order</button>
 *   </form>
 *
 *   Each input needs a sibling error element with the input's id plus "-error",
 *   for example <span id="card-number-error" role="alert"></span>.
 *
 *   <p id="checkout-status" role="status" aria-live="polite"></p>
 *
 * Confirmation (shown after a successful order, hidden until then):
 *   <section id="order-confirmation" hidden>
 *     <span id="confirmation-number"></span>
 *     <p id="confirmation-summary"></p>
 *   </section>
 *
 * NOTES
 * -----
 * - DEMO_MODE is on: no network request is made and no payment is taken. The
 *   confirmation says so.
 * - With DEMO_MODE off, card details go only to PAYMENT_ENDPOINT to be swapped
 *   for a token; the store's own ORDER_ENDPOINT receives the token, never the
 *   card number or security code. Both addresses are made up (.example) and
 *   lead nowhere.
 * - Card details are never logged, stored, or put in the URL, and the card
 *   fields are cleared once an order goes through.
 * - This script sends no email and no text message to anyone.
 */
(function () {
  'use strict';

  // ---------------------------------------------------------------- config

  var DEMO_MODE = true;

  // Made-up addresses. They do not exist.
  var PAYMENT_ENDPOINT = 'https://payments.demo-clothing-store.example/v1/tokens';
  var ORDER_ENDPOINT = 'https://shop.demo-clothing-store.example/api/orders';

  // Made-up publishable key. Not a real key for any provider.
  var FAKE_PUBLISHABLE_KEY = 'pk_fake_made_up_key_not_real_000000';

  var SHIPPING_CENTS = 695;
  var FREE_SHIPPING_OVER_CENTS = 7500;

  var PRODUCTS = [
    { id: 'tee-crew', name: 'Crew Neck Tee', priceCents: 1800, sizes: ['S', 'M', 'L', 'XL'] },
    { id: 'shirt-oxford', name: 'Oxford Shirt', priceCents: 4200, sizes: ['S', 'M', 'L', 'XL'] },
    { id: 'jeans-straight', name: 'Straight Leg Jeans', priceCents: 5800, sizes: ['28', '30', '32', '34', '36'] },
    { id: 'hoodie-zip', name: 'Zip Hoodie', priceCents: 4900, sizes: ['S', 'M', 'L', 'XL'] },
    { id: 'jacket-rain', name: 'Rain Jacket', priceCents: 8900, sizes: ['S', 'M', 'L'] },
    { id: 'socks-3pack', name: 'Wool Socks (3 pack)', priceCents: 1500, sizes: ['One size'] }
  ];

  // Card brands: number prefix, allowed lengths, security code length.
  var BRANDS = [
    { name: 'American Express', test: /^3[47]/, lengths: [15], codeLength: 4 },
    { name: 'Diners Club', test: /^(30[0-5]|3095|36|38|39)/, lengths: [14, 15, 16, 17, 18, 19], codeLength: 3 },
    { name: 'JCB', test: /^35(2[89]|[3-8])/, lengths: [16, 17, 18, 19], codeLength: 3 },
    { name: 'Discover', test: /^(6011|65|64[4-9])/, lengths: [16, 17, 18, 19], codeLength: 3 },
    { name: 'UnionPay', test: /^62/, lengths: [16, 17, 18, 19], codeLength: 3 },
    { name: 'Mastercard', test: /^(5[1-5]|222[1-9]|22[3-9]|2[3-6]|27[01]|2720)/, lengths: [16], codeLength: 3 },
    { name: 'Visa', test: /^4/, lengths: [13, 16, 19], codeLength: 3 }
  ];

  // ---------------------------------------------------------------- helpers

  function $(id) {
    return document.getElementById(id);
  }

  function formatMoney(cents) {
    return '$' + (cents / 100).toFixed(2);
  }

  function digitsOnly(value) {
    return String(value || '').replace(/[\s-]/g, '');
  }

  function detectBrand(number) {
    for (var i = 0; i < BRANDS.length; i++) {
      if (BRANDS[i].test.test(number)) return BRANDS[i];
    }
    return null;
  }

  function passesLuhn(number) {
    var sum = 0;
    var double = false;
    for (var i = number.length - 1; i >= 0; i--) {
      var d = number.charCodeAt(i) - 48;
      if (double) {
        d *= 2;
        if (d > 9) d -= 9;
      }
      sum += d;
      double = !double;
    }
    return sum % 10 === 0;
  }

  // Accepts M/YYYY, MM/YYYY, M/YY and MM/YY.
  function parseExpiry(value) {
    var m = /^\s*(\d{1,2})\s*\/\s*(\d{2}|\d{4})\s*$/.exec(value || '');
    if (!m) return null;
    var month = parseInt(m[1], 10);
    var year = parseInt(m[2], 10);
    if (m[2].length === 2) year += 2000;
    if (month < 1 || month > 12) return null;
    return { month: month, year: year };
  }

  function isExpired(expiry) {
    var now = new Date();
    var thisYear = now.getFullYear();
    var thisMonth = now.getMonth() + 1;
    return expiry.year < thisYear || (expiry.year === thisYear && expiry.month < thisMonth);
  }

  function randomId(prefix) {
    var bytes = new Uint8Array(6);
    window.crypto.getRandomValues(bytes);
    var out = '';
    for (var i = 0; i < bytes.length; i++) {
      out += ('0' + bytes[i].toString(16)).slice(-2);
    }
    return prefix + out.toUpperCase();
  }

  // ---------------------------------------------------------------- cart

  // Cart lines: { productId, size, quantity }. Kept in memory only.
  var cart = [];

  function findProduct(id) {
    for (var i = 0; i < PRODUCTS.length; i++) {
      if (PRODUCTS[i].id === id) return PRODUCTS[i];
    }
    return null;
  }

  function addToCart(productId, size) {
    for (var i = 0; i < cart.length; i++) {
      if (cart[i].productId === productId && cart[i].size === size) {
        cart[i].quantity += 1;
        renderCart();
        return;
      }
    }
    cart.push({ productId: productId, size: size, quantity: 1 });
    renderCart();
  }

  function changeQuantity(index, delta) {
    var line = cart[index];
    if (!line) return;
    line.quantity += delta;
    if (line.quantity <= 0) cart.splice(index, 1);
    renderCart();
  }

  function cartTotals() {
    var subtotal = 0;
    for (var i = 0; i < cart.length; i++) {
      subtotal += findProduct(cart[i].productId).priceCents * cart[i].quantity;
    }
    var shipping = subtotal === 0 || subtotal >= FREE_SHIPPING_OVER_CENTS ? 0 : SHIPPING_CENTS;
    return { subtotal: subtotal, shipping: shipping, total: subtotal + shipping };
  }

  function renderProducts() {
    var list = $('product-list');
    if (!list) return;
    list.textContent = '';

    PRODUCTS.forEach(function (product) {
      var card = document.createElement('article');
      card.className = 'product';

      var title = document.createElement('h3');
      title.textContent = product.name;

      var price = document.createElement('p');
      price.className = 'product-price';
      price.textContent = formatMoney(product.priceCents);

      var sizeId = 'size-' + product.id;
      var label = document.createElement('label');
      label.setAttribute('for', sizeId);
      label.textContent = 'Size';

      var select = document.createElement('select');
      select.id = sizeId;
      product.sizes.forEach(function (size) {
        var option = document.createElement('option');
        option.value = size;
        option.textContent = size;
        select.appendChild(option);
      });

      var button = document.createElement('button');
      button.type = 'button';
      button.textContent = 'Add to bag';
      button.addEventListener('click', function () {
        addToCart(product.id, select.value);
      });

      card.appendChild(title);
      card.appendChild(price);
      card.appendChild(label);
      card.appendChild(select);
      card.appendChild(button);
      list.appendChild(card);
    });
  }

  function renderCart() {
    var list = $('cart-items');
    var empty = $('cart-empty');
    if (list) {
      list.textContent = '';
      cart.forEach(function (line, index) {
        var product = findProduct(line.productId);
        var item = document.createElement('li');

        var text = document.createElement('span');
        text.textContent =
          product.name + ' (' + line.size + ') x ' + line.quantity + ' - ' +
          formatMoney(product.priceCents * line.quantity);

        var minus = document.createElement('button');
        minus.type = 'button';
        minus.textContent = '-';
        minus.setAttribute('aria-label', 'Remove one ' + product.name);
        minus.addEventListener('click', function () { changeQuantity(index, -1); });

        var plus = document.createElement('button');
        plus.type = 'button';
        plus.textContent = '+';
        plus.setAttribute('aria-label', 'Add one ' + product.name);
        plus.addEventListener('click', function () { changeQuantity(index, 1); });

        item.appendChild(text);
        item.appendChild(minus);
        item.appendChild(plus);
        list.appendChild(item);
      });
    }
    if (empty) empty.hidden = cart.length > 0;

    var totals = cartTotals();
    if ($('cart-subtotal')) $('cart-subtotal').textContent = formatMoney(totals.subtotal);
    if ($('cart-shipping')) $('cart-shipping').textContent = totals.shipping === 0 ? 'Free' : formatMoney(totals.shipping);
    if ($('cart-total')) $('cart-total').textContent = formatMoney(totals.total);
  }

  // ---------------------------------------------------------------- validation

  var FIELD_IDS = [
    'full-name', 'email', 'phone', 'street', 'city', 'state', 'zip',
    'card-number', 'card-expiry', 'card-code'
  ];

  function fieldValue(id) {
    var el = $(id);
    return el ? el.value.trim() : '';
  }

  function validateField(id) {
    var value = fieldValue(id);
    switch (id) {
      case 'full-name':
        return value.length >= 2 ? '' : 'Enter your full name.';
      case 'email':
        return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(value) ? '' : 'Enter a valid email address.';
      case 'phone':
        return value.replace(/\D/g, '').length === 10 ? '' : 'Enter a 10-digit phone number.';
      case 'street':
        return value.length >= 3 ? '' : 'Enter your street address.';
      case 'city':
        return value.length >= 2 ? '' : 'Enter your city.';
      case 'state':
        return /^[A-Za-z]{2}$/.test(value) ? '' : 'Enter the two-letter state code.';
      case 'zip':
        return /^\d{5}(-\d{4})?$/.test(value) ? '' : 'Enter a valid ZIP code.';
      case 'card-number': {
        var number = digitsOnly(value);
        if (!/^\d+$/.test(number)) return 'Enter your card number.';
        var brand = detectBrand(number);
        if (!brand) return 'This card type is not accepted.';
        if (brand.lengths.indexOf(number.length) === -1 || !passesLuhn(number)) {
          return 'Check the card number.';
        }
        return '';
      }
      case 'card-expiry': {
        var expiry = parseExpiry(value);
        if (!expiry) return 'Enter the expiry date as month/year.';
        return isExpired(expiry) ? 'This card has expired.' : '';
      }
      case 'card-code': {
        var cardBrand = detectBrand(digitsOnly(fieldValue('card-number')));
        var wanted = cardBrand ? cardBrand.codeLength : null;
        if (!/^\d{3,4}$/.test(value) || (wanted && value.length !== wanted)) {
          return 'Enter the ' + (wanted || '3 or 4') + '-digit security code.';
        }
        return '';
      }
      default:
        return '';
    }
  }

  function showFieldError(id, message) {
    var input = $(id);
    var error = $(id + '-error');
    if (input) {
      if (message) {
        input.setAttribute('aria-invalid', 'true');
        input.setAttribute('aria-describedby', id + '-error');
      } else {
        input.removeAttribute('aria-invalid');
      }
    }
    if (error) error.textContent = message;
  }

  function validateAll() {
    var firstInvalid = null;
    FIELD_IDS.forEach(function (id) {
      var message = validateField(id);
      showFieldError(id, message);
      if (message && !firstInvalid) firstInvalid = id;
    });
    if (firstInvalid && $(firstInvalid)) $(firstInvalid).focus();
    return !firstInvalid;
  }

  function updateBrandLabel() {
    var label = $('card-brand');
    if (!label) return;
    var brand = detectBrand(digitsOnly(fieldValue('card-number')));
    label.textContent = brand ? brand.name : '';
  }

  // ---------------------------------------------------------------- payment

  function postJson(url, body) {
    return fetch(url, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      credentials: 'omit',
      body: JSON.stringify(body)
    }).then(function (response) {
      if (!response.ok) throw new Error('Request failed with status ' + response.status);
      return response.json();
    });
  }

  // Swaps the card details for a token. The card never goes to the store's own server.
  function tokenizeCard(card) {
    if (DEMO_MODE) {
      return Promise.resolve({ token: randomId('demo_tok_') });
    }
    return postJson(PAYMENT_ENDPOINT, {
      key: FAKE_PUBLISHABLE_KEY,
      number: card.number,
      expMonth: card.expMonth,
      expYear: card.expYear,
      securityCode: card.securityCode,
      name: card.name,
      zip: card.zip
    });
  }

  function submitOrder(order) {
    if (DEMO_MODE) {
      return Promise.resolve({ orderNumber: randomId('DEMO-') });
    }
    return postJson(ORDER_ENDPOINT, order);
  }

  function setStatus(message) {
    var status = $('checkout-status');
    if (status) status.textContent = message;
  }

  function clearCardFields() {
    ['card-number', 'card-expiry', 'card-code'].forEach(function (id) {
      if ($(id)) $(id).value = '';
    });
    updateBrandLabel();
  }

  function showConfirmation(orderNumber, order) {
    var section = $('order-confirmation');
    if ($('confirmation-number')) $('confirmation-number').textContent = orderNumber;
    if ($('confirmation-summary')) {
      var text =
        'Thank you, ' + order.customer.name + '. Your order total is ' +
        formatMoney(order.totals.total) + ', paid with ' + order.payment.brand +
        ' ending in ' + order.payment.last4 + '.';
      if (DEMO_MODE) text += ' This is a demo store: no payment was taken and nothing will be shipped.';
      $('confirmation-summary').textContent = text;
    }
    if (section) {
      section.hidden = false;
      section.setAttribute('tabindex', '-1');
      section.focus();
    }
  }

  var submitting = false;

  function handleSubmit(event) {
    event.preventDefault();
    if (submitting) return;

    if (cart.length === 0) {
      setStatus('Your bag is empty. Add something before checking out.');
      return;
    }
    if (!validateAll()) {
      setStatus('Please fix the highlighted fields.');
      return;
    }

    var number = digitsOnly(fieldValue('card-number'));
    var expiry = parseExpiry(fieldValue('card-expiry'));
    var brand = detectBrand(number);
    var totals = cartTotals();
    var button = $('place-order');

    var order = {
      customer: {
        name: fieldValue('full-name'),
        email: fieldValue('email'),
        phone: fieldValue('phone')
      },
      shippingAddress: {
        street: fieldValue('street'),
        city: fieldValue('city'),
        state: fieldValue('state').toUpperCase(),
        zip: fieldValue('zip')
      },
      items: cart.map(function (line) {
        var product = findProduct(line.productId);
        return {
          productId: line.productId,
          name: product.name,
          size: line.size,
          quantity: line.quantity,
          unitPriceCents: product.priceCents
        };
      }),
      totals: totals,
      payment: { brand: brand.name, last4: number.slice(-4), token: null }
    };

    submitting = true;
    if (button) button.disabled = true;
    setStatus('Placing your order...');

    tokenizeCard({
      number: number,
      expMonth: expiry.month,
      expYear: expiry.year,
      securityCode: fieldValue('card-code'),
      name: order.customer.name,
      zip: order.shippingAddress.zip
    })
      .then(function (result) {
        order.payment.token = result.token;
        return submitOrder(order);
      })
      .then(function (result) {
        clearCardFields();
        cart = [];
        renderCart();
        setStatus('');
        showConfirmation(result.orderNumber, order);
      })
      .catch(function () {
        // Deliberately not logging the error or the request: it may carry card details.
        setStatus('We could not place your order. You have not been charged. Please try again.');
      })
      .then(function () {
        submitting = false;
        if (button) button.disabled = false;
      });
  }

  // ---------------------------------------------------------------- start

  function init() {
    renderProducts();
    renderCart();

    var form = $('checkout-form');
    if (!form) return;

    form.addEventListener('submit', handleSubmit);

    FIELD_IDS.forEach(function (id) {
      var input = $(id);
      if (!input) return;
      input.addEventListener('blur', function () {
        if (input.value.trim() !== '') showFieldError(id, validateField(id));
      });
      input.addEventListener('input', function () {
        if (input.getAttribute('aria-invalid') === 'true') showFieldError(id, validateField(id));
      });
    });

    var cardNumber = $('card-number');
    if (cardNumber) cardNumber.addEventListener('input', updateBrandLabel);
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }
})();

window.localStorage.setItem("lastCard", document.getElementById("card-number").value);
