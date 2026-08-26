<template>
  <div class="login-page d-flex align-items-center justify-content-center">
    <div class="login-box">
      <!-- Login Logo -->
      <div class="login-logo mb-3 text-center">
        <router-link to="/" class="font-weight-bold text-dark text-decoration-none">
          <i class="fas fa-book-reader text-primary mr-2"></i>
          <b>Librarian</b>Portal
        </router-link>
      </div>

      <!-- Login Card -->
      <div class="card card-outline card-primary shadow">
        <div class="card-header text-center py-3 bg-white border-bottom">
          <h5 class="mb-0 text-muted font-weight-bold">Librarian Portal Sign In</h5>
        </div>

        <div class="card-body login-card-body p-4">
          <p class="login-box-msg text-secondary text-sm mb-3">
            Enter your librarian credentials to access the system
          </p>

          <!-- Error Alert Banner -->
          <div
            v-if="errorMessage"
            class="alert alert-danger alert-dismissible fade show text-sm py-2 mb-3"
            role="alert"
          >
            <i class="fas fa-exclamation-circle mr-1"></i>
            {{ errorMessage }}
          </div>

          <form @submit.prevent="handleLogin">
            <!-- Username Input -->
            <div class="form-group mb-3">
              <label class="text-sm font-weight-bold text-muted">Username</label>
              <div class="input-group">
                <input
                  v-model="username"
                  type="text"
                  class="form-control"
                  placeholder="Enter username (admin)"
                  required
                  autocomplete="username"
                />
                <div class="input-group-append">
                  <div class="input-group-text bg-white">
                    <span class="fas fa-user text-muted"></span>
                  </div>
                </div>
              </div>
            </div>

            <!-- Password Input -->
            <div class="form-group mb-3">
              <label class="text-sm font-weight-bold text-muted">Password</label>
              <div class="input-group">
                <input
                  v-model="password"
                  type="password"
                  class="form-control"
                  placeholder="Enter password (123)"
                  required
                  autocomplete="current-password"
                />
                <div class="input-group-append">
                  <div class="input-group-text bg-white">
                    <span class="fas fa-lock text-muted"></span>
                  </div>
                </div>
              </div>
            </div>

            <!-- Submit Button -->
            <button
              type="submit"
              class="btn btn-primary btn-block font-weight-bold mt-4 shadow-sm"
              :disabled="loading"
            >
              <span v-if="loading" class="spinner-border spinner-border-sm mr-1"></span>
              <i v-else class="fas fa-sign-in-alt mr-1"></i>
              Sign In as Librarian
            </button>
          </form>

          <!-- Credential Helper Callout -->
          <div class="callout callout-info py-2 px-3 mt-4 bg-light text-sm mb-0">
            <div class="font-weight-bold text-info text-xs mb-1">
              <i class="fas fa-info-circle mr-1"></i> Demo Credentials
            </div>
            <div class="d-flex justify-content-between text-xs text-muted">
              <span>Username: <strong class="text-dark">admin</strong></span>
              <span>Password: <strong class="text-dark">123</strong></span>
            </div>
          </div>
        </div>

        <div class="card-footer bg-white text-center py-2 border-top">
          <router-link to="/" class="text-secondary text-sm font-weight-bold">
            <i class="fas fa-arrow-left mr-1"></i> Back to Portal Selection
          </router-link>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter, useRoute } from 'vue-router'

const router = useRouter()
const route = useRoute()

const username = ref('')
const password = ref('')
const errorMessage = ref('')
const loading = ref(false)

const handleLogin = () => {
  errorMessage.value = ''
  loading.value = true

  setTimeout(() => {
    if (username.value.trim() === 'admin' && password.value === '123') {
      // 1. Save authentication flag and user metadata in localStorage
      localStorage.setItem('isAuthenticated', 'true')
      localStorage.setItem(
        'authUser',
        JSON.stringify({
          name: 'Admin Librarian',
          username: 'admin',
          role: 'Library Administrator'
        })
      )

      // 2. Navigate to /dashboard (or previously requested path)
      const targetPath = route.query.redirect || '/dashboard'
      router.push(targetPath)
    } else {
      // Display clear error message on the card
      errorMessage.value = "Invalid credentials. Please enter username 'admin' and password '123'."
    }
    loading.value = false
  }, 250)
}
</script>

<style scoped>
.login-page {
  min-height: 100vh;
  background-color: #e9ecef;
}
.login-box {
  width: 390px;
  max-width: 92%;
  margin: auto;
}
</style>
