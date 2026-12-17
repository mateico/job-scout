import { expect, test } from "@playwright/test";

// Runs against the real `docker compose` stack (frontend talking to the real
// backend), unlike e2e/home.spec.ts which mocks the API. See playwright.compose.config.ts.
test("searching for android returns jobs from the real backend", async ({ page }) => {
  await page.goto("/");
  await page.getByLabel(/search jobs/i).fill("android");
  await page.getByRole("button", { name: /search/i }).click();

  await expect(page.getByRole("link", { name: /android engineer/i }).first()).toBeVisible();
});
