import { expect, test } from "@playwright/test";

test("searching shows the jobs returned by the API", async ({ page }) => {
  await page.route("**/search?q=android", async (route) => {
    await route.fulfill({
      json: {
        query: "android",
        count: 1,
        jobs: [
          {
            id: "fake-1",
            title: "Android Engineer 1",
            company: "Fake Co 1",
            location: "Remote",
            url: "https://example.com/jobs/fake-1",
            description: "A fake job.",
            source: "fake",
          },
        ],
      },
    });
  });

  await page.goto("/");
  await page.getByLabel(/search jobs/i).fill("android");
  await page.getByRole("button", { name: /search/i }).click();

  await expect(page.getByRole("link", { name: "Android Engineer 1" })).toBeVisible();
  await expect(page.getByText(/fake co 1/i)).toBeVisible();
});

test("shows an empty state when the API returns no jobs", async ({ page }) => {
  await page.route("**/search?q=*", async (route) => {
    await route.fulfill({ json: { query: "nope", count: 0, jobs: [] } });
  });

  await page.goto("/");
  await page.getByLabel(/search jobs/i).fill("nope");
  await page.getByRole("button", { name: /search/i }).click();

  await expect(page.getByText(/no jobs found/i)).toBeVisible();
});
