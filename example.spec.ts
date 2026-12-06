import { test, expect } from '@playwright/test';

test('Login page has the PyTodo title and Register link', async ({ page }) => {
  await page.goto('/login');
  await expect(page).toHaveTitle(/PyTodo/);
  await expect(page.getByRole('link', { name: 'Register' })).toBeVisible();
});
