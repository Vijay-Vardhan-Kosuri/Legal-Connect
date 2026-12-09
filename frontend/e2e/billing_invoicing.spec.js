import { test, expect } from "@playwright/test";

test("Billing and Invoicing loads application shell", async ({ page }) => {
  await page.goto("http://127.0.0.1:5173/billing");
  await expect(page).toHaveTitle(/LegalConnect/i);
});
