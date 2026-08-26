<template>
  <div class="student-login-page d-flex align-items-center justify-content-center">
    <div class="student-login-box">
      <!-- Student Login Logo -->
      <div class="login-logo mb-3 text-center">
        <router-link to="/" class="font-weight-bold text-dark text-decoration-none">
          <i class="fas fa-graduation-cap text-success mr-2"></i>
          <b>Student</b>Portal
        </router-link>
      </div>

      <!-- Student Login Card -->
      <div class="card card-outline card-success shadow">
        <div class="card-header text-center py-3 bg-white border-bottom">
          <h5 class="mb-0 text-muted font-weight-bold">Student Portal Sign In</h5>
        </div>

        <div class="card-body login-card-body p-4">
          <p class="login-box-msg text-secondary text-sm mb-3">
            Enter your student credentials to access your library account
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

          <form @submit.prevent="handleStudentLogin">
            <!-- Username Input -->
            <div class="form-group mb-3">
              <label class="text-sm font-weight-bold text-muted">Student Username / Email</label>
              <div class="input-group">
                <input
                  v-model="username"
                  type="text"
                  class="form-control"
                  placeholder="Enter student username (e.g. alice)"
                  required
                  autocomplete="username"
                />
                <div class="input-group-append">
                  <div class="input-group-text bg-white">
                    <span class="fas fa-user-graduate text-muted"></span>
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
              class="btn btn-success btn-block font-weight-bold mt-4 shadow-sm"
              :disabled="loading"
            >
              <span v-if="loading" class="spinner-border spinner-border-sm mr-1"></span>
              <i v-else class="fas fa-sign-in-alt mr-1"></i>
              Sign In as Student
            </button>
          </form>

          <!-- Credential Helper Callout -->
          <div class="callout callout-success py-2 px-3 mt-4 bg-light text-sm mb-0">
            <div class="font-weight-bold text-success text-xs mb-1">
              <i class="fas fa-info-circle mr-1"></i> Demo Credentials
            </div>
            <div class="d-flex justify-content-between text-xs text-muted">
              <span>Username: <strong class="text-dark">alice</strong> (or <strong class="text-dark">bob</strong>, <strong class="text-dark">carol</strong>)</span>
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
import { ref, onMounted } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import borrowerService from '../services/borrowerService'

const router = useRouter()
const route = useRoute()

const username = ref('')
const password = ref('')
const errorMessage = ref('')
const loading = ref(false)
const registeredStudents = ref([])

const fetchRegisteredStudents = async () => {
  try {
    const data = await borrowerService.getBorrowers()
    registeredStudents.value = Array.isArray(data) ? data : data.results || []
  } catch (err) {
    console.error('Failed to pre-fetch students for login:', err)
  }
}

const handleStudentLogin = () => {
  errorMessage.value = ''
  loading.value = true

  setTimeout(() => {
    const enteredUser = username.value.trim().toLowerCase()

    if (password.value !== '123') {
      errorMessage.value = "Invalid password. Please enter password '123'."
      loading.value = false
      return
    }

    // Match student by name, first name, or email in registered borrowers list
    let matchedStudent = registeredStudents.value.find((s) => {
      const name = (s.name || '').toLowerCase()
      const email = (s.email || '').toLowerCase()
      const firstName = name.split(' ')[0]
      return (
        name === enteredUser ||
        firstName === enteredUser ||
        email === enteredUser ||
        email.startsWith(enteredUser)
      )
    })

    // If no exact match found, but user typed 'student' or list has students, fallback to first student
    if (!matchedStudent && (enteredUser === 'student' || registeredStudents.value.length > 0)) {
      if (enteredUser === 'student') {
        matchedStudent = registeredStudents.value[0]
      }
    }

    if (!matchedStudent && registeredStudents.value.length === 0) {
      // Offline fallback profile
      matchedStudent = {
        id: 1,
        name: username.value.trim(),
        email: `${enteredUser}@example.com`,
        membership_date: new Date().toISOString().split('T')[0]
      }
    }

    if (matchedStudent) {
      // 1. Save authentication flag and user metadata in localStorage
      localStorage.setItem('isAuthenticated', 'true')
      localStorage.setItem(
        'authUser',
        JSON.stringify({
          id: matchedStudent.id,
          name: matchedStudent.name,
          email: matchedStudent.email,
          membership_date: matchedStudent.membership_date,
          role: 'Student'
        })
      )

      // 2. Navigate to /student-portal (or previously requested path)
      const targetPath = route.query.redirect || '/student-portal'
      router.push(targetPath)
    } else {
      errorMessage.value = "Student user not found. Try 'alice', 'bob', 'carol', or 'student' with password '123'."
    }

    loading.value = false
  }, 250)
}

onMounted(() => {
  fetchRegisteredStudents()
})
</script>

<style scoped>
.student-login-page {
  min-height: 100vh;
  background-color: #e9ecef;
}
.student-login-box {
  width: 390px;
  max-width: 92%;
  margin: auto;
}
</style>
