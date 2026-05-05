import { test, expect } from '@playwright/test';

test.describe('Root Chrome Automation', () => {
  
  test.use({
    viewport: { width: 1920, height: 1080 },
    userAgent: 'TARS-Automation-Agent',
  });

  test('root navigation and interaction', async ({ page }) => {
    await page.goto('https://playwright.dev/');
    
    // Interaction
    await page.getByRole('link', { name: 'Get started' }).click();
    
    // Assertion
    await expect(page).toHaveURL(/.*intro/);
    await expect(page.getByRole('heading', { name: 'Installation' })).toBeVisible();
    
    console.log('Root automation check passed.');
  });
});
