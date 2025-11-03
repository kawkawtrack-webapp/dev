class HydrationService {
  constructor() {
    this.baseURL = 'http://localhost:8000/api/hydration';
  }

  // Get auth token from localStorage
  getAuthToken() {
    return localStorage.getItem('token');
  }

  // Get auth headers
  getAuthHeaders() {
    const token = this.getAuthToken();
    return {
      'Content-Type': 'application/json',
      ...(token && { 'Authorization': `Bearer ${token}` })
    };
  }

  // Save today's water intake
  async saveWaterIntake(amountMl) {
    try {
      const response = await fetch(`${this.baseURL}/save`, {
        method: 'POST',
        headers: this.getAuthHeaders(),
        body: JSON.stringify({
          amount_ml: amountMl
        })
      });

      if (!response.ok) {
        const errorData = await response.json();
        throw new Error(errorData.detail || 'Failed to save water intake');
      }

      return await response.json();
    } catch (error) {
      console.error('Error saving water intake:', error);
      throw error;
    }
  }

  // Get today's hydration summary
  async getTodaysSummary() {
    try {
      const response = await fetch(`${this.baseURL}/today`, {
        method: 'GET',
        headers: this.getAuthHeaders()
      });

      if (!response.ok) {
        const errorData = await response.json();
        throw new Error(errorData.detail || 'Failed to get hydration summary');
      }

      return await response.json();
    } catch (error) {
      console.error('Error getting hydration summary:', error);
      throw error;
    }
  }

  // Get hydration history
  async getHydrationHistory(days = 7) {
    try {
      const response = await fetch(`${this.baseURL}/history?days=${days}`, {
        method: 'GET',
        headers: this.getAuthHeaders()
      });

      if (!response.ok) {
        const errorData = await response.json();
        throw new Error(errorData.detail || 'Failed to get hydration history');
      }

      return await response.json();
    } catch (error) {
      console.error('Error getting hydration history:', error);
      throw error;
    }
  }

  // Reset today's hydration data
  async resetTodaysHydration() {
    try {
      const response = await fetch(`${this.baseURL}/today`, {
        method: 'DELETE',
        headers: this.getAuthHeaders()
      });

      if (!response.ok) {
        const errorData = await response.json();
        throw new Error(errorData.detail || 'Failed to reset hydration data');
      }

      return await response.json();
    } catch (error) {
      console.error('Error resetting hydration data:', error);
      throw error;
    }
  }
}

// Export singleton instance
export const hydrationService = new HydrationService();
export default hydrationService;