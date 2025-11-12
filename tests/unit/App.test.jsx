import React from 'react';
import { render, screen, act } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { MemoryRouter } from 'react-router-dom';
import { vi } from 'vitest';
import App from '../../src/App';
import { AuthProvider } from '../../src/contexts/AuthContext';
import { ThemeProvider } from '../../src/contexts/ThemeContext';
import { UserProvider } from '../../src/contexts/UserContext';

const TestWrapper = ({ children }) => (
  <MemoryRouter>
    <ThemeProvider>
      <AuthProvider>
        <UserProvider>
          {children}
        </UserProvider>
      </AuthProvider>
    </ThemeProvider>
  </MemoryRouter>
);

describe('App Component', () => {
  beforeEach(() => {
    vi.clearAllMocks();
  });

  test('renders LandingPage by default for unauthenticated users', async () => {
    render(
      <TestWrapper>
        <App />
      </TestWrapper>
    );

    // Should show landing page content
    expect(await screen.findByRole('heading', { level: 1 })).toHaveTextContent(/welcome to kawkawtrack/i);
  });

  test('redirects to dashboard for authenticated users', async () => {
    const mockAuthContext = {
      isAuthenticated: true,
      isLoading: false,
      user: { id: 1, name: 'Test User' }
    };

    vi.mock('../../src/contexts/AuthContext', () => ({
      useAuth: () => mockAuthContext,
      AuthProvider: ({ children }) => <>{children}</>
    }));

    render(
      <TestWrapper>
        <App />
      </TestWrapper>
    );

    // Should redirect to dashboard
    expect(await screen.findByRole('heading', { level: 1 })).toHaveTextContent(/dashboard/i);
  });

  test('shows login page when clicking login button', async () => {
    const user = userEvent.setup();

    render(
      <TestWrapper>
        <App />
      </TestWrapper>
    );

    // Find and click login button
    const loginButton = await screen.findByRole('button', { name: /login/i });
    await user.click(loginButton);

    // Should show login form
    expect(await screen.findByRole('heading')).toHaveTextContent(/log in/i);
  });

  test('shows signup page when clicking signup button', async () => {
    const user = userEvent.setup();

    render(
      <TestWrapper>
        <App />
      </TestWrapper>
    );

    // Find and click signup button
    const signupButton = await screen.findByRole('button', { name: /sign up/i });
    await user.click(signupButton);

    // Should show signup form
    expect(await screen.findByRole('heading')).toHaveTextContent(/sign up/i);
  });

  test('loads page content without errors', async () => {
    const mockConsoleError = vi.spyOn(console, 'error');
    
    render(
      <TestWrapper>
        <App />
      </TestWrapper>
    );

    // Check that no console errors were logged during render
    expect(mockConsoleError).not.toHaveBeenCalled();
  });

  test('shows loader while checking authentication', async () => {
    const mockAuthContext = {
      isAuthenticated: false,
      isLoading: true
    };

    vi.mock('../../src/contexts/AuthContext', () => ({
      useAuth: () => mockAuthContext,
      AuthProvider: ({ children }) => <>{children}</>
    }));

    render(
      <TestWrapper>
        <App />
      </TestWrapper>
    );

    // Should show loading indicator
    expect(screen.getByText(/loading/i)).toBeInTheDocument();
  });

  test('protects routes when not authenticated', async () => {
    render(
      <TestWrapper>
        <MemoryRouter initialEntries={['/dashboard']}>
          <App />
        </MemoryRouter>
      </TestWrapper>
    );

    // Should redirect to login
    expect(await screen.findByRole('heading')).not.toHaveTextContent(/dashboard/i);
    expect(await screen.findByRole('heading')).toHaveTextContent(/log in/i);
  });
});