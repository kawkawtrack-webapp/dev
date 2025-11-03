// Google OAuth Service
const GOOGLE_CLIENT_ID = import.meta.env.VITE_GOOGLE_CLIENT_ID;

class GoogleAuthService {
  constructor() {
    this.isInitialized = false;
    this.initPromise = null;
  }

  async initialize() {
    if (this.isInitialized) {
      return Promise.resolve();
    }

    if (this.initPromise) {
      return this.initPromise;
    }

    this.initPromise = new Promise((resolve, reject) => {
      // Wait for Google Identity Services to load
      const checkGoogleLoaded = () => {
        if (window.google && window.google.accounts) {
          try {
            window.google.accounts.id.initialize({
              client_id: GOOGLE_CLIENT_ID,
              callback: this.handleCredentialResponse.bind(this),
              auto_select: false,
              cancel_on_tap_outside: true,
            });
            this.isInitialized = true;
            resolve();
          } catch (error) {
            reject(error);
          }
        } else {
          setTimeout(checkGoogleLoaded, 100);
        }
      };
      checkGoogleLoaded();
    });

    return this.initPromise;
  }

  handleCredentialResponse(response) {
    // This will be called when user completes Google sign-in
    // The response contains the JWT token
    if (this.onCredentialCallback) {
      this.onCredentialCallback(response);
    }
  }

  async signIn() {
    await this.initialize();
    
    return new Promise((resolve, reject) => {
      this.onCredentialCallback = (response) => {
        if (response.credential) {
          resolve(response.credential);
        } else {
          reject(new Error('No credential received'));
        }
      };

      // Show the One Tap prompt
      window.google.accounts.id.prompt((notification) => {
        if (notification.isNotDisplayed() || notification.isSkippedMoment()) {
          // Fallback to popup
          this.showPopup().then(resolve).catch(reject);
        }
      });
    });
  }

  async showPopup() {
    await this.initialize();
    
    return new Promise((resolve, reject) => {
      this.onCredentialCallback = (response) => {
        if (response.credential) {
          resolve(response.credential);
        } else {
          reject(new Error('No credential received'));
        }
      };

      // Create a temporary button for popup
      const tempDiv = document.createElement('div');
      tempDiv.style.display = 'none';
      document.body.appendChild(tempDiv);

      window.google.accounts.id.renderButton(tempDiv, {
        theme: 'outline',
        size: 'large',
        type: 'standard',
      });

      // Trigger the button click
      setTimeout(() => {
        const button = tempDiv.querySelector('div[role="button"]');
        if (button) {
          button.click();
        } else {
          reject(new Error('Could not create Google sign-in button'));
        }
        document.body.removeChild(tempDiv);
      }, 100);
    });
  }

  async authenticateWithBackend(googleToken) {
    try {
      const apiUrl = import.meta.env.VITE_API_URL || 'http://localhost:8000';
      const response = await fetch(`${apiUrl}/auth/google`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          token: googleToken
        }),
      });

      if (!response.ok) {
        const errorData = await response.json();
        throw new Error(errorData.detail || 'Google authentication failed');
      }

      const data = await response.json();
      return data;
    } catch (error) {
      console.error('Backend authentication error:', error);
      throw error;
    }
  }

  signOut() {
    if (window.google && window.google.accounts) {
      window.google.accounts.id.disableAutoSelect();
    }
  }
}

export default new GoogleAuthService();