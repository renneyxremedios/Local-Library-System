<template>
  <div class="book-list-page">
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
    <div class="card card-primary card-outline shadow-sm">
      <!-- Card Header -->
      <div class="card-header">
        <h3 class="card-title font-weight-bold">
          <i class="fas fa-book mr-2 text-primary"></i> Books Inventory
        </h3>

        <div class="card-tools">
          <button
            type="button"
            class="btn btn-primary btn-sm font-weight-bold"
            @click="openAddModal"
          >
            <i class="fas fa-plus mr-1"></i> Add New Book
          </button>
        </div>
      </div>

      <!-- Card Filter Bar -->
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
                placeholder="Search by Title, Author, or ISBN..."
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
                <option value="">All Statuses</option>
                <option value="AVAILABLE">Available</option>
                <option value="CHECKED_OUT">Checked Out</option>
                <option value="MAINTENANCE">In Maintenance</option>
                <option value="LOST">Lost</option>
              </select>
            </div>
          </div>

          <div class="col-md-2 col-sm-4 text-right">
            <button
              class="btn btn-outline-secondary btn-block"
              title="Refresh table from API"
              :disabled="loading"
              @click="fetchBooks"
            >
              <i class="fas fa-sync-alt" :class="{ 'fa-spin': loading }"></i> Refresh
            </button>
          </div>
        </div>
      </div>

      <!-- Card Body: Table -->
      <div class="card-body table-responsive p-0">
        <table class="table table-hover table-striped text-nowrap align-middle mb-0">
          <thead class="thead-light">
            <tr>
              <th style="width: 60px">#</th>
              <th>Book Title</th>
              <th>Author</th>
              <th>ISBN</th>
              <th style="width: 140px" class="text-center">Status</th>
              <th style="width: 160px" class="text-center">Actions</th>
            </tr>
          </thead>
          <tbody>
            <!-- Loading State -->
            <tr v-if="loading">
              <td colspan="6" class="text-center py-5">
                <div class="spinner-border text-primary" role="status">
                  <span class="sr-only">Loading books...</span>
                </div>
                <p class="text-muted mt-2 mb-0">Fetching books from Django REST API...</p>
              </td>
            </tr>

            <!-- Empty State -->
            <tr v-else-if="paginatedBooks.length === 0">
              <td colspan="6" class="text-center py-5 text-muted">
                <i class="fas fa-book-open fa-3x mb-3 text-secondary"></i>
                <h5>No Books Found</h5>
                <p class="mb-0">
                  {{ searchQuery || selectedStatus ? 'No books match your filter criteria.' : 'The book inventory is currently empty.' }}
                </p>
              </td>
            </tr>

            <!-- Table Rows -->
            <tr v-for="(book, index) in paginatedBooks" :key="book.id || index">
              <td class="font-weight-bold text-muted">
                {{ (currentPage - 1) * pageSize + index + 1 }}
              </td>
              <td>
                <span class="font-weight-bold text-dark">{{ book.title }}</span>
              </td>
              <td>{{ book.author }}</td>
              <td>
                <code>{{ book.isbn }}</code>
              </td>
              <td class="text-center">
                <span class="badge" :class="getStatusBadgeClass(book.status)">
                  {{ formatStatus(book.status) }}
                </span>
              </td>
              <td class="text-center">
                <div class="btn-group btn-group-sm">
                  <button
                    class="btn btn-warning"
                    title="Edit Book"
                    @click="openEditModal(book)"
                  >
                    <i class="fas fa-pencil-alt"></i>
                  </button>
                  <button
                    class="btn btn-danger"
                    title="Delete Book"
                    :disabled="deletingId === book.id"
                    @click="confirmDeleteBook(book)"
                  >
                    <i
                      class="fas"
                      :class="deletingId === book.id ? 'fa-spinner fa-spin' : 'fa-trash'"
                    ></i>
                  </button>
                </div>
              </td>
            </tr>
          </tbody>
        </table>
      </div>

      <!-- Card Footer: Pagination -->
      <div class="card-footer clearfix bg-white">
        <div class="row align-items-center">
          <div class="col-sm-12 col-md-5 mb-2 mb-md-0">
            <span class="text-muted small">
              Showing
              <b>{{ totalItems === 0 ? 0 : (currentPage - 1) * pageSize + 1 }}</b>
              to
              <b>{{ Math.min(currentPage * pageSize, totalItems) }}</b>
              of <b>{{ totalItems }}</b> books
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

    <!-- Add/Edit Book Modal Component -->
    <AddBookModal
      :show="showBookModal"
      :book="selectedBook"
      @close="closeBookModal"
      @saved="handleBookSaved"
    />
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import bookService from '../services/bookService'
import AddBookModal from '../components/AddBookModal.vue'

