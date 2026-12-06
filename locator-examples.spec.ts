import { test, expect } from '@playwright/test';

test('PyTodo login form exposes the expected controls', async ({ page }) => {
  await page.goto('/login');
  await expect(page.locator("input[name='username']")).toBeVisible();
  await expect(page.locator("input[name='password']")).toBeVisible();
  await expect(page.locator("button[type='submit']")).toBeVisible();
});
