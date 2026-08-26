<template>
  <div v-if="show" class="modal-backdrop-custom">
    <div class="modal d-block" tabindex="-1" role="dialog">
      <div class="modal-dialog modal-dialog-centered" role="document">
        <div class="modal-content shadow-lg border-0">
          <!-- Modal Header -->
          <div class="modal-header bg-warning text-dark">
            <h5 class="modal-title font-weight-bold">
              <i class="fas fa-cart-plus mr-2"></i>
              New Book Checkout
            </h5>
            <button
              type="button"
              class="close text-dark"
              aria-label="Close"
              :disabled="submitting"
              @click="close"
            >
              <span aria-hidden="true">&times;</span>
            </button>
          </div>

          <!-- Modal Form -->
          <form @submit.prevent="handleSubmit">
            <div class="modal-body py-4">
              <!-- Error Alert -->
              <div
                v-if="errorMessage"
                class="alert alert-danger text-sm py-2 mb-3"
                role="alert"
              >
                <i class="fas fa-exclamation-triangle mr-1"></i>
                {{ errorMessage }}
              </div>

              <!-- Book Selection -->
              <div class="form-group mb-3">
                <label class="font-weight-bold">
                  Select Available Book <span class="text-danger">*</span>
                </label>
                <div class="input-group">
                  <div class="input-group-prepend">
                    <span class="input-group-text"><i class="fas fa-book"></i></span>
                  </div>
                  <select
                    v-model="form.book"
                    class="form-control"
                    required
                    :disabled="submitting || loadingData"
                  >
                    <option value="" disabled>-- Choose an available book --</option>
                    <option
                      v-for="b in availableBooks"
                      :key="b.id"
                      :value="b.id"
                    >
                      {{ b.title }} (by {{ b.author }})
                    </option>
                  </select>
                </div>
                <small v-if="availableBooks.length === 0 && !loadingData" class="form-text text-danger">
                  No available books found in catalog. All books may be checked out.
                </small>
              </div>

              <!-- Borrower Selection -->
              <div class="form-group mb-3">
                <label class="font-weight-bold">
                  Select Borrower <span class="text-danger">*</span>
                </label>
                <div class="input-group">
                  <div class="input-group-prepend">
                    <span class="input-group-text"><i class="fas fa-user"></i></span>
                  </div>
                  <select
                    v-model="form.borrower"
                    class="form-control"
                    required
                    :disabled="submitting || loadingData"
                  >
                    <option value="" disabled>-- Choose a registered borrower --</option>
                    <option
                      v-for="b in borrowers"
                      :key="b.id"
                      :value="b.id"
                    >
                      {{ b.name }} ({{ b.email }})
                    </option>
                  </select>
                </div>
                <small v-if="borrowers.length === 0 && !loadingData" class="form-text text-danger">
                  No registered borrowers found. Please add a borrower first in Borrowers view.
                </small>
              </div>

              <!-- Dates Row -->
              <div class="row">
                <div class="col-md-6">
                  <div class="form-group mb-3">
                    <label class="font-weight-bold">
                      Checkout Date <span class="text-danger">*</span>
                    </label>
                    <input
                      v-model="form.checkout_date"
                      type="date"
                      class="form-control"
                      required
                      :disabled="submitting"
                    />
                  </div>
                </div>
                <div class="col-md-6">
                  <div class="form-group mb-3">
                    <label class="font-weight-bold">
                      Due Date <span class="text-danger">*</span>
                    </label>
                    <input
                      v-model="form.due_date"
                      type="date"
                      class="form-control"
                      required
                      :disabled="submitting"
                    />
                  </div>
                </div>
              </div>
            </div>

            <!-- Modal Footer -->
            <div class="modal-footer bg-light">
              <button
                type="button"
                class="btn btn-default"
                :disabled="submitting"
                @click="close"
              >
                Cancel
              </button>
              <button
                type="submit"
                class="btn btn-warning font-weight-bold"
                :disabled="submitting || loadingData || availableBooks.length === 0 || borrowers.length === 0"
              >
                <span v-if="submitting" class="spinner-border spinner-border-sm mr-1"></span>
                <i v-else class="fas fa-check mr-1"></i>
                Confirm Checkout
              </button>
            </div>
          </form>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive, watch } from 'vue'
import bookService from '../services/bookService'
import borrowerService from '../services/borrowerService'
import checkoutService from '../services/checkoutService'

const props = defineProps({
  show: {
    type: Boolean,
    default: false
  }
})

const emit = defineEmits(['close', 'saved'])

const submitting = ref(false)
const loadingData = ref(false)
const errorMessage = ref('')
const availableBooks = ref([])
const borrowers = ref([])

const getTodayString = () => new Date().toISOString().split('T')[0]
const getDefaultDueDateString = () => {
  const d = new Date()
  d.setDate(d.getDate() + 14)
  return d.toISOString().split('T')[0]
}

const form = reactive({
  book: '',
  borrower: '',
  checkout_date: getTodayString(),
  due_date: getDefaultDueDateString()
})

const loadOptions = async () => {
  loadingData.value = true
  errorMessage.value = ''
  try {
    const [booksRes, borrowersRes] = await Promise.all([
      bookService.getBooks(),
      borrowerService.getBorrowers()
    ])
    const booksList = Array.isArray(booksRes) ? booksRes : booksRes?.results || []
    const borrowersList = Array.isArray(borrowersRes) ? borrowersRes : borrowersRes?.results || []
    availableBooks.value = booksList.filter((b) => b.status === 'AVAILABLE')
    borrowers.value = borrowersList
  } catch (err) {
    console.error('Error loading checkout options:', err)
    errorMessage.value = 'Failed to load available books and borrowers. Please try again.'
  } finally {
    loadingData.value = false
  }
}

watch(
  () => props.show,
  (newVal) => {
    if (newVal) {
      errorMessage.value = ''
      form.book = ''
      form.borrower = ''
      form.checkout_date = getTodayString()
      form.due_date = getDefaultDueDateString()
      loadOptions()
    }
  }
)

const close = () => {
  if (!submitting.value) {
    emit('close')
  }
}

const handleSubmit = async () => {
  if (!form.book || !form.borrower) {
    errorMessage.value = 'Please select both a book and a borrower.'
    return
  }

  if (form.due_date < form.checkout_date) {
    errorMessage.value = 'Due date cannot be earlier than checkout date.'
    return
  }

  submitting.value = true
  errorMessage.value = ''

  try {
    const payload = {
      book: Number(form.book),
      borrower: Number(form.borrower),
      checkout_date: form.checkout_date,
      due_date: form.due_date
    }
    const createdRecord = await checkoutService.createCheckout(payload)
    emit('saved', createdRecord)
    close()
  } catch (err) {
    console.error('Failed to create checkout record:', err)
    if (err.response?.data) {
      if (typeof err.response.data === 'string') {
        errorMessage.value = err.response.data
      } else if (err.response.data.detail) {
        errorMessage.value = err.response.data.detail
      } else if (err.response.data.book) {
        errorMessage.value = Array.isArray(err.response.data.book)
          ? err.response.data.book.join(' ')
          : err.response.data.book
      } else if (err.response.data.due_date) {
        errorMessage.value = Array.isArray(err.response.data.due_date)
          ? err.response.data.due_date.join(' ')
          : err.response.data.due_date
      } else {
        errorMessage.value = JSON.stringify(err.response.data)
      }
    } else {
      errorMessage.value = 'Failed to create checkout record. Please check server connection.'
    }
  } finally {
    submitting.value = false
  }
}
</script>

<style scoped>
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
  position: static;
}
</style>
