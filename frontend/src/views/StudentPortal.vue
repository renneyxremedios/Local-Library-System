<template>
  <div class="student-portal-view">
    <!-- PROMINENT ADMINLTE ALERT BANNERS AT TOP OF SCREEN -->

    <!-- Overdue Penalty Fee Alert Banner (Danger) -->
    <div
      v-if="overdueCheckouts.length > 0 || totalPenaltyFee > 0"
      class="alert alert-danger alert-dismissible fade show shadow mb-3"
      role="alert"
    >
      <div class="d-flex align-items-start">
        <div class="mr-3 mt-1">
          <i class="fas fa-exclamation-triangle fa-2x"></i>
        </div>
        <div class="flex-grow-1">
          <h5 class="alert-heading font-weight-bold mb-1">
            <i class="fas fa-receipt mr-1"></i> Overdue Books & Outstanding Penalties!
          </h5>
          <p class="mb-1">
            You currently have <strong>{{ overdueCheckouts.length }}</strong> overdue loan{{ overdueCheckouts.length !== 1 ? 's' : '' }}
            with a total accumulated penalty fee of
            <span class="badge badge-light text-danger font-weight-bold px-2 py-1 ml-1" style="font-size: 1rem;">
              ${{ totalPenaltyFee.toFixed(2) }}
            </span>.
          </p>
          <ul class="mb-0 pl-3 small">
            <li v-for="item in overdueCheckouts" :key="item.id">
              <strong>{{ item.book_title }}</strong> &mdash; Was due on <strong>{{ item.due_date }}</strong>
              ({{ Math.abs(item.days_until_due) }} day{{ Math.abs(item.days_until_due) !== 1 ? 's' : '' }} overdue).
              Accrued fee: <strong>${{ Number(item.calculated_penalty_fee || 0).toFixed(2) }}</strong>
            </li>
          </ul>
        </div>
      </div>
    </div>

    <!-- Almost Due Alert Banner (Warning: within 2 days) -->
    <div
      v-if="dueSoonCheckouts.length > 0"
      class="alert alert-warning alert-dismissible fade show shadow mb-3"
      role="alert"
    >
      <div class="d-flex align-items-start">
        <div class="mr-3 mt-1">
          <i class="fas fa-clock fa-2x text-dark"></i>
        </div>
        <div class="flex-grow-1">
          <h5 class="alert-heading font-weight-bold mb-1 text-dark">
            <i class="fas fa-hourglass-half mr-1"></i> Action Required: Books Due Soon!
          </h5>
          <p class="mb-1 text-dark">
            You have <strong>{{ dueSoonCheckouts.length }}</strong> book{{ dueSoonCheckouts.length !== 1 ? 's' : '' }}
            due within the next 2 days. Please return or renew them promptly to avoid penalty fees.
          </p>
          <ul class="mb-0 pl-3 small text-dark font-weight-bold">
            <li v-for="item in dueSoonCheckouts" :key="item.id">
              "{{ item.book_title }}" is due on <strong>{{ item.due_date }}</strong>
              <span class="badge badge-dark ml-2">
                {{ item.days_until_due === 0 ? 'Due Today' : item.days_until_due === 1 ? 'Due Tomorrow' : 'Due in 2 Days' }}
              </span>
            </li>
          </ul>
        </div>
      </div>
    </div>

    <!-- Feedback Alerts -->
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

    <!-- Student Profile Header Card -->
    <div class="card card-primary card-outline shadow-sm mb-4">
      <div class="card-body py-3">
        <div class="row align-items-center">
          <div class="col-md-8 col-sm-12 mb-2 mb-md-0 d-flex align-items-center">
            <div class="bg-primary text-white rounded-circle p-3 mr-3 shadow-sm text-center" style="width: 50px; height: 50px;">
              <i class="fas fa-user-graduate fa-lg"></i>
            </div>
            <div>
              <h5 class="font-weight-bold mb-0 text-dark">
                {{ currentStudent?.name || 'Student Borrower' }}
              </h5>
              <p class="text-muted small mb-0">
                <i class="fas fa-envelope mr-1"></i> {{ currentStudent?.email || 'N/A' }}
                <span v-if="currentStudent?.membership_date">
                  | <i class="fas fa-id-badge ml-1 mr-1"></i> Member since {{ currentStudent.membership_date }}
                </span>
              </p>
            </div>
          </div>

          <div class="col-md-4 col-sm-12 text-md-right">
            <button
              class="btn btn-outline-primary btn-sm font-weight-bold"
              title="Refresh My Portal"
              :disabled="loadingCheckouts || loadingBooks"
              @click="refreshAll"
            >
              <i class="fas fa-sync-alt mr-1" :class="{ 'fa-spin': loadingCheckouts || loadingBooks }"></i>
              Refresh Portal
            </button>
          </div>
        </div>
      </div>
    </div>

    <!-- Student Quick Stat Summary Cards -->
    <div class="row">
      <div class="col-lg-3 col-6">
        <div class="small-box bg-info shadow-sm">
          <div class="inner">
            <h3>{{ activeCheckouts.length }}</h3>
            <p>Active Loans</p>
          </div>
          <div class="icon"><i class="fas fa-book-reader"></i></div>
        </div>
      </div>

      <div class="col-lg-3 col-6">
        <div class="small-box bg-warning shadow-sm">
          <div class="inner">
            <h3>{{ dueSoonCheckouts.length }}</h3>
            <p>Due in &le; 2 Days</p>
          </div>
          <div class="icon"><i class="fas fa-hourglass-half"></i></div>
        </div>
      </div>

      <div class="col-lg-3 col-6">
        <div class="small-box bg-danger shadow-sm">
          <div class="inner">
            <h3>{{ overdueCheckouts.length }}</h3>
            <p>Overdue Books</p>
          </div>
          <div class="icon"><i class="fas fa-exclamation-circle"></i></div>
        </div>
      </div>

      <div class="col-lg-3 col-6">
        <div class="small-box shadow-sm" :class="totalPenaltyFee > 0 ? 'bg-danger' : 'bg-success'">
          <div class="inner">
            <h3>${{ totalPenaltyFee.toFixed(2) }}</h3>
            <p>Accrued Penalties</p>
          </div>
          <div class="icon"><i class="fas fa-dollar-sign"></i></div>
        </div>
      </div>
    </div>

    <!-- SECTION 1: Active Checkouts Table -->
    <div class="card card-outline card-info shadow-sm mb-4">
      <div class="card-header bg-white d-flex align-items-center justify-content-between">
        <h3 class="card-title font-weight-bold text-dark mb-0">
          <i class="fas fa-book-open mr-2 text-info"></i> My Active Book Loans
        </h3>
        <div class="card-tools d-flex align-items-center">
          <span class="badge badge-info font-weight-bold px-2 py-1 mr-2">
            {{ activeCheckouts.length }} Currently Checked Out
          </span>

          <!-- Archive button that appears once the librarian verifies that books have been returned -->
          <button
            v-if="archivedCheckouts.length > 0"
            class="btn btn-secondary btn-sm font-weight-bold shadow-sm"
            title="View verified returned books history"
            @click="showArchiveModal = true"
          >
            <i class="fas fa-archive mr-1 text-warning"></i>
            Archive ({{ archivedCheckouts.length }} Returned)
          </button>
        </div>
      </div>

      <div class="card-body table-responsive p-0">
        <!-- Loading -->
        <div v-if="loadingCheckouts" class="text-center py-4">
          <div class="spinner-border text-info" role="status">
            <span class="sr-only">Loading loans...</span>
          </div>
          <p class="text-muted mt-2 small">Loading active student loans from API...</p>
        </div>

        <!-- Empty -->
        <div v-else-if="activeCheckouts.length === 0" class="text-center py-5 text-muted">
          <i class="fas fa-check-circle fa-3x text-success mb-3"></i>
          <h5>No Active Loans</h5>
          <p class="mb-0 small">You have no books currently checked out. Browse the catalog below to borrow a book!</p>
        </div>

        <!-- Table -->
        <table v-else class="table table-hover table-striped text-nowrap align-middle mb-0">
          <thead class="thead-light">
            <tr>
              <th style="width: 50px">#</th>
              <th>Book Title</th>
              <th>Checkout Date</th>
              <th>Due Date</th>
              <th>Status / Proximity</th>
              <th>Penalty Fee Rate</th>
              <th class="text-right pr-4">Accrued Penalty</th>
            </tr>
          </thead>
          <tbody>
            <tr
              v-for="(loan, index) in activeCheckouts"
              :key="loan.id"
              :class="{
                'table-danger': loan.is_overdue,
                'table-warning': loan.is_due_soon && !loan.is_overdue
              }"
            >
              <td class="font-weight-bold text-muted">{{ index + 1 }}</td>
              <td>
                <span class="font-weight-bold text-dark">{{ loan.book_title || 'Untitled Book' }}</span>
              </td>
              <td>{{ loan.checkout_date }}</td>
              <td>
                <span :class="{ 'text-danger font-weight-bold': loan.is_overdue, 'text-warning font-weight-bold': loan.is_due_soon && !loan.is_overdue }">
                  <i class="far fa-calendar-alt mr-1"></i> {{ loan.due_date }}
                </span>
              </td>
              <td>
                <!-- Badges -->
                <span v-if="loan.is_overdue" class="badge badge-danger">
                  <i class="fas fa-exclamation-triangle mr-1"></i> Overdue ({{ Math.abs(loan.days_until_due) }}d past due)
                </span>
                <span v-else-if="loan.is_due_soon" class="badge badge-warning text-dark font-weight-bold">
                  <i class="fas fa-clock mr-1"></i>
                  {{ loan.days_until_due === 0 ? 'Due Today' : loan.days_until_due === 1 ? 'Due Tomorrow' : 'Due in 2 Days' }}
                </span>
                <span v-else class="badge badge-success">
                  <i class="fas fa-check mr-1"></i> On Time ({{ loan.days_until_due }}d left)
                </span>
              </td>
              <td>${{ Number(loan.penalty_fee || 0).toFixed(2) }}/day</td>
              <td class="text-right pr-4">
                <span
                  class="font-weight-bold"
                  :class="Number(loan.calculated_penalty_fee) > 0 ? 'text-danger' : 'text-muted'"
                >
                  ${{ Number(loan.calculated_penalty_fee || 0).toFixed(2) }}
                </span>
              </td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>

    <!-- SECTION 2: Available Books Catalog with 'Borrow' Action -->
    <div class="card card-outline card-success shadow-sm">
      <div class="card-header bg-white">
        <h3 class="card-title font-weight-bold text-dark">
          <i class="fas fa-books mr-2 text-success"></i> Available Library Books
        </h3>
        <div class="card-tools">
          <span class="badge badge-success font-weight-bold px-2 py-1">
            {{ availableBooks.length }} Books Available to Borrow
          </span>
        </div>
      </div>

      <!-- Search filter bar -->
      <div class="card-body border-bottom bg-light py-2">
        <div class="row align-items-center">
          <div class="col-md-9 col-sm-8 mb-2 mb-md-0">
            <div class="input-group input-group-sm">
              <div class="input-group-prepend">
                <span class="input-group-text bg-white"><i class="fas fa-search text-muted"></i></span>
              </div>
              <input
                v-model="catalogSearchQuery"
                type="text"
                class="form-control"
                placeholder="Search available books by title, author, or ISBN..."
              />
              <div v-if="catalogSearchQuery" class="input-group-append">
                <button class="btn btn-outline-secondary" type="button" @click="catalogSearchQuery = ''">
                  <i class="fas fa-times"></i>
                </button>
              </div>
            </div>
          </div>
          <div class="col-md-3 col-sm-4 text-right">
            <button
              class="btn btn-outline-secondary btn-sm btn-block"
              :disabled="loadingBooks"
              @click="fetchAvailableBooks"
            >
              <i class="fas fa-sync-alt mr-1" :class="{ 'fa-spin': loadingBooks }"></i> Refresh Catalog
            </button>
          </div>
        </div>
      </div>

      <div class="card-body table-responsive p-0">
        <!-- Loading -->
        <div v-if="loadingBooks" class="text-center py-4">
          <div class="spinner-border text-success" role="status">
            <span class="sr-only">Loading catalog...</span>
          </div>
          <p class="text-muted mt-2 small">Loading available books...</p>
        </div>

        <!-- Empty -->
        <div v-else-if="filteredAvailableBooks.length === 0" class="text-center py-5 text-muted">
          <i class="fas fa-book-open fa-3x text-secondary mb-3"></i>
          <h5>No Available Books Found</h5>
          <p class="mb-0 small">
            {{ catalogSearchQuery ? 'No available books match your search query.' : 'All books are currently checked out or in maintenance.' }}
          </p>
        </div>

        <!-- Table of Available Books -->
        <table v-else class="table table-hover table-striped text-nowrap align-middle mb-0">
          <thead class="thead-light">
            <tr>
              <th style="width: 50px">#</th>
              <th>Title</th>
              <th>Author</th>
              <th>ISBN</th>
              <th class="text-center">Status</th>
              <th style="width: 140px" class="text-center">Action</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="(book, idx) in filteredAvailableBooks" :key="book.id">
              <td class="font-weight-bold text-muted">{{ idx + 1 }}</td>
              <td>
                <span class="font-weight-bold text-dark">{{ book.title }}</span>
              </td>
              <td>{{ book.author }}</td>
              <td><code>{{ book.isbn }}</code></td>
              <td class="text-center">
                <span class="badge badge-success px-2 py-1">
                  <i class="fas fa-check-circle mr-1"></i> Available
                </span>
              </td>
              <td class="text-center">
                <button
                  class="btn btn-sm btn-primary font-weight-bold px-3"
                  :disabled="borrowingId === book.id || !currentStudent?.id"
                  @click="handleBorrowBook(book)"
                >
                  <span v-if="borrowingId === book.id" class="spinner-border spinner-border-sm mr-1"></span>
                  <i v-else class="fas fa-cart-plus mr-1"></i>
                  Borrow
                </button>
              </td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>

    <!-- MODAL: Past Borrowed Books (Archive) -->
    <div v-if="showArchiveModal" class="modal-backdrop-custom">
      <div class="modal d-block" tabindex="-1" role="dialog">
        <div class="modal-dialog modal-dialog-centered modal-lg" role="document">
          <div class="modal-content shadow-lg border-0">
            <div class="modal-header bg-secondary text-white">
              <h5 class="modal-title font-weight-bold">
                <i class="fas fa-archive mr-2"></i> Past Borrowed Books Archive
              </h5>
              <button
                type="button"
                class="close text-white"
                @click="showArchiveModal = false"
              >
                &times;
              </button>
            </div>

            <div class="modal-body p-4">
              <!-- Helper Callout -->
              <div class="callout callout-info py-2 px-3 mb-3 bg-light text-sm">
                <i class="fas fa-check-double text-info mr-1"></i>
                These records represent books you previously borrowed that have been <strong>verified and returned</strong> by the Library Manager.
              </div>

              <!-- Loading State -->
              <div v-if="loadingArchive" class="text-center py-4">
                <div class="spinner-border text-secondary" role="status">
                  <span class="sr-only">Loading archive...</span>
                </div>
                <p class="text-muted mt-2 small">Loading borrowing archive...</p>
              </div>

              <!-- Empty State -->
              <div v-else-if="archivedCheckouts.length === 0" class="text-center py-4 text-muted">
                <i class="fas fa-box-open fa-3x text-secondary mb-2"></i>
                <h6>No Archived Books</h6>
                <p class="small mb-0">You have no verified returned books yet.</p>
              </div>

              <!-- Archive Table -->
              <div v-else class="table-responsive">
                <table class="table table-hover table-striped text-nowrap align-middle mb-0">
                  <thead class="thead-light">
                    <tr>
                      <th style="width: 50px">#</th>
                      <th>Book Title</th>
                      <th>Checkout Date</th>
                      <th>Due Date</th>
                      <th>Return Status</th>
                      <th class="text-right pr-3">Daily Rate</th>
                    </tr>
                  </thead>
                  <tbody>
                    <tr v-for="(record, idx) in archivedCheckouts" :key="record.id">
                      <td class="font-weight-bold text-muted">{{ idx + 1 }}</td>
                      <td>
                        <span class="font-weight-bold text-dark">{{ record.book_title || 'Untitled Book' }}</span>
                      </td>
                      <td>{{ record.checkout_date }}</td>
                      <td>{{ record.due_date }}</td>
                      <td>
                        <span class="badge badge-success px-2 py-1 font-weight-bold">
                          <i class="fas fa-check-circle mr-1"></i> Returned & Verified
                        </span>
                      </td>
                      <td class="text-right pr-3 text-muted">
                        ${{ Number(record.penalty_fee || 0).toFixed(2) }}/day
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
                @click="showArchiveModal = false"
              >
                Close Archive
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
import bookService from '../services/bookService'
import borrowerService from '../services/borrowerService'
import checkoutService from '../services/checkoutService'

