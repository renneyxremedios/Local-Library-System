<template>
  <div class="student-info-view">
    <!-- Success & Error Alert Banners -->
    <div
      v-if="errorMessage"
      class="alert alert-danger alert-dismissible fade show shadow-sm"
      role="alert"
    >
      <h5><i class="icon fas fa-ban mr-1"></i> Error</h5>
      <span>{{ errorMessage }}</span>
      <button type="button" class="close" @click="errorMessage = ''">&times;</button>
    </div>

    <div
      v-if="successMessage"
      class="alert alert-success alert-dismissible fade show shadow-sm"
      role="alert"
    >
      <h5><i class="icon fas fa-check mr-1"></i> Success</h5>
      <span>{{ successMessage }}</span>
      <button type="button" class="close" @click="successMessage = ''">&times;</button>
    </div>

    <!-- Quick Metrics / Stat Boxes -->
    <div class="row">
      <div class="col-lg-4 col-sm-6">
        <div class="small-box bg-info shadow-sm">
          <div class="inner">
            <h3>{{ students.length }}</h3>
            <p>Total Registered Students</p>
          </div>
          <div class="icon"><i class="fas fa-users"></i></div>
        </div>
      </div>

      <div class="col-lg-4 col-sm-6">
        <div class="small-box bg-warning shadow-sm">
          <div class="inner">
            <h3>{{ studentsWithActiveLoansCount }}</h3>
            <p>Students with Active Loans</p>
          </div>
          <div class="icon"><i class="fas fa-book-reader"></i></div>
        </div>
      </div>

      <div class="col-lg-4 col-sm-12">
        <div class="small-box shadow-sm" :class="totalSystemPenalties > 0 ? 'bg-danger' : 'bg-success'">
          <div class="inner">
            <h3>${{ totalSystemPenalties.toFixed(2) }}</h3>
            <p>Total Outstanding Penalties</p>
          </div>
          <div class="icon"><i class="fas fa-hand-holding-usd"></i></div>
        </div>
      </div>
    </div>

    <!-- Main Card Container -->
    <div class="card card-primary card-outline shadow-sm">
      <!-- Card Header -->
      <div class="card-header">
        <h3 class="card-title font-weight-bold">
          <i class="fas fa-id-card mr-2 text-primary"></i> Student Information Directory
        </h3>

        <div class="card-tools">
          <button
            type="button"
            class="btn btn-outline-secondary btn-sm font-weight-bold"
            :disabled="loading"
            @click="fetchStudents"
          >
            <i class="fas fa-sync-alt mr-1" :class="{ 'fa-spin': loading }"></i> Refresh
          </button>
        </div>
      </div>

      <!-- Filter Bar -->
      <div class="card-body border-bottom bg-light py-2">
        <div class="row align-items-center">
          <div class="col-md-8 col-sm-12 mb-2 mb-md-0">
            <div class="input-group">
              <div class="input-group-prepend">
                <span class="input-group-text bg-white"><i class="fas fa-search text-muted"></i></span>
              </div>
              <input
                v-model="searchQuery"
                type="text"
                class="form-control"
                placeholder="Search students by name or email address..."
                @input="currentPage = 1"
              />
              <div v-if="searchQuery" class="input-group-append">
                <button class="btn btn-outline-secondary" type="button" @click="searchQuery = ''">
                  <i class="fas fa-times"></i>
                </button>
              </div>
            </div>
          </div>

          <div class="col-md-4 col-sm-12 text-md-right">
            <div class="input-group">
              <div class="input-group-prepend">
                <span class="input-group-text bg-white">Filter</span>
              </div>
              <select v-model="filterPenalty" class="form-control" @change="currentPage = 1">
                <option value="ALL">All Students</option>
                <option value="HAS_LOANS">With Active Loans</option>
                <option value="HAS_PENALTIES">With Active Penalties</option>
              </select>
            </div>
          </div>
        </div>
      </div>

      <!-- Data Table Body -->
      <div class="card-body table-responsive p-0">
        <table class="table table-hover table-striped text-nowrap align-middle mb-0">
          <thead class="thead-light">
            <tr>
              <th style="width: 60px">#</th>
              <th>Student Name</th>
              <th>Email Address</th>
              <th>Membership Date</th>
              <th class="text-center">Active Loans</th>
              <th class="text-center">Active Penalties</th>
              <th style="width: 200px" class="text-center">Actions</th>
            </tr>
          </thead>
          <tbody>
            <!-- Loading State -->
            <tr v-if="loading">
              <td colspan="7" class="text-center py-5">
                <div class="spinner-border text-primary" role="status">
                  <span class="sr-only">Loading students...</span>
                </div>
                <p class="text-muted mt-2 mb-0">Fetching student records from Django REST API...</p>
              </td>
            </tr>

            <!-- Empty State -->
            <tr v-else-if="paginatedStudents.length === 0">
              <td colspan="7" class="text-center py-5 text-muted">
                <i class="fas fa-user-graduate fa-3x mb-3 text-secondary"></i>
                <h5>No Student Records Found</h5>
                <p class="mb-0 small">
                  {{ searchQuery || filterPenalty !== 'ALL' ? 'No students match your filter criteria.' : 'There are no registered students in the system.' }}
                </p>
              </td>
            </tr>

            <!-- Student Rows -->
            <tr v-for="(student, index) in paginatedStudents" :key="student.id">
              <td class="font-weight-bold text-muted">
                {{ (currentPage - 1) * pageSize + index + 1 }}
              </td>
              <td>
                <span class="font-weight-bold text-dark">{{ student.name }}</span>
              </td>
              <td>
                <a :href="`mailto:${student.email}`" class="text-primary text-decoration-none">
                  {{ student.email }}
                </a>
              </td>
              <td>
                <span class="text-muted">
                  <i class="far fa-calendar-alt mr-1"></i> {{ student.membership_date }}
                </span>
              </td>
              <td class="text-center">
                <span
                  class="badge px-2 py-1"
                  :class="Number(student.active_loans_count) > 0 ? 'badge-info' : 'badge-secondary'"
                >
                  <i class="fas fa-book mr-1"></i>
                  {{ student.active_loans_count || 0 }} Loan{{ Number(student.active_loans_count) !== 1 ? 's' : '' }}
                </span>
              </td>
              <td class="text-center">
                <span
                  class="badge px-2 py-1 font-weight-bold"
                  :class="Number(student.total_active_penalties) > 0 ? 'badge-danger' : 'badge-success'"
                >
                  <i class="fas fa-dollar-sign mr-1"></i>
                  ${{ Number(student.total_active_penalties || 0).toFixed(2) }}
                </span>
              </td>
              <td class="text-center">
                <div class="btn-group btn-group-sm">
                  <!-- Edit Basic Details Button -->
                  <button
                    class="btn btn-warning font-weight-bold"
                    title="Edit Student Basic Details"
                    @click="openEditModal(student)"
                  >
                    <i class="fas fa-pencil-alt mr-1"></i> Edit
                  </button>
                  <!-- View Active Penalties / Loans Breakdown Button -->
                  <button
                    class="btn btn-info font-weight-bold"
                    title="View Active Loans and Penalty Breakdown"
                    @click="openPenaltiesModal(student)"
                  >
                    <i class="fas fa-receipt mr-1"></i> Penalties
                  </button>
                </div>
              </td>
            </tr>
          </tbody>
        </table>
      </div>

      <!-- Pagination Footer -->
      <div class="card-footer clearfix bg-white">
        <div class="row align-items-center">
          <div class="col-sm-12 col-md-5 mb-2 mb-md-0">
            <span class="text-muted small">
              Showing
              <b>{{ totalItems === 0 ? 0 : (currentPage - 1) * pageSize + 1 }}</b>
              to
              <b>{{ Math.min(currentPage * pageSize, totalItems) }}</b>
              of <b>{{ totalItems }}</b> students
            </span>
          </div>

          <div class="col-sm-12 col-md-7">
            <ul class="pagination pagination-sm m-0 float-md-right justify-content-center">
              <li class="page-item" :class="{ disabled: currentPage === 1 }">
                <a class="page-link" href="#" @click.prevent="goToPage(currentPage - 1)">&laquo;</a>
              </li>
              <li
                v-for="page in totalPages"
                :key="page"
                class="page-item"
                :class="{ active: currentPage === page }"
              >
                <a class="page-link" href="#" @click.prevent="goToPage(page)">{{ page }}</a>
              </li>
              <li class="page-item" :class="{ disabled: currentPage === totalPages || totalPages === 0 }">
                <a class="page-link" href="#" @click.prevent="goToPage(currentPage + 1)">&raquo;</a>
              </li>
            </ul>
          </div>
        </div>
      </div>
    </div>

    <!-- MODAL 1: Edit Student Basic Details -->
    <div v-if="showEditModal" class="modal-backdrop-custom">
      <div class="modal d-block" tabindex="-1" role="dialog">
        <div class="modal-dialog modal-dialog-centered" role="document">
          <div class="modal-content shadow-lg border-0">
            <div class="modal-header bg-warning text-dark">
              <h5 class="modal-title font-weight-bold">
                <i class="fas fa-user-edit mr-2"></i> Edit Student Information
              </h5>
              <button
                type="button"
                class="close text-dark"
                :disabled="savingEdit"
                @click="closeEditModal"
              >
                &times;
              </button>
            </div>

            <form @submit.prevent="handleSaveStudent">
              <div class="modal-body py-4">
                <div v-if="modalErrorMessage" class="alert alert-danger text-sm py-2 mb-3">
                  <i class="fas fa-exclamation-triangle mr-1"></i> {{ modalErrorMessage }}
                </div>

                <div class="form-group mb-3">
                  <label class="font-weight-bold">Full Name <span class="text-danger">*</span></label>
                  <div class="input-group">
                    <div class="input-group-prepend">
                      <span class="input-group-text"><i class="fas fa-user"></i></span>
                    </div>
                    <input
                      v-model="editForm.name"
                      type="text"
                      class="form-control"
                      required
                      :disabled="savingEdit"
                    />
                  </div>
                </div>

                <div class="form-group mb-3">
                  <label class="font-weight-bold">Email Address <span class="text-danger">*</span></label>
                  <div class="input-group">
                    <div class="input-group-prepend">
                      <span class="input-group-text"><i class="fas fa-envelope"></i></span>
                    </div>
                    <input
                      v-model="editForm.email"
                      type="email"
                      class="form-control"
                      required
                      :disabled="savingEdit"
                    />
                  </div>
                </div>

                <div class="form-group mb-0">
                  <label class="font-weight-bold">Membership Date <span class="text-danger">*</span></label>
                  <div class="input-group">
                    <div class="input-group-prepend">
                      <span class="input-group-text"><i class="fas fa-calendar-alt"></i></span>
                    </div>
                    <input
                      v-model="editForm.membership_date"
                      type="date"
                      class="form-control"
                      required
                      :disabled="savingEdit"
                    />
                  </div>
                </div>
              </div>

              <div class="modal-footer bg-light">
                <button
                  type="button"
                  class="btn btn-secondary"
                  :disabled="savingEdit"
                  @click="closeEditModal"
                >
                  Cancel
                </button>
                <button
                  type="submit"
                  class="btn btn-warning font-weight-bold px-4"
                  :disabled="savingEdit"
                >
                  <span v-if="savingEdit" class="spinner-border spinner-border-sm mr-1"></span>
                  Save Changes
                </button>
              </div>
            </form>
          </div>
        </div>
      </div>
    </div>

    <!-- MODAL 2: View Student Active Loans & Penalties Breakdown -->
    <div v-if="showPenaltiesModal" class="modal-backdrop-custom">
      <div class="modal d-block" tabindex="-1" role="dialog">
        <div class="modal-dialog modal-dialog-centered modal-lg" role="document">
          <div class="modal-content shadow-lg border-0">
            <div class="modal-header bg-info text-white">
              <h5 class="modal-title font-weight-bold">
                <i class="fas fa-receipt mr-2"></i>
                Active Loans & Penalties &mdash; {{ selectedStudentForPenalties?.name }}
              </h5>
              <button
                type="button"
                class="close text-white"
                @click="closePenaltiesModal"
              >
                &times;
              </button>
            </div>

            <div class="modal-body p-4">
              <!-- Student Summary Header -->
              <div class="d-flex justify-content-between align-items-center bg-light p-3 rounded mb-3 border">
                <div>
                  <strong>Student:</strong> {{ selectedStudentForPenalties?.name }}
                  <span class="text-muted small ml-2">({{ selectedStudentForPenalties?.email }})</span>
                </div>
                <div>
                  <span class="badge badge-danger px-3 py-2" style="font-size: 0.95rem;">
                    Total Unpaid Penalty: ${{ studentTotalPenalty.toFixed(2) }}
                  </span>
                </div>
              </div>

              <!-- Loading State -->
              <div v-if="loadingStudentLoans" class="text-center py-4">
                <div class="spinner-border text-info" role="status">
                  <span class="sr-only">Loading loans...</span>
                </div>
                <p class="text-muted mt-2 small">Loading active checkouts from backend...</p>
              </div>

              <!-- Empty State -->
              <div v-else-if="studentLoans.length === 0" class="text-center py-4 text-muted">
                <i class="fas fa-check-circle fa-2x text-success mb-2"></i>
                <h6>No Active Loans or Penalties</h6>
                <p class="small mb-0">This student currently has 0 active checkouts and no outstanding penalty fees.</p>
              </div>

              <!-- Loans Table -->
              <div v-else class="table-responsive">
                <table class="table table-sm table-bordered table-hover align-middle mb-0">
                  <thead class="thead-light">
                    <tr>
                      <th>Book Title</th>
                      <th>Checkout Date</th>
                      <th>Due Date</th>
                      <th>Status / Proximity</th>
                      <th>Daily Rate</th>
                      <th>Accrued Penalty</th>
                      <th class="text-center">Action</th>
                    </tr>
                  </thead>
                  <tbody>
                    <tr
                      v-for="loan in studentLoans"
                      :key="loan.id"
                      :class="{ 'table-danger': loan.is_overdue, 'table-warning': loan.is_due_soon && !loan.is_overdue }"
                    >
                      <td class="font-weight-bold text-dark">{{ loan.book_title }}</td>
                      <td>{{ loan.checkout_date }}</td>
                      <td>
                        <span :class="{ 'text-danger font-weight-bold': loan.is_overdue }">
                          {{ loan.due_date }}
                        </span>
                      </td>
                      <td>
                        <span v-if="loan.is_overdue" class="badge badge-danger">
                          <i class="fas fa-exclamation-triangle mr-1"></i> Overdue ({{ Math.abs(loan.days_until_due) }}d)
                        </span>
                        <span v-else-if="loan.is_due_soon" class="badge badge-warning text-dark font-weight-bold">
                          <i class="fas fa-clock mr-1"></i> Due in {{ loan.days_until_due }}d
                        </span>
                        <span v-else class="badge badge-success">
                          <i class="fas fa-check mr-1"></i> Active ({{ loan.days_until_due }}d left)
                        </span>
                      </td>
                      <td>${{ Number(loan.penalty_fee || 0).toFixed(2) }}</td>
                      <td>
                        <span class="font-weight-bold" :class="Number(loan.calculated_penalty_fee) > 0 ? 'text-danger' : 'text-muted'">
                          ${{ Number(loan.calculated_penalty_fee || 0).toFixed(2) }}
                        </span>
                      </td>
                      <td class="text-center">
                        <button
                          class="btn btn-xs btn-outline-success font-weight-bold"
                          :disabled="returningLoanId === loan.id"
                          @click="handleReturnFromModal(loan)"
                        >
                          <span v-if="returningLoanId === loan.id" class="spinner-border spinner-border-sm mr-1"></span>
                          <i v-else class="fas fa-undo mr-1"></i>
                          Return
                        </button>
                      </td>
                    </tr>
                  </tbody>
                </table>
              </div>
            </div>

            <div class="modal-footer bg-light">
              <button
                type="button"
                class="btn btn-secondary btn-sm font-weight-bold"
                @click="closePenaltiesModal"
              >
                Close
              </button>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import apiClient from '../services/api'
