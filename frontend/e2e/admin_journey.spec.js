import { test, expect } from "@playwright/test";

test("Admin Journey loads application shell", async ({ page }) => {
  await page.goto("http://127.0.0.1:5173/admin/verifications");
  await expect(page).toHaveTitle(/LegalConnect/i);
});
