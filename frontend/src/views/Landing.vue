<template>
  <div class="landing-page d-flex align-items-center justify-content-center">
    <div class="landing-container py-5">
      <!-- Top Brand Logo -->
      <div class="text-center mb-4">
        <div class="d-inline-flex align-items-center justify-content-center bg-white rounded-circle shadow-sm p-3 mb-2" style="width: 70px; height: 70px;">
          <i class="fas fa-book-open text-primary fa-2x"></i>
        </div>
        <h2 class="font-weight-bold text-dark mb-1">Local Library Management System</h2>
        <p class="text-muted">Welcome! Please select your portal to continue:</p>
      </div>

      <!-- Main Portal Selection Card -->
      <div class="card card-outline card-primary shadow-lg border-0">
        <div class="card-header bg-white text-center py-3 border-bottom">
          <h5 class="font-weight-bold text-secondary mb-0">Select Your Access Portal</h5>
        </div>

        <div class="card-body p-4">
          <div class="row">
            <!-- Librarian Portal Option -->
            <div class="col-md-6 mb-3 mb-md-0">
              <div class="portal-card text-center p-4 rounded bg-light border h-100 d-flex flex-column justify-content-between">
                <div>
                  <div class="icon-circle bg-primary text-white mx-auto mb-3">
                    <i class="fas fa-user-shield fa-2x"></i>
                  </div>
                  <h4 class="font-weight-bold text-dark mb-2">Librarian Staff</h4>
                  <p class="text-muted text-sm mb-4">
                    Manage catalog books, borrower accounts, loan checkouts, return tracking, and library system settings.
                  </p>
                </div>
                <router-link
                  to="/admin/login"
                  class="btn btn-primary btn-lg btn-block font-weight-bold shadow-sm"
                >
                  <i class="fas fa-sign-in-alt mr-2"></i> I am a Librarian
                </router-link>
              </div>
            </div>

            <!-- Student Portal Option -->
            <div class="col-md-6">
              <div class="portal-card text-center p-4 rounded bg-light border h-100 d-flex flex-column justify-content-between">
                <div>
                  <div class="icon-circle bg-success text-white mx-auto mb-3">
                    <i class="fas fa-user-graduate fa-2x"></i>
                  </div>
                  <h4 class="font-weight-bold text-dark mb-2">Student Borrower</h4>
                  <p class="text-muted text-sm mb-4">
                    Browse available books, borrow catalog items, review active loans, track due dates, and monitor penalty fees.
                  </p>
                </div>
                <router-link
                  to="/student/login"
                  class="btn btn-success btn-lg btn-block font-weight-bold shadow-sm"
                >
                  <i class="fas fa-graduation-cap mr-2"></i> I am a Student
                </router-link>
              </div>
            </div>
          </div>
        </div>

        <!-- Card Footer -->
        <div class="card-footer bg-white text-center py-3 border-top text-muted text-xs">
          <i class="fas fa-shield-alt mr-1 text-secondary"></i>
          Secure Role-Based Authentication &bull; Local Library System v1.0.0
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { useRouter } from 'vue-router'

const router = useRouter()
</script>

<style scoped>
.landing-page {
  min-height: 100vh;
  background: linear-gradient(135deg, #f4f6f9 0%, #e9ecef 100%);
}
.landing-container {
  width: 780px;
  max-width: 95%;
  margin: auto;
}
.portal-card {
  transition: transform 0.2s ease, box-shadow 0.2s ease;
}
.portal-card:hover {
  transform: translateY(-4px);
  box-shadow: 0 8px 24px rgba(0, 0, 0, 0.08);
}
.icon-circle {
  width: 65px;
  height: 65px;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
}
</style>
