import { defineConfig } from '@playwright/test';

export default defineConfig({
  testDir: './tests',
  fullyParallel: false,
  reporter: [['list'], ['html', { open: 'never' }]],
  use: {
    baseURL: 'http://127.0.0.1:5000',
    screenshot: 'on',
    trace: 'on',
    actionTimeout: 5000,
    navigationTimeout: 10000
  }
});
