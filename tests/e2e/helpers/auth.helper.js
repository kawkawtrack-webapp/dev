import { expect } from '@playwright/test';
import { AUTH_CONFIG } from '../config/auth.config';

export class AuthHelper {
  constructor(page) {
    this.page = page;
  }

  // Navigation helpers
  async goToLogin() {
    await this.page.goto('/login');
    await expect(this.page).toHaveURL('/login');
  }

  async goToRegister() {
    await this.page.goto('/register');
    await expect(this.page).toHaveURL('/register');
  }

  // Form interaction helpers
  async fillLoginForm(email, password) {
    await this.page.fill('[data-testid="email"]', email);
    await this.page.fill('[data-testid="password"]', password);
  }

  async fillRegistrationForm(name, email, password, confirmPassword) {
    await this.page.fill('[data-testid="name"]', name);
    await this.page.fill('[data-testid="email"]', email);
    await this.page.fill('[data-testid="password"]', password);
    await this.page.fill('[data-testid="confirm-password"]', confirmPassword);
  }

  // Action helpers
  async clickLoginButton() {
    await this.page.click('[data-testid="login-button"]');
  }

  async clickRegisterButton() {
    await this.page.click('[data-testid="register-button"]');
  }

  async clickGoogleLoginButton() {
    await this.page.click('[data-testid="google-login-button"]');
  }

  async logout() {
    await this.page.goto('/logout');
    await this.page.waitForURL('/login');
  }

  // Verification helpers
  async expectLoggedIn() {
    await expect(this.page).toHaveURL('/dashboard');
    await expect(this.page.locator('[data-testid="user-menu"]')).toBeVisible();
  }

  async expectLoggedOut() {
    await expect(this.page).toHaveURL('/login');
    await expect(this.page.locator('[data-testid="login-form"]')).toBeVisible();
  }

  async expectErrorMessage(message) {
    const errorMessage = this.page.locator('[data-testid="error-message"]');
    await expect(errorMessage).toBeVisible();
    await expect(errorMessage).toHaveText(message);
  }

  // Complete flows
  async loginWithCredentials(email = AUTH_CONFIG.users.standard.email, password = AUTH_CONFIG.users.standard.password) {
    await this.goToLogin();
    await this.fillLoginForm(email, password);
    await this.clickLoginButton();
    await this.expectLoggedIn();
  }

  async registerNewUser(name, email, password) {
    await this.goToRegister();
    await this.fillRegistrationForm(name, email, password, password);
    await this.clickRegisterButton();
    await this.expectLoggedIn();
  }

  async loginWithGoogle() {
    await this.goToLogin();
    await this.clickGoogleLoginButton();
    // Wait for Google OAuth flow
    await this.page.waitForURL('/dashboard', { timeout: AUTH_CONFIG.timeouts.oauth });
    await this.expectLoggedIn();
  }
}