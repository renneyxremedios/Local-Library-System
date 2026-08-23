<template>
  <div class="login-page d-flex align-items-center justify-content-center">
    <div class="login-box">
      <!-- Login Logo -->
      <div class="login-logo mb-3">
        <a href="#" class="font-weight-bold text-dark text-decoration-none">
          <i class="fas fa-book-reader text-primary mr-2"></i>
          <b>Library</b>System
        </a>
      </div>

      <!-- Login Card -->
      <div class="card card-outline card-primary shadow">
        <div class="card-header text-center py-3 bg-white">
          <h5 class="mb-0 text-muted font-weight-bold">Staff Portal Sign In</h5>
        </div>

        <div class="card-body login-card-body">
          <p class="login-box-msg text-secondary text-sm">
            Sign in to start your librarian session
          </p>

          <!-- Error Alert Banner -->
          <div
            v-if="errorMessage"
            class="alert alert-danger alert-dismissible fade show text-sm py-2"
            role="alert"
          >
            <i class="fas fa-exclamation-circle mr-1"></i>
            {{ errorMessage }}
          </div>

          <form @submit.prevent="handleLogin">
            <!-- Username Input -->
            <div class="input-group mb-3">
              <input
                v-model="username"
                type="text"
                class="form-control"
                placeholder="Username (e.g. admin)"
                required
                autocomplete="username"
              />
              <div class="input-group-append">
                <div class="input-group-text bg-white">
                  <span class="fas fa-user text-muted"></span>
                </div>
              </div>
            </div>

            <!-- Password Input -->
            <div class="input-group mb-3">
              <input
                v-model="password"
                type="password"
                class="form-control"
                placeholder="Password (e.g. 123)"
                required
                autocomplete="current-password"
              />
              <div class="input-group-append">
                <div class="input-group-text bg-white">
                  <span class="fas fa-lock text-muted"></span>
                </div>
              </div>
            </div>

            <div class="row align-items-center mb-3">
              <div class="col-8">
                <div class="icheck-primary text-sm">
                  <input id="remember" v-model="rememberMe" type="checkbox" />
                  <label for="remember" class="ml-1 text-muted">Remember Me</label>
                </div>
              </div>
              <div class="col-4">
                <button
                  type="submit"
                  class="btn btn-primary btn-block font-weight-bold"
                  :disabled="loading"
                >
                  <span v-if="loading" class="spinner-border spinner-border-sm mr-1"></span>
                  Sign In
                </button>
              </div>
            </div>
          </form>

          <!-- Credential Helper Callout -->
          <div class="callout callout-info py-2 px-3 mt-3 bg-light text-sm mb-0">
            <h6 class="font-weight-bold mb-1 text-info text-xs">
              <i class="fas fa-info-circle mr-1"></i> Demo Credentials
            </h6>
            <div class="d-flex justify-content-between text-xs">
              <span>Username: <code>admin</code></span>
              <span>Password: <code>123</code></span>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import authService from '../services/authService'

const router = useRouter()
const route = useRoute()

const username = ref('')
const password = ref('')
const rememberMe = ref(false)
const errorMessage = ref('')
const loading = ref(false)

const handleLogin = () => {
  errorMessage.value = ''
  loading.value = true

  setTimeout(() => {
    const success = authService.login(username.value, password.value)

    if (success) {
      const redirectPath = route.query.redirect || '/'
      router.push(redirectPath)
    } else {
      errorMessage.value = "Invalid username or password. Use 'admin' and '123'."
    }
    loading.value = false
  }, 300)
}
</script>

<style scoped>
.login-page {
  min-height: 100vh;
  background-color: #e9ecef;
}
.login-box {
  width: 380px;
  max-width: 90%;
  margin: auto;
}
</style>