import borrowerService from '../services/borrowerService'
import checkoutService from '../services/checkoutService'

// State
const students = ref([])
const loading = ref(false)
const searchQuery = ref('')
const filterPenalty = ref('ALL')
const errorMessage = ref('')
const successMessage = ref('')

const currentPage = ref(1)
const pageSize = ref(10)

// Modal 1: Edit Details State
const showEditModal = ref(false)
const savingEdit = ref(false)
const modalErrorMessage = ref('')
const editingStudentId = ref(null)
const editForm = ref({
  name: '',
  email: '',
  membership_date: ''
})

// Modal 2: Penalties Breakdown State
const showPenaltiesModal = ref(false)
const selectedStudentForPenalties = ref(null)
const studentLoans = ref([])
const loadingStudentLoans = ref(false)
const returningLoanId = ref(null)

// Computed Summary Stats
const studentsWithActiveLoansCount = computed(() => {
  return students.value.filter((s) => Number(s.active_loans_count) > 0).length
})

const totalSystemPenalties = computed(() => {
  return students.value.reduce((sum, s) => {
    return sum + (Number(s.total_active_penalties) || 0)
  }, 0)
})

const studentTotalPenalty = computed(() => {
  return studentLoans.value.reduce((sum, l) => {
    return sum + (Number(l.calculated_penalty_fee) || 0)
  }, 0)
})

