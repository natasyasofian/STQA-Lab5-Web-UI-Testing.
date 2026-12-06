import { test, expect } from '@playwright/test';
import { LoginPage } from './pages/LoginPage';
import { TasksPage } from './pages/TasksPage';

const PASSWORD = 'Passw0rd!99';
let username: string;

test.beforeEach(async ({ request }) => {
  // The lab handout uses the registration API to create a fresh account.
  username = 'u' + Date.now().toString(36) + Math.random().toString(36).slice(2, 5);
  const response = await request.post('/api/register', {
    data: { username, password: PASSWORD }
  });
  expect(response.ok()).toBeTruthy();
});

test('login, create task, mark completed, and log out', async ({ page }) => {
  const login = new LoginPage(page);
  const tasks = new TasksPage(page);

  await login.open();
  await login.login(username, PASSWORD);
  await expect(tasks.heading).toHaveText('My Tasks');

  const taskTitle = 'Write Lab 5 report ' + Date.now();
  await tasks.createTask(taskTitle);
  await expect(tasks.row(taskTitle)).toBeVisible();

  await tasks.markDone(taskTitle);
  await expect(tasks.row(taskTitle)).toHaveClass(/done/);

  await tasks.logout();
  await expect(page).toHaveURL(/\/login$/);
});

test('wrong password displays a login error', async ({ page }) => {
  const login = new LoginPage(page);
  await login.open();
  await login.login(username, 'WrongPassword!99');
  await expect(login.error).toBeVisible();
});
