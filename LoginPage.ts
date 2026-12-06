import { Page, Locator } from '@playwright/test';

export class LoginPage {
  readonly username: Locator;
  readonly password: Locator;
  readonly submit: Locator;
  readonly error: Locator;
  readonly registerLink: Locator;

  constructor(private page: Page) {
    this.username = page.locator("input[name='username']");
    this.password = page.locator("input[name='password']");
    this.submit = page.locator("button[type='submit']");
    this.error = page.locator('p.error');
    this.registerLink = page.getByRole('link', { name: 'Register' });
  }

  async open() {
    await this.page.goto('/login');
  }

  async login(username: string, password: string) {
    await this.username.fill(username);
    await this.password.fill(password);
    await this.submit.click();
  }
}
