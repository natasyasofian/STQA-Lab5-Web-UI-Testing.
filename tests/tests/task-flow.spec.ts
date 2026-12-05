
import { test, expect } from '@playwright/test';

const PASSWORD = 'Passw0rd!99';

let username: string;

test.beforeEach(async ({ request }) => {
    username = 'user' + Date.now().toString(36);

    const response = await request.post('/api/register', {
        data: {
            username,
            password: PASSWORD
        }
    });

    expect(response.status()).toBe(201);
});

test('login, create task, mark completed, log out', async ({ page }) => {

    // Step 1: Login
    await page.goto('/login');

    await page.locator("input[name='username']").fill(username);
    await page.locator("input[name='password']").fill(PASSWORD);

    await page.getByRole('button', { name: 'Log in' }).click();

    await expect(page.locator('h2')).toHaveText('My Tasks');

    // Step 2: Create task
    await page.getByRole('link', { name: '+ New Task' }).click();

    await page.locator("input[name='title']").fill('Write Lab 5 report');

    await page.getByRole('button', { name: 'Create Task' }).click();

    await expect(
        page.locator('tr').filter({ hasText: 'Write Lab 5 report' })
    ).toBeVisible();

    // Step 3: Mark task completed
    const taskRow = page.locator('tr').filter({
        hasText: 'Write Lab 5 report'
    });

    await taskRow.locator('button.check-btn').click();

    await expect(taskRow).toHaveClass(/done/);

    // Step 4: Logout
    await page.getByRole('link', { name: 'Log out' }).click();

    await expect(page).toHaveURL(/\/login$/);
});

test('wrong password shows an error', async ({ page }) => {

    await page.goto('/login');

    await page.locator("input[name='username']").fill(username);

    await page.locator("input[name='password']").fill('WrongPassword123');

    await page.getByRole('button', { name: 'Log in' }).click();

    await expect(page.locator('p.error')).toContainText(
        'Invalid username or password'
    );
});