// Authenticated Student State
const currentStudent = ref({
  id: null,
  name: 'Student Borrower',
  email: '',
  membership_date: ''
})
const loadingStudent = ref(false)

// Active Checkouts State
const activeCheckouts = ref([])
const loadingCheckouts = ref(false)

// Archived (Returned & Verified) Checkouts State
const archivedCheckouts = ref([])
const loadingArchive = ref(false)
const showArchiveModal = ref(false)

// Catalog State
const availableBooks = ref([])
const loadingBooks = ref(false)
const borrowingId = ref(null)
const catalogSearchQuery = ref('')

// Alert / Notification State
const errorMessage = ref('')
const successMessage = ref('')

// Overdue Checkouts Computed List
const overdueCheckouts = computed(() => {
  return activeCheckouts.value.filter((loan) => loan.is_overdue || (loan.days_until_due !== undefined && loan.days_until_due < 0))
})

// Due Soon Checkouts Computed List (within 2 days: 0 <= days <= 2)
const dueSoonCheckouts = computed(() => {
  return activeCheckouts.value.filter((loan) => loan.is_due_soon && !loan.is_overdue)
})

// Total Accumulated Penalty Fee
const totalPenaltyFee = computed(() => {
  return activeCheckouts.value.reduce((sum, loan) => {
    return sum + (Number(loan.calculated_penalty_fee) || 0)
  }, 0)
})

