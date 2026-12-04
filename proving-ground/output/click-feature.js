// Maple & Thread (fictional store) - product page wishlist button.
//
// Expected markup, one button per clothing item:
//
//   <button type="button" class="wishlist-button"
//           data-product-id="mt-1042"
//           data-product-name="Wool Cardigan">
//     Add to wishlist
//   </button>
//
// Clicking the button saves the product to the wishlist and changes the
// button so the customer can see it has been saved. Clicking again removes it.
// The wishlist is kept in the browser's localStorage. No checkout, cart,
// payment or account code is involved.

(function () {
  'use strict';

  var STORAGE_KEY = 'mapleAndThread.wishlist';
  var BUTTON_SELECTOR = '.wishlist-button';
  var SAVED_CLASS = 'wishlist-button--saved';
  var LABEL_ADD = 'Add to wishlist';
  var LABEL_SAVED = 'Saved to wishlist ♥';

  // Used when localStorage is unavailable (private mode, storage disabled).
  var memoryWishlist = [];

  function isValidItem(item) {
    return (
      item !== null &&
      typeof item === 'object' &&
      typeof item.id === 'string' &&
      item.id !== '' &&
      typeof item.name === 'string'
    );
  }

  function loadWishlist() {
    try {
      var raw = window.localStorage.getItem(STORAGE_KEY);
      if (!raw) {
        return memoryWishlist.slice();
      }
      var parsed = JSON.parse(raw);
      if (!Array.isArray(parsed)) {
        return [];
      }
      return parsed.filter(isValidItem);
    } catch (err) {
      return memoryWishlist.slice();
    }
  }

  function saveWishlist(items) {
    memoryWishlist = items.slice();
    try {
      window.localStorage.setItem(STORAGE_KEY, JSON.stringify(items));
    } catch (err) {
      // Storage is full or blocked. The in-memory copy keeps the page working.
    }
  }

  function indexOfProduct(items, productId) {
    for (var i = 0; i < items.length; i++) {
      if (items[i].id === productId) {
        return i;
      }
    }
    return -1;
  }

  function isSaved(productId) {
    return indexOfProduct(loadWishlist(), productId) !== -1;
  }

  // Adds the product if it is not saved, removes it if it is.
  // Returns true when the product ends up saved.
  function toggleProduct(productId, productName) {
    var items = loadWishlist();
    var index = indexOfProduct(items, productId);

    if (index === -1) {
      items.push({
        id: productId,
        name: productName,
        addedAt: new Date().toISOString()
      });
      saveWishlist(items);
      return true;
    }

    items.splice(index, 1);
    saveWishlist(items);
    return false;
  }

  function renderButton(button, saved) {
    button.classList.toggle(SAVED_CLASS, saved);
    button.setAttribute('aria-pressed', saved ? 'true' : 'false');
    button.textContent = saved ? LABEL_SAVED : LABEL_ADD;
  }

  function renderAllButtons() {
    var buttons = document.querySelectorAll(BUTTON_SELECTOR);
    for (var i = 0; i < buttons.length; i++) {
      var productId = buttons[i].getAttribute('data-product-id');
      if (productId) {
        renderButton(buttons[i], isSaved(productId));
      }
    }
  }

  function handleClick(event) {
    var target = event.target;
    if (!target || typeof target.closest !== 'function') {
      return;
    }

    var button = target.closest(BUTTON_SELECTOR);
    if (!button) {
      return;
    }

    var productId = button.getAttribute('data-product-id');
    if (!productId) {
      return;
    }

    var productName = button.getAttribute('data-product-name') || '';
    var saved = toggleProduct(productId, productName);

    // Update every button for this product, in case it appears more than once.
    var buttons = document.querySelectorAll(BUTTON_SELECTOR);
    for (var i = 0; i < buttons.length; i++) {
      if (buttons[i].getAttribute('data-product-id') === productId) {
        renderButton(buttons[i], saved);
      }
    }

    document.dispatchEvent(
      new CustomEvent('wishlist:change', {
        detail: { productId: productId, saved: saved, count: loadWishlist().length }
      })
    );
  }

  function init() {
    renderAllButtons();
    document.addEventListener('click', handleClick);

    // Keep buttons in step when the wishlist changes in another tab.
    window.addEventListener('storage', function (event) {
      if (event.key === STORAGE_KEY) {
        renderAllButtons();
      }
    });
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }
})();
