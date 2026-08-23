import apiClient from './api'

export const bookService = {
  async getBooks(params = {}) {
    const response = await apiClient.get('/books/', { params })
    return response.data
  },

  async getBook(id) {
    const response = await apiClient.get(`/books/${id}/`)
    return response.data
  },

  async createBook(bookData) {
    const response = await apiClient.post('/books/', bookData)
    return response.data
  },

  async updateBook(id, bookData) {
    const response = await apiClient.put(`/books/${id}/`, bookData)
    return response.data
  },

  async deleteBook(id) {
    const response = await apiClient.delete(`/books/${id}/`)
    return response.data
  }
}

export default bookService