// Filtered Available Books Catalog
const filteredAvailableBooks = computed(() => {
  const query = catalogSearchQuery.value.toLowerCase().trim()
  if (!query) return availableBooks.value

  return availableBooks.value.filter((b) => {
    return (
      b.title?.toLowerCase().includes(query) ||
      b.author?.toLowerCase().includes(query) ||
      b.isbn?.includes(query)
    )
  })
})

// Helper date strings
const getTodayDateString = () => new Date().toISOString().split('T')[0]
const getDueDateString = (daysAhead = 14) => {
  const d = new Date()
  d.setDate(d.getDate() + daysAhead)
  return d.toISOString().split('T')[0]
}

// Load Authenticated Student Profile
const loadStudentProfile = async () => {
  loadingStudent.value = true
  try {
    const storedAuth = JSON.parse(localStorage.getItem('authUser') || '{}')
    if (storedAuth?.id) {
      currentStudent.value.id = storedAuth.id
      currentStudent.value.name = storedAuth.name || 'Student Borrower'
      currentStudent.value.email = storedAuth.email || ''

      try {
        const fullProfile = await borrowerService.getBorrower(storedAuth.id)
        if (fullProfile) {
          currentStudent.value = { ...currentStudent.value, ...fullProfile }
        }
      } catch (profileErr) {
        console.warn('Could not fetch fresh student profile from API:', profileErr)
      }
    } else {
      // Fallback: fetch borrowers list to identify first student account
      const data = await borrowerService.getBorrowers()
      const list = Array.isArray(data) ? data : data.results || []
      if (list.length > 0) {
        currentStudent.value = list[0]
      }
    }
  } catch (err) {
    console.error('Failed to load student profile:', err)
  } finally {
    loadingStudent.value = false
  }
}

