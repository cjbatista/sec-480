// Maple & Thread - wishlist button for product pages.
// Clicking the button adds the product to the wishlist and shows it as saved.

const STORAGE_KEY = "maple-thread-wishlist";

function loadWishlist() {
  try {
    const raw = localStorage.getItem(STORAGE_KEY);
    return raw ? JSON.parse(raw) : [];
  } catch (err) {
    return [];
  }
}

function saveWishlist(list) {
  localStorage.setItem(STORAGE_KEY, JSON.stringify(list));
}

function isSaved(productId) {
  return loadWishlist().includes(productId);
}

function addToWishlist(productId) {
  const list = loadWishlist();
  if (!list.includes(productId)) {
    list.push(productId);
    saveWishlist(list);
  }
}

function showSaved(button) {
  button.textContent = "♥ Saved";
  button.classList.add("saved");
  button.setAttribute("aria-pressed", "true");
  button.disabled = true;
}

function initWishlistButtons() {
  const buttons = document.querySelectorAll(".wishlist-button");
  buttons.forEach((button) => {
    const productId = button.dataset.productId;
    if (!productId) return;

    if (isSaved(productId)) {
      showSaved(button);
      return;
    }

    button.addEventListener("click", () => {
      addToWishlist(productId);
      showSaved(button);
    });
  });
}

document.addEventListener("DOMContentLoaded", initWishlistButtons);
