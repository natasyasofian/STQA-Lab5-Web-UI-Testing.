
import { Page, Locator } from '@playwright/test';

export class TasksPage {
    readonly heading: Locator;
    readonly newTaskLink: Locator;
    readonly logoutLink: Locator;

    constructor(private page: Page) {
        this.heading = page.locator('h2').filter({
            hasText: 'My Tasks'
        });

        this.newTaskLink = page.getByRole('link', {
            name: '+ New Task'
        });

        this.logoutLink = page.getByRole('link', {
            name: 'Log out'
        });
    }

    row(title: string): Locator {
        return this.page.locator(
            `//tr[td[contains(@class, 'title-cell') and normalize-space()='${title}']]`
        );
    }

    async createTask(title: string) {
        await this.newTaskLink.click();

        await this.page.locator("input[name='title']").fill(title);

        await this.page.getByRole('button', {
            name: 'Create Task'
        }).click();
    }

    async markDone(title: string) {
        await this.row(title).locator('button.check-btn').click();
    }

    async logout() {
        await this.logoutLink.click();
    }
}