// Fetch Active Checkouts for Authenticated Student via Axios
const fetchActiveCheckouts = async () => {
  if (!currentStudent.value?.id) return

  loadingCheckouts.value = true
  try {
    // Call dedicated student active-checkouts API endpoint
    const response = await apiClient.get(`/students/${currentStudent.value.id}/active-checkouts/`)
    activeCheckouts.value = Array.isArray(response.data) ? response.data : response.data.results || []
  } catch (err) {
    console.error('Failed to fetch active checkouts:', err)
    // Fallback to borrowers viewset action endpoint
    try {
      const fallbackResponse = await apiClient.get(`/borrowers/${currentStudent.value.id}/active-checkouts/`)
      activeCheckouts.value = Array.isArray(fallbackResponse.data) ? fallbackResponse.data : fallbackResponse.data.results || []
    } catch (fallbackErr) {
      console.error('Fallback endpoint also failed:', fallbackErr)
      errorMessage.value = 'Failed to load active checkouts for student.'
    }
  } finally {
    loadingCheckouts.value = false
  }
}

// Fetch Archived (Returned & Verified) Checkouts for Authenticated Student
const fetchArchivedCheckouts = async () => {
  if (!currentStudent.value?.id) return

  loadingArchive.value = true
  try {
    const response = await apiClient.get(`/students/${currentStudent.value.id}/archive/`)
    archivedCheckouts.value = Array.isArray(response.data) ? response.data : response.data.results || []
  } catch (err) {
    console.error('Failed to fetch archive checkouts:', err)
    try {
      const fallback = await apiClient.get(`/borrowers/${currentStudent.value.id}/archive/`)
      archivedCheckouts.value = Array.isArray(fallback.data) ? fallback.data : fallback.data.results || []
    } catch (fallbackErr) {
      console.error('Fallback archive endpoint also failed:', fallbackErr)
    }
  } finally {
    loadingArchive.value = false
  }
}

