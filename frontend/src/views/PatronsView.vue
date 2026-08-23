<template>
  <div class="patrons-view">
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
    <div class="card card-success card-outline shadow-sm">
      <!-- Card Header -->
      <div class="card-header">
        <h3 class="card-title font-weight-bold">
          <i class="fas fa-users mr-2 text-success"></i> Registered Patrons
        </h3>

        <div class="card-tools">
          <button
            type="button"
            class="btn btn-success btn-sm font-weight-bold"
            @click="openAddModal"
          >
            <i class="fas fa-user-plus mr-1"></i> Add New Patron
          </button>
        </div>
      </div>

      <!-- Filter Bar -->
      <div class="card-body border-bottom bg-light py-2">
        <div class="row align-items-center">
          <div class="col-md-10 col-sm-8 mb-2 mb-md-0">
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
                placeholder="Search patrons by Name or Email..."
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

          <div class="col-md-2 col-sm-4 text-right">
            <button
              class="btn btn-outline-secondary btn-block"
              title="Refresh table from API"
              :disabled="loading"
              @click="fetchPatrons"
            >
              <i class="fas fa-sync-alt" :class="{ 'fa-spin': loading }"></i> Refresh
            </button>
          </div>
        </div>
      </div>

      <!-- Table Body -->
      <div class="card-body table-responsive p-0">
        <table class="table table-hover table-striped text-nowrap align-middle mb-0">
          <thead class="thead-light">
            <tr>
              <th style="width: 60px">#</th>
              <th>Full Name</th>
              <th>Email Address</th>
              <th>Membership Date</th>
              <th style="width: 140px" class="text-center">Actions</th>
            </tr>
          </thead>
          <tbody>
            <!-- Loading State -->
            <tr v-if="loading">
              <td colspan="5" class="text-center py-5">
                <div class="spinner-border text-success" role="status">
                  <span class="sr-only">Loading patrons...</span>
                </div>
                <p class="text-muted mt-2 mb-0">Fetching patrons from Django REST API...</p>
              </td>
            </tr>

            <!-- Empty State -->
            <tr v-else-if="paginatedPatrons.length === 0">
              <td colspan="5" class="text-center py-5 text-muted">
                <i class="fas fa-user-friends fa-3x mb-3 text-secondary"></i>
                <h5>No Patrons Found</h5>
                <p class="mb-0">
                  {{ searchQuery ? 'No patrons match your search term.' : 'There are no registered patrons in the system yet.' }}
                </p>
              </td>
            </tr>

            <!-- Table Rows -->
            <tr v-for="(patron, index) in paginatedPatrons" :key="patron.id || index">
              <td class="font-weight-bold text-muted">
                {{ (currentPage - 1) * pageSize + index + 1 }}
              </td>
              <td>
                <span class="font-weight-bold text-dark">{{ patron.name }}</span>
              </td>
              <td>
                <a :href="`mailto:${patron.email}`" class="text-primary text-decoration-none">
                  {{ patron.email }}
                </a>
              </td>
              <td>
                <span class="text-muted">
                  <i class="far fa-calendar-alt mr-1"></i> {{ patron.membership_date }}
                </span>
              </td>
              <td class="text-center">
                <div class="btn-group btn-group-sm">
                  <button
                    class="btn btn-warning"
                    title="Edit Patron"
                    @click="openEditModal(patron)"
                  >
                    <i class="fas fa-pencil-alt"></i>
                  </button>
                  <button
                    class="btn btn-danger"
                    title="Delete Patron"
                    :disabled="deletingId === patron.id"
                    @click="confirmDeletePatron(patron)"
                  >
                    <i
                      class="fas"
                      :class="deletingId === patron.id ? 'fa-spinner fa-spin' : 'fa-trash'"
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
              of <b>{{ totalItems }}</b> patrons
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

    <!-- Add/Edit Patron Modal Component -->
    <PatronModal
      :show="showPatronModal"
      :patron="selectedPatron"
      @close="closePatronModal"
      @saved="handlePatronSaved"
    />
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import patronService from '../services/patronService'
import PatronModal from '../components/PatronModal.vue'

const patrons = ref([])
const loading = ref(false)
const deletingId = ref(null)
const searchQuery = ref('')
const errorMessage = ref('')
const successMessage = ref('')
const currentPage = ref(1)
const pageSize = ref(10)

// Modal State
const showPatronModal = ref(false)
const selectedPatron = ref(null)

const openAddModal = () => {
  selectedPatron.value = null
  showPatronModal.value = true
}

const openEditModal = (patron) => {
  selectedPatron.value = { ...patron }
  showPatronModal.value = true
}

const closePatronModal = () => {
  showPatronModal.value = false
  selectedPatron.value = null
}

const handlePatronSaved = ({ isEdit, patron }) => {
  if (isEdit) {
    const idx = patrons.value.findIndex((p) => p.id === patron.id)
    if (idx !== -1) {
      patrons.value[idx] = patron
    }
    successMessage.value = `Updated patron "${patron.name}" successfully!`
  } else {
    patrons.value.unshift(patron)
    successMessage.value = `Registered new patron "${patron.name}"!`
  }
}

const fetchPatrons = async () => {
  loading.value = true
  errorMessage.value = ''
  try {
    const data = await patronService.getPatrons()
    patrons.value = Array.isArray(data) ? data : data.results || []
  } catch (error) {
    console.error('Error fetching patrons:', error)
    errorMessage.value =
      'Could not reach Django API at http://localhost:8000/api/patrons/. Ensure the Django backend is running.'
  } finally {
    loading.value = false
  }
}

const filteredPatrons = computed(() => {
  const query = searchQuery.value.toLowerCase().trim()
  if (!query) return patrons.value

  return patrons.value.filter((p) => {
    return (
      p.name?.toLowerCase().includes(query) ||
      p.email?.toLowerCase().includes(query)
    )
  })
})

const totalItems = computed(() => filteredPatrons.value.length)
const totalPages = computed(() => Math.ceil(totalItems.value / pageSize.value) || 1)

const paginatedPatrons = computed(() => {
  const start = (currentPage.value - 1) * pageSize.value
  return filteredPatrons.value.slice(start, start + pageSize.value)
})

const goToPage = (page) => {
  if (page >= 1 && page <= totalPages.value) {
    currentPage.value = page
  }
}

const confirmDeletePatron = async (patron) => {
  if (!confirm(`Are you sure you want to delete patron "${patron.name}"?`)) return
  deletingId.value = patron.id
  errorMessage.value = ''
  successMessage.value = ''

  try {
    await patronService.deletePatron(patron.id)
    patrons.value = patrons.value.filter((p) => p.id !== patron.id)
    successMessage.value = `Successfully removed patron "${patron.name}".`
  } catch (error) {
    console.error('Failed to delete patron:', error)
    if (error.response?.status === 400 || error.response?.data) {
      errorMessage.value = error.response.data?.detail || `Cannot delete patron "${patron.name}". They might have checkout history.`
    } else {
      errorMessage.value = `Failed to delete patron "${patron.name}".`
    }
  } finally {
    deletingId.value = null
  }
}

onMounted(() => {
  fetchPatrons()
})
</script>

<style scoped>
.table td,
.table th {
  vertical-align: middle;
}
</style>
