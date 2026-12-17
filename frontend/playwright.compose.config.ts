import { defineConfig, devices } from "@playwright/test";

// Points at an already-running `docker compose` stack; unlike playwright.config.ts
// this does not start its own web server or mock the backend.
export default defineConfig({
  testDir: "./e2e-compose",
  fullyParallel: true,
  reporter: "line",
  use: {
    baseURL: process.env.E2E_BASE_URL ?? "http://localhost:3000",
  },
  projects: [{ name: "chromium", use: { ...devices["Desktop Chrome"] } }],
});
