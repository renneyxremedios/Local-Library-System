<template>
  <div class="student-layout">
    <!-- Clean Student Top Header (No Sidebar Navigation) -->
    <header class="navbar navbar-expand navbar-light bg-white border-bottom shadow-sm px-4 py-2 sticky-top">
      <div class="container-fluid px-0 d-flex justify-content-between align-items-center">
        <!-- Student Brand Logo -->
        <div class="d-flex align-items-center">
          <div class="bg-success text-white rounded-circle p-2 mr-2 shadow-sm d-flex align-items-center justify-content-center" style="width: 38px; height: 38px;">
            <i class="fas fa-graduation-cap fa-lg"></i>
          </div>
          <div>
            <h5 class="font-weight-bold mb-0 text-dark">Library Student Portal</h5>
            <small class="text-muted d-none d-sm-inline">Borrowing, Loans & Penalty Tracking</small>
          </div>
        </div>

        <!-- Right Side: Student Profile & Logout Button -->
        <div class="d-flex align-items-center">
          <!-- Student Name Badge -->
          <div class="d-flex align-items-center bg-light px-3 py-1 rounded border mr-3">
            <i class="fas fa-user-graduate text-success mr-2"></i>
            <div>
              <span class="font-weight-bold text-dark text-sm">{{ currentStudent.name }}</span>
              <span v-if="currentStudent.email" class="text-muted text-xs d-none d-md-inline ml-1">({{ currentStudent.email }})</span>
            </div>
          </div>

          <!-- Functional Logout Button -->
          <button
            type="button"
            class="btn btn-outline-danger btn-sm font-weight-bold shadow-sm"
            title="Sign out of student portal"
            @click="handleLogout"
          >
            <i class="fas fa-sign-out-alt mr-1"></i> Logout
          </button>
        </div>
      </div>
    </header>

    <!-- Main Content Area -->
    <main class="student-main-content py-4">
      <div class="container-fluid px-4">
        <slot>
          <router-view />
        </slot>
      </div>
    </main>

    <!-- Clean Footer -->
    <footer class="bg-white border-top py-3 text-center text-muted text-xs">
      <div class="container-fluid">
        <strong>&copy; 2026 Local Library System</strong> &bull; Student Borrowing Portal
      </div>
    </footer>
  </div>
</template>

<script setup>
import { computed } from 'vue'
import { useRouter } from 'vue-router'

const router = useRouter()

const currentStudent = computed(() => {
  try {
    const auth = JSON.parse(localStorage.getItem('authUser') || '{}')
    return {
      name: auth.name || 'Student Borrower',
      email: auth.email || '',
      role: auth.role || 'Student'
    }
  } catch {
    return {
      name: 'Student Borrower',
      email: '',
      role: 'Student'
    }
  }
})

const handleLogout = () => {
  localStorage.removeItem('isAuthenticated')
  localStorage.removeItem('authUser')
  router.push('/')
}
</script>

<style scoped>
.student-layout {
  min-height: 100vh;
  display: flex;
  flex-direction: column;
  background-color: #f4f6f9;
}
.student-main-content {
  flex: 1;
}
</style>