// Fetch all students/borrowers
const fetchStudents = async () => {
  loading.value = true
  errorMessage.value = ''
  try {
    const data = await borrowerService.getBorrowers()
    students.value = Array.isArray(data) ? data : data.results || []
  } catch (err) {
    console.error('Failed to load students:', err)
    errorMessage.value = 'Failed to load students from API. Ensure Django backend is running.'
  } finally {
    loading.value = false
  }
}

// Filtered Students List
const filteredStudents = computed(() => {
  const query = searchQuery.value.toLowerCase().trim()

  return students.value.filter((s) => {
    const matchesQuery =
      !query ||
      s.name?.toLowerCase().includes(query) ||
      s.email?.toLowerCase().includes(query)

    let matchesFilter = true
    if (filterPenalty.value === 'HAS_LOANS') {
      matchesFilter = Number(s.active_loans_count) > 0
    } else if (filterPenalty.value === 'HAS_PENALTIES') {
      matchesFilter = Number(s.total_active_penalties) > 0
    }

    return matchesQuery && matchesFilter
  })
})

const totalItems = computed(() => filteredStudents.value.length)
const totalPages = computed(() => Math.ceil(totalItems.value / pageSize.value) || 1)

const paginatedStudents = computed(() => {
  const start = (currentPage.value - 1) * pageSize.value
  return filteredStudents.value.slice(start, start + pageSize.value)
})

