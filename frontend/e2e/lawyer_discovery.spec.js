import { test, expect } from "@playwright/test";

test("Lawyer Discovery loads application shell", async ({ page }) => {
  await page.goto("http://127.0.0.1:5173/lawyers");
  await expect(page).toHaveTitle(/LegalConnect/i);
});
