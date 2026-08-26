import apiClient from './api'

export const borrowerService = {
  /**
   * Fetch all borrowers from Django REST API
   * @param {Object} [params]
   */
  async getBorrowers(params = {}) {
    const response = await apiClient.get('/borrowers/', { params })
    return response.data
  },

  /**
   * Fetch a single borrower by ID
   * @param {number|string} id
   */
  async getBorrower(id) {
    const response = await apiClient.get(`/borrowers/${id}/`)
    return response.data
  },

  /**
   * Create a new borrower
   * @param {Object} borrowerData - { name, email, membership_date }
   */
  async createBorrower(borrowerData) {
    const response = await apiClient.post('/borrowers/', borrowerData)
    return response.data
  },

  /**
   * Update an existing borrower
   * @param {number|string} id
   * @param {Object} borrowerData
   */
  async updateBorrower(id, borrowerData) {
    const response = await apiClient.put(`/borrowers/${id}/`, borrowerData)
    return response.data
  },

  /**
   * Delete a borrower by ID
   * @param {number|string} id
   */
  async deleteBorrower(id) {
    const response = await apiClient.delete(`/borrowers/${id}/`)
    return response.data
  }
}

export default borrowerService
