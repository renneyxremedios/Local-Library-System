<template>
  <div class="student-login-page d-flex align-items-center justify-content-center">
    <div class="student-login-box">
      <!-- Logo -->
      <div class="login-logo mb-3 text-center">
        <router-link to="/" class="font-weight-bold text-dark text-decoration-none">
          <i class="fas fa-graduation-cap text-success mr-2"></i>
          <b>Student</b>Portal
        </router-link>
      </div>

      <!-- Card Container -->
      <div class="card card-outline card-success shadow">
        <div class="card-header text-center py-3 bg-white border-bottom">
          <h5 class="mb-0 text-muted font-weight-bold">Student Portal Sign In</h5>
        </div>

        <div class="card-body p-4">
          <p class="login-box-msg text-secondary text-sm mb-3">
            Select your student account or sign in to access your loans
          </p>

          <!-- Error Alert -->
          <div
            v-if="errorMessage"
            class="alert alert-danger alert-dismissible fade show text-sm py-2 mb-3"
            role="alert"
          >
            <i class="fas fa-exclamation-circle mr-1"></i>
            {{ errorMessage }}
          </div>

          <form @submit.prevent="handleStudentLogin">
            <!-- Student Select -->
            <div class="form-group mb-3">
              <label class="text-sm font-weight-bold text-muted">Select Student Account</label>
              <div class="input-group">
                <div class="input-group-prepend">
                  <span class="input-group-text bg-white"><i class="fas fa-user-graduate text-muted"></i></span>
                </div>
                <select
                  v-model="selectedStudentId"
                  class="form-control"
                  required
                  :disabled="loading || loadingStudents"
                >
                  <option value="" disabled>-- Choose your student profile --</option>
                  <option v-for="student in students" :key="student.id" :value="student.id">
                    {{ student.name }} ({{ student.email }})
                  </option>
                </select>
              </div>
            </div>

            <!-- Submit Button -->
            <button
              type="submit"
              class="btn btn-success btn-block font-weight-bold mt-4 shadow-sm"
              :disabled="loading || !selectedStudentId"
            >
              <span v-if="loading" class="spinner-border spinner-border-sm mr-1"></span>
              <i v-else class="fas fa-sign-in-alt mr-1"></i>
              Enter Student Portal
            </button>
          </form>

          <!-- Helper Note -->
          <div class="callout callout-success py-2 px-3 mt-4 bg-light text-sm mb-0">
            <div class="font-weight-bold text-success text-xs mb-1">
              <i class="fas fa-info-circle mr-1"></i> Quick Access
            </div>
            <div class="text-xs text-muted">
              Select any registered student borrower to view their loans, alerts, and available catalog books.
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

const students = ref([])
const selectedStudentId = ref('')
const loading = ref(false)
const loadingStudents = ref(false)
const errorMessage = ref('')

const fetchStudents = async () => {
  loadingStudents.value = true
  try {
    const data = await borrowerService.getBorrowers()
    const list = Array.isArray(data) ? data : data.results || []
    students.value = list
    if (list.length > 0) {
      selectedStudentId.value = list[0].id
    }
  } catch (err) {
    console.error('Failed to load students in login:', err)
    errorMessage.value = 'Failed to connect to backend server.'
  } finally {
    loadingStudents.value = false
  }
}

const handleStudentLogin = () => {
  const chosenStudent = students.value.find((s) => s.id === selectedStudentId.value)
  if (!chosenStudent) {
    errorMessage.value = 'Please select a valid student account.'
    return
  }

  loading.value = true
  errorMessage.value = ''

  setTimeout(() => {
    // 1. Save authentication in localStorage
    localStorage.setItem('isAuthenticated', 'true')
    localStorage.setItem(
      'authUser',
      JSON.stringify({
        id: chosenStudent.id,
        name: chosenStudent.name,
        email: chosenStudent.email,
        role: 'Student'
      })
    )

    // 2. Navigate to /student-portal (or target path)
    const targetPath = route.query.redirect || '/student-portal'
    router.push(targetPath)
    loading.value = false
  }, 200)
}

onMounted(() => {
  fetchStudents()
})
</script>

<style scoped>
.student-login-page {
  min-height: 100vh;
  background-color: #e9ecef;
}
.student-login-box {
  width: 420px;
  max-width: 92%;
  margin: auto;
}
</style>
