// Maple & Thread - product page wishlist button
//
// Expected markup on the product page:
//
//   <button type="button"
//           class="wishlist-button"
//           data-product-id="mt-1042"
//           data-product-name="Linen Camp Shirt">
//     Add to wishlist
//   </button>
//
// Clicking the button saves the product to the wishlist (kept in the browser's
// localStorage) and changes the button so the customer can see it was saved.
// Clicking a saved button removes the product again.

(function () {
  'use strict';

  var STORAGE_KEY = 'mapleAndThread.wishlist';
  var BUTTON_SELECTOR = '.wishlist-button';
  var SAVED_CLASS = 'is-saved';
  var LABEL_ADD = 'Add to wishlist';
  var LABEL_SAVED = 'Saved to wishlist';

  // Used when localStorage is unavailable (private mode, blocked storage).
  var memoryWishlist = [];

  function readWishlist() {
    try {
      var raw = window.localStorage.getItem(STORAGE_KEY);
      if (!raw) {
        return memoryWishlist.slice();
      }
      var parsed = JSON.parse(raw);
      if (!Array.isArray(parsed)) {
        return [];
      }
      return parsed.filter(function (item) {
        return item && typeof item.id === 'string' && item.id !== '';
      });
    } catch (err) {
      return memoryWishlist.slice();
    }
  }

  function writeWishlist(items) {
    memoryWishlist = items.slice();
    try {
      window.localStorage.setItem(STORAGE_KEY, JSON.stringify(items));
    } catch (err) {
      // Storage is full or blocked. The wishlist still works for this page view.
    }
  }

  function isInWishlist(productId) {
    return readWishlist().some(function (item) {
      return item.id === productId;
    });
  }

  function addToWishlist(product) {
    var items = readWishlist();
    var alreadySaved = items.some(function (item) {
      return item.id === product.id;
    });
    if (!alreadySaved) {
      items.push({
        id: product.id,
        name: product.name,
        addedAt: new Date().toISOString()
      });
      writeWishlist(items);
    }
  }

  function removeFromWishlist(productId) {
    var items = readWishlist().filter(function (item) {
      return item.id !== productId;
    });
    writeWishlist(items);
  }

  function getProduct(button) {
    var id = (button.getAttribute('data-product-id') || '').trim();
    var name = (button.getAttribute('data-product-name') || '').trim();
    if (!id) {
      return null;
    }
    return { id: id, name: name };
  }

  function renderButton(button, saved) {
    button.classList.toggle(SAVED_CLASS, saved);
    button.setAttribute('aria-pressed', saved ? 'true' : 'false');
    // textContent, not innerHTML: the label is plain text.
    button.textContent = saved ? LABEL_SAVED : LABEL_ADD;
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

    var product = getProduct(button);
    if (!product) {
      return;
    }

    event.preventDefault();

    var saved = isInWishlist(product.id);
    if (saved) {
      removeFromWishlist(product.id);
    } else {
      addToWishlist(product);
    }
    syncButtons();
  }

  // Bring every wishlist button on the page in line with the stored wishlist.
  function syncButtons() {
    var buttons = document.querySelectorAll(BUTTON_SELECTOR);
    Array.prototype.forEach.call(buttons, function (button) {
      var product = getProduct(button);
      if (!product) {
        return;
      }
      renderButton(button, isInWishlist(product.id));
    });
  }

  function init() {
    syncButtons();
    document.addEventListener('click', handleClick);

    // Keep the button in step if the wishlist changes in another tab.
    window.addEventListener('storage', function (event) {
      if (event.key === STORAGE_KEY || event.key === null) {
        syncButtons();
      }
    });
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }

  window.MapleAndThreadWishlist = {
    getItems: readWishlist,
    has: isInWishlist,
    add: addToWishlist,
    remove: removeFromWishlist,
    refresh: syncButtons
  };
})();
