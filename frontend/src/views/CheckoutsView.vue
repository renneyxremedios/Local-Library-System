<template>
  <div class="checkouts-view">
    <!-- Error Alert Banner -->
    <div
      v-if="errorMessage"
      class="alert alert-danger alert-dismissible fade show shadow-sm"
      role="alert"
    >
      <h5><i class="icon fas fa-ban mr-1"></i> Error</h5>
      <span>{{ errorMessage }}</span>
      <button
        type="button"
        class="close"
        aria-label="Close"
        @click="errorMessage = ''"
      >
        <span aria-hidden="true">&times;</span>
      </button>
    </div>

    <!-- Success Alert Banner -->
    <div
      v-if="successMessage"
      class="alert alert-success alert-dismissible fade show shadow-sm"
      role="alert"
    >
      <h5><i class="icon fas fa-check mr-1"></i> Success</h5>
      <span>{{ successMessage }}</span>
      <button
        type="button"
        class="close"
        aria-label="Close"
        @click="successMessage = ''"
      >
        <span aria-hidden="true">&times;</span>
      </button>
    </div>

    <!-- Main Card Container -->
    <div class="card card-warning card-outline shadow-sm">
      <!-- Card Header -->
      <div class="card-header">
        <h3 class="card-title font-weight-bold text-dark">
          <i class="fas fa-exchange-alt mr-2 text-warning"></i> Checkout & Return Records
        </h3>
        <div class="card-tools">
          <button
            type="button"
            class="btn btn-warning btn-sm font-weight-bold"
            @click="isModalOpen = true"
          >
            <i class="fas fa-plus mr-1"></i> New Book Checkout
          </button>
        </div>
      </div>

      <!-- Filter / Search Bar -->
      <div class="card-body border-bottom bg-light py-2">
        <div class="row align-items-center">
          <div class="col-md-6 col-sm-12 mb-2 mb-md-0">
            <div class="input-group">
              <div class="input-group-prepend">
                <span class="input-group-text bg-white">
                  <i class="fas fa-search text-muted"></i>
                </span>
              </div>
              <input
                v-model="searchQuery"
                type="text"
                class="form-control"
                placeholder="Search by Book Title or Borrower Name..."
                @input="currentPage = 1"
              />
              <div v-if="searchQuery" class="input-group-append">
                <button
                  class="btn btn-outline-secondary"
                  type="button"
                  @click="searchQuery = ''"
                >
                  <i class="fas fa-times"></i>
                </button>
              </div>
            </div>
          </div>

          <div class="col-md-4 col-sm-8 mb-2 mb-md-0">
            <div class="input-group">
              <div class="input-group-prepend">
                <span class="input-group-text bg-white">Status</span>
              </div>
              <select
                v-model="selectedStatus"
                class="form-control"
                @change="currentPage = 1"
              >
                <option value="">All Records</option>
                <option value="ACTIVE">Active Loans</option>
                <option value="OVERDUE">Overdue Only</option>
                <option value="RETURNED">Returned / Completed</option>
              </select>
            </div>
          </div>

          <div class="col-md-2 col-sm-4 text-right">
            <button
              class="btn btn-outline-secondary btn-block"
              title="Refresh table from API"
              :disabled="loading"
              @click="fetchCheckouts"
            >
              <i class="fas fa-sync-alt mr-1" :class="{ 'fa-spin': loading }"></i> Refresh
            </button>
          </div>
        </div>
      </div>

      <!-- Table Body -->
      <div class="card-body table-responsive p-0">
        <!-- Loading State -->
        <div v-if="loading" class="text-center py-5">
          <div class="spinner-border text-warning" role="status">
            <span class="sr-only">Loading records...</span>
          </div>
          <p class="text-muted mt-2">Loading checkout records...</p>
        </div>

        <!-- Empty State -->
        <div v-else-if="filteredRecords.length === 0" class="text-center py-5">
          <i class="fas fa-folder-open fa-3x text-muted mb-3"></i>
          <h5 class="text-muted">No checkout records found</h5>
          <p class="text-muted small">
            {{ searchQuery || selectedStatus ? 'Try adjusting your search filters or status selection.' : 'Click "New Book Checkout" above to register a loan.' }}
          </p>
        </div>

        <!-- Records Table -->
        <table v-else class="table table-hover table-striped text-nowrap align-middle mb-0">
          <thead class="thead-light">
            <tr>
              <th style="width: 60px">#</th>
              <th>Book Title</th>
              <th>Borrower Name</th>
              <th>Checkout Date</th>
              <th>Due Date</th>
              <th class="text-center">Status</th>
              <th style="width: 150px" class="text-center">Actions</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="(record, index) in paginatedRecords" :key="record.id">
              <td>{{ (currentPage - 1) * pageSize + index + 1 }}</td>
              <td>
                <span class="font-weight-bold text-dark">{{ record.book_title || 'Untitled Book' }}</span>
              </td>
              <td>
                <i class="fas fa-user-circle mr-1 text-secondary"></i>
                {{ record.borrower_name || 'Anonymous' }}
              </td>
              <td>{{ record.checkout_date }}</td>
              <td>
                <span :class="{ 'text-danger font-weight-bold': isOverdue(record) }">
                  <i v-if="isOverdue(record)" class="fas fa-exclamation-triangle text-danger mr-1"></i>
                  {{ record.due_date }}
                </span>
              </td>
              <td class="text-center">
                <span
                  class="badge"
                  :class="record.returned ? 'badge-success' : isOverdue(record) ? 'badge-danger' : 'badge-warning'"
                >
                  {{ record.returned ? 'Returned' : isOverdue(record) ? 'Overdue Loan' : 'Active Loan' }}
                </span>
              </td>
              <td class="text-center">
                <button
                  v-if="!record.returned"
                  class="btn btn-sm btn-outline-success font-weight-bold"
                  :disabled="returningId === record.id"
                  @click="handleReturn(record)"
                >
                  <span v-if="returningId === record.id" class="spinner-border spinner-border-sm mr-1"></span>
                  <i v-else class="fas fa-undo mr-1"></i>
                  Return Book
                </button>
                <span v-else class="text-success small font-weight-bold">
                  <i class="fas fa-check-circle mr-1"></i> Completed
                </span>
              </td>
            </tr>
          </tbody>
        </table>
      </div>

      <!-- Card Footer with Pagination -->
      <div class="card-footer bg-white d-flex justify-content-between align-items-center flex-wrap">
        <span class="text-muted small mb-2 mb-sm-0">
          Showing {{ paginatedRecords.length }} of {{ filteredRecords.length }} total records
          (Page {{ currentPage }} of {{ totalPages }})
        </span>

        <ul v-if="totalPages > 1" class="pagination pagination-sm m-0">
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
          <li class="page-item" :class="{ disabled: currentPage === totalPages }">
            <a class="page-link" href="#" @click.prevent="goToPage(currentPage + 1)">&raquo;</a>
          </li>
        </ul>
      </div>
    </div>

    <!-- Checkout Modal -->
    <CheckoutModal
      :show="isModalOpen"
      @close="isModalOpen = false"
      @saved="onCheckoutSaved"
    />
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import checkoutService from '../services/checkoutService'
import CheckoutModal from '../components/CheckoutModal.vue'