// Fetch Available Catalog Books
const fetchAvailableBooks = async () => {
  loadingBooks.value = true
  try {
    const data = await bookService.getBooks()
    const list = Array.isArray(data) ? data : data.results || []
    availableBooks.value = list.filter((b) => b.status === 'AVAILABLE')
  } catch (err) {
    console.error('Failed to load available catalog books:', err)
    errorMessage.value = 'Failed to load library catalog.'
  } finally {
    loadingBooks.value = false
  }
}

// Refresh Entire Portal
const refreshAll = async () => {
  errorMessage.value = ''
  successMessage.value = ''
  await Promise.all([
    loadStudentProfile(),
    fetchActiveCheckouts(),
    fetchArchivedCheckouts(),
    fetchAvailableBooks()
  ])
}

// Handle 'Borrow' Book Action
const handleBorrowBook = async (book) => {
  if (!currentStudent.value?.id) {
    errorMessage.value = 'Student account session not found. Please log in again.'
    return
  }

  borrowingId.value = book.id
  errorMessage.value = ''
  successMessage.value = ''

  try {
    const payload = {
      book: book.id,
      borrower: currentStudent.value.id,
      checkout_date: getTodayDateString(),
      due_date: getDueDateString(14),
      penalty_fee: '1.00'
    }

    await checkoutService.createCheckout(payload)
    successMessage.value = `Successfully borrowed "${book.title}"! Due date: ${payload.due_date}.`

    // Refresh active loans, archive, and available inventory
    await Promise.all([fetchActiveCheckouts(), fetchArchivedCheckouts(), fetchAvailableBooks()])
  } catch (err) {
    console.error('Failed to borrow book:', err)
    if (err.response?.data?.detail) {
      errorMessage.value = err.response.data.detail
    } else if (err.response?.data?.book) {
      errorMessage.value = Array.isArray(err.response.data.book) ? err.response.data.book.join(' ') : err.response.data.book
    } else {
      errorMessage.value = `Failed to borrow "${book.title}". Please try again.`
    }
  } finally {
    borrowingId.value = null
  }
}

// Initialize on Component Mount
onMounted(async () => {
  await loadStudentProfile()
  await Promise.all([
    fetchActiveCheckouts(),
    fetchArchivedCheckouts(),
    fetchAvailableBooks()
  ])
})
</script>

<style scoped>
.table td,
.table th {
  vertical-align: middle;
}
.alert-heading {
  font-size: 1.15rem;
}
.small-box .icon {
  top: 10px;
  right: 15px;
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
</style>
