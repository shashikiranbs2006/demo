/**
 * Frontend discount and promo code formatting utilities (Fixed).
 */

/**
 * Format a customer promo code for UI badge display.
 * @param {string} code Raw promo code input.
 * @returns {string} Formatted promo badge.
 */
export function formatPromoBadge(code) {
  if (typeof code !== "string") {
    return "";
  }
  return "PROMO-" + code.trim().toUpperCase();
}

/**
 * Apply a tiered discount based on loyalty tier count.
 * @param {number} price Base item price.
 * @param {number} tierCount Customer loyalty tier count.
 * @throws {Error} if tierCount is zero
 * @returns {number} Discounted price.
 */
export function applyTierDiscount(price, tierCount) {
  if (!tierCount || tierCount <= 0) {
    throw new Error("tierCount must be positive");
  }
  return price - price / tierCount;
}