const checkoutRecords = ref([])
const loading = ref(false)
const returningId = ref(null)
const errorMessage = ref('')
const successMessage = ref('')

const searchQuery = ref('')
const selectedStatus = ref('')
const currentPage = ref(1)
const pageSize = ref(10)

const isModalOpen = ref(false)

const getTodayString = () => new Date().toISOString().split('T')[0]

const isOverdue = (record) => {
  if (record.returned) return false
  const today = getTodayString()
  return record.due_date < today
}

const fetchCheckouts = async () => {
  loading.value = true
  errorMessage.value = ''
  try {
    const data = await checkoutService.getCheckouts()
    checkoutRecords.value = Array.isArray(data) ? data : data.results || []
  } catch (err) {
    console.error('Failed to fetch checkout records:', err)
    errorMessage.value = 'Failed to load checkout records from server. Please check backend connection.'
  } finally {
    loading.value = false
  }
}

const handleReturn = async (record) => {
  if (!confirm(`Confirm return for "${record.book_title || 'this book'}" checked out by ${record.borrower_name || 'borrower'}?`)) {
    return
  }

  returningId.value = record.id
  errorMessage.value = ''
  successMessage.value = ''

  try {
    const res = await checkoutService.returnBook(record.id)
    // Update local record to returned
    record.returned = true
    successMessage.value = res.detail || `Book "${record.book_title || 'Book'}" has been marked as returned and is now available.`
    // Refresh to synchronize
    await fetchCheckouts()
  } catch (err) {
    console.error('Failed to mark book as returned:', err)
    if (err.response?.data?.detail) {
      errorMessage.value = err.response.data.detail
    } else {
      errorMessage.value = 'Could not process book return. Please try again.'
    }
  } finally {
    returningId.value = null
  }
}

const onCheckoutSaved = async (newRecord) => {
  successMessage.value = `Successfully checked out book to ${newRecord.borrower_name || 'borrower'}.`
  await fetchCheckouts()
}

const filteredRecords = computed(() => {
  return checkoutRecords.value.filter((record) => {
    const query = searchQuery.value.toLowerCase().trim()
    const matchesSearch =
      !query ||
      (record.book_title && record.book_title.toLowerCase().includes(query)) ||
      (record.borrower_name && record.borrower_name.toLowerCase().includes(query))

    let matchesStatus = true
    if (selectedStatus.value === 'ACTIVE') {
      matchesStatus = !record.returned && !isOverdue(record)
    } else if (selectedStatus.value === 'OVERDUE') {
      matchesStatus = isOverdue(record)
    } else if (selectedStatus.value === 'RETURNED') {
      matchesStatus = record.returned === true
    }

    return matchesSearch && matchesStatus
  })
})

const totalItems = computed(() => filteredRecords.value.length)
const totalPages = computed(() => Math.ceil(totalItems.value / pageSize.value) || 1)

const paginatedRecords = computed(() => {
  const start = (currentPage.value - 1) * pageSize.value
  return filteredRecords.value.slice(start, start + pageSize.value)
})

const goToPage = (page) => {
  if (page >= 1 && page <= totalPages.value) {
    currentPage.value = page
  }
}

onMounted(() => {
  fetchCheckouts()
})
</script>

<style scoped>
.table td,
.table th {
  vertical-align: middle;
}
.badge {
  font-size: 85%;
  padding: 0.4em 0.6em;
}
</style>