const books = ref([])
const loading = ref(false)
const deletingId = ref(null)
const searchQuery = ref('')
const selectedStatus = ref('')
const errorMessage = ref('')
const successMessage = ref('')
const currentPage = ref(1)
const pageSize = ref(10)

// Modal State
const showBookModal = ref(false)
const selectedBook = ref(null)

const openAddModal = () => {
  selectedBook.value = null
  showBookModal.value = true
}

const openEditModal = (book) => {
  selectedBook.value = { ...book }
  showBookModal.value = true
}

const closeBookModal = () => {
  showBookModal.value = false
  selectedBook.value = null
}

const handleBookSaved = ({ isEdit, book }) => {
  if (isEdit) {
    const idx = books.value.findIndex((b) => b.id === book.id)
    if (idx !== -1) {
      books.value[idx] = book
    }
    successMessage.value = `Updated book "${book.title}" successfully!`
  } else {
    books.value.unshift(book)
    successMessage.value = `Added new book "${book.title}" to catalog!`
  }
}

const fetchBooks = async () => {
  loading.value = true
  errorMessage.value = ''
  try {
    const data = await bookService.getBooks()
    books.value = Array.isArray(data) ? data : data.results || []
  } catch (error) {
    console.error('Error loading books:', error)
    errorMessage.value =
      'Could not reach Django API at http://localhost:8000/api/books/. Ensure the Django backend is running.'
  } finally {
    loading.value = false
  }
}

const filteredBooks = computed(() => {
  return books.value.filter((book) => {
    const query = searchQuery.value.toLowerCase().trim()
    const matchesSearch =
      !query ||
      book.title?.toLowerCase().includes(query) ||
      book.author?.toLowerCase().includes(query) ||
      book.isbn?.includes(query)

    const matchesStatus =
      !selectedStatus.value || book.status === selectedStatus.value

    return matchesSearch && matchesStatus
  })
})

const totalItems = computed(() => filteredBooks.value.length)
const totalPages = computed(() => Math.ceil(totalItems.value / pageSize.value) || 1)

const paginatedBooks = computed(() => {
  const start = (currentPage.value - 1) * pageSize.value
  return filteredBooks.value.slice(start, start + pageSize.value)
})

const goToPage = (page) => {
  if (page >= 1 && page <= totalPages.value) {
    currentPage.value = page
  }
}

const getStatusBadgeClass = (status) => {
  switch (status) {
    case 'AVAILABLE':
      return 'badge-success'
    case 'CHECKED_OUT':
      return 'badge-warning'
    case 'MAINTENANCE':
      return 'badge-secondary'
    case 'LOST':
      return 'badge-danger'
    default:
      return 'badge-info'
  }
}

const formatStatus = (status) => {
  switch (status) {
    case 'AVAILABLE':
      return 'Available'
    case 'CHECKED_OUT':
      return 'Checked Out'
    case 'MAINTENANCE':
      return 'Maintenance'
    case 'LOST':
      return 'Lost'
    default:
      return status || 'Unknown'
  }
}

const confirmDeleteBook = async (book) => {
  if (!confirm(`Are you sure you want to delete "${book.title}"?`)) return
  deletingId.value = book.id
  errorMessage.value = ''
  successMessage.value = ''
  try {
    await bookService.deleteBook(book.id)
    books.value = books.value.filter((b) => b.id !== book.id)
    successMessage.value = `Successfully deleted "${book.title}".`
  } catch (error) {
    console.error('Delete error:', error)
    if (error.response?.status === 400 || error.response?.data) {
      errorMessage.value = error.response.data?.detail || `Cannot delete "${book.title}". It might be referenced in checkout history.`
    } else {
      errorMessage.value = `Failed to delete "${book.title}".`
    }
  } finally {
    deletingId.value = null
  }
}

onMounted(() => {
  fetchBooks()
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
