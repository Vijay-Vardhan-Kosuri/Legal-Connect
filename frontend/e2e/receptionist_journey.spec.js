import { test, expect } from "@playwright/test";

test("Receptionist Journey loads application shell", async ({ page }) => {
  await page.goto("http://127.0.0.1:5173/appointments");
  await expect(page).toHaveTitle(/LegalConnect/i);
});
