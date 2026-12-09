import { test, expect } from "@playwright/test";

test("Authentication Flow loads application shell", async ({ page }) => {
  await page.goto("http://127.0.0.1:5173/login");
  await expect(page).toHaveTitle(/LegalConnect/i);
});