const goToPage = (page) => {
  if (page >= 1 && page <= totalPages.value) {
    currentPage.value = page
  }
}

// Edit Modal Functions
const openEditModal = (student) => {
  editingStudentId.value = student.id
  modalErrorMessage.value = ''
  editForm.value = {
    name: student.name || '',
    email: student.email || '',
    membership_date: student.membership_date || ''
  }
  showEditModal.value = true
}

const closeEditModal = () => {
  showEditModal.value = false
  editingStudentId.value = null
  modalErrorMessage.value = ''
}

const handleSaveStudent = async () => {
  savingEdit.value = true
  modalErrorMessage.value = ''

  try {
    const updated = await borrowerService.updateBorrower(editingStudentId.value, editForm.value)
    const idx = students.value.findIndex((s) => s.id === editingStudentId.value)
    if (idx !== -1) {
      students.value[idx] = { ...students.value[idx], ...updated }
    }
    successMessage.value = `Student details for "${updated.name}" updated successfully!`
    closeEditModal()
  } catch (err) {
    console.error('Failed to update student details:', err)
    if (err.response?.data) {
      const errors = err.response.data
      const firstError = Object.entries(errors)
        .map(([k, v]) => `${k}: ${Array.isArray(v) ? v.join(' ') : v}`)
        .join(' | ')
      modalErrorMessage.value = firstError || 'Failed to update student details.'
    } else {
      modalErrorMessage.value = 'Failed to connect to API server.'
    }
  } finally {
    savingEdit.value = false
  }
}

