
import { test, expect } from '@playwright/test';
import { LoginPage } from '../pages/LoginPage';
import { TasksPage } from '../pages/TasksPage';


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

    const login = new LoginPage(page);
    const tasks = new TasksPage(page);

    // Login
    await login.open();
    await login.login(username, PASSWORD);

    await expect(tasks.heading).toHaveText('My Tasks');

    // Create task
    await tasks.createTask('Write Lab 5 report');

    await expect(
        tasks.row('Write Lab 5 report')
    ).toBeVisible();

    // Mark completed
    await tasks.markDone('Write Lab 5 report');

    await expect(
        tasks.row('Write Lab 5 report')
    ).toHaveClass(/done/);

    // Logout
    await tasks.logout();

    await expect(page).toHaveURL(/\/login$/);
});

test('wrong password shows an error', async ({ page }) => {

    const login = new LoginPage(page);

    await login.open();
    await login.login(username, 'WrongPassword123');

    await expect(login.error).toContainText(
        'Invalid username or password'
    );
});
