import apiClient from './api'

export const patronService = {
  /**
   * Fetch all patrons from Django REST API
   * @param {Object} [params]
   */
  async getPatrons(params = {}) {
    const response = await apiClient.get('/patrons/', { params })
    return response.data
  },

  /**
   * Fetch a single patron by ID
   * @param {number|string} id
   */
  async getPatron(id) {
    const response = await apiClient.get(`/patrons/${id}/`)
    return response.data
  },

  /**
   * Create a new patron
   * @param {Object} patronData - { name, email, membership_date }
   */
  async createPatron(patronData) {
    const response = await apiClient.post('/patrons/', patronData)
    return response.data
  },

  /**
   * Update an existing patron
   * @param {number|string} id
   * @param {Object} patronData
   */
  async updatePatron(id, patronData) {
    const response = await apiClient.put(`/patrons/${id}/`, patronData)
    return response.data
  },

  /**
   * Delete a patron by ID
   * @param {number|string} id
   */
  async deletePatron(id) {
    const response = await apiClient.delete(`/patrons/${id}/`)
    return response.data
  }
}

export default patronService