// Penalties Modal Functions
const openPenaltiesModal = async (student) => {
  selectedStudentForPenalties.value = student
  showPenaltiesModal.value = true
  loadingStudentLoans.value = true
  studentLoans.value = []

  try {
    const res = await apiClient.get(`/students/${student.id}/active-checkouts/`)
    studentLoans.value = Array.isArray(res.data) ? res.data : res.data.results || []
  } catch (err) {
    console.error('Failed to fetch student active checkouts:', err)
    try {
      const fallbackRes = await apiClient.get(`/borrowers/${student.id}/active-checkouts/`)
      studentLoans.value = Array.isArray(fallbackRes.data) ? fallbackRes.data : fallbackRes.data.results || []
    } catch (fallbackErr) {
      console.error('Fallback active checkouts failed:', fallbackErr)
    }
  } finally {
    loadingStudentLoans.value = false
  }
}

const closePenaltiesModal = () => {
  showPenaltiesModal.value = false
  selectedStudentForPenalties.value = null
  studentLoans.value = []
}

const handleReturnFromModal = async (loan) => {
  if (!confirm(`Mark "${loan.book_title}" as returned?`)) return

  returningLoanId.value = loan.id
  try {
    await checkoutService.returnBook(loan.id)
    studentLoans.value = studentLoans.value.filter((l) => l.id !== loan.id)
    successMessage.value = `Book "${loan.book_title}" returned successfully.`
    // Refresh students table to update counts and penalties
    await fetchStudents()
  } catch (err) {
    console.error('Failed to return book from modal:', err)
    alert(err.response?.data?.detail || 'Failed to return book.')
  } finally {
    returningLoanId.value = null
  }
}

onMounted(() => {
  fetchStudents()
})
</script>

<style scoped>
.table td,
.table th {
  vertical-align: middle;
}
.modal-backdrop-custom {
  position: fixed;
  top: 0;
  left: 0;
  width: 100vw;
  height: 100vh;
  background-color: rgba(0, 0, 0, 0.5);
  z-index: 1050;
  display: flex;
  align-items: center;
  justify-content: center;
}
.modal {
  overflow-y: auto;
}
.small-box .icon {
  top: 10px;
  right: 15px;
}
</style>
