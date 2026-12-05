
import { test, expect } from '@playwright/test';

test('Login page should have correct title', async ({ page }) => {

    await page.goto('/login');

    // Check page title
    await expect(page).toHaveTitle(/PyTodo/);

    // Check Register link
    await expect(
        page.getByRole('link', { name: 'Register' })
    ).toBeVisible();

});
