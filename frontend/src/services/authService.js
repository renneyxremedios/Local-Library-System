export const authService = {
  /**
   * Simple mock authentication
   * @param {string} username
   * @param {string} password
   * @returns {boolean}
   */
  login(username, password) {
    if (username.trim() === 'admin' && password === '123') {
      localStorage.setItem('isAuthenticated', 'true')
      localStorage.setItem(
        'authUser',
        JSON.stringify({
          username: 'admin',
          name: 'Admin Librarian',
          role: 'Library Administrator'
        })
      )
      return true
    }
    return false
  },

  /**
   * Log the user out and clear storage
   */
  logout() {
    localStorage.removeItem('isAuthenticated')
    localStorage.removeItem('authUser')
  },

  /**
   * Check if user is currently authenticated
   * @returns {boolean}
   */
  isAuthenticated() {
    return localStorage.getItem('isAuthenticated') === 'true'
  },

  /**
   * Get current authenticated user details
   */
  getUser() {
    try {
      return JSON.parse(localStorage.getItem('authUser')) || null
    } catch {
      return null
    }
  }
}

export default authService
