import apiClient from './api'

export const checkoutService = {
  /**
   * Fetch all checkout records from Django REST API
   * @param {Object} [params] - Query params (e.g. search, ordering)
   */
  async getCheckouts(params = {}) {
    const response = await apiClient.get('/checkout-records/', { params })
    return response.data
  },

  /**
   * Fetch a single checkout record by ID
   * @param {number|string} id
   */
  async getCheckout(id) {
    const response = await apiClient.get(`/checkout-records/${id}/`)
    return response.data
  },

  /**
   * Create a new checkout record
   * @param {Object} checkoutData - { book: bookId, borrower: borrowerId, checkout_date, due_date }
   */
  async createCheckout(checkoutData) {
    const response = await apiClient.post('/checkout-records/', checkoutData)
    return response.data
  },

  /**
   * Mark a checkout record as returned and release the book
   * @param {number|string} id
   */
  async returnBook(id) {
    const response = await apiClient.post(`/checkout-records/${id}/return/`)
    return response.data
  },

  /**
   * Delete a checkout record by ID
   * @param {number|string} id
   */
  async deleteCheckout(id) {
    const response = await apiClient.delete(`/checkout-records/${id}/`)
    return response.data
  }
}

export default checkoutService
