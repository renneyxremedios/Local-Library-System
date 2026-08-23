<template>
  <div v-if="show" class="modal-backdrop-custom">
    <div class="modal d-block" tabindex="-1" role="dialog">
      <div class="modal-dialog modal-dialog-centered" role="document">
        <div class="modal-content shadow-lg border-0">
          <!-- Modal Header -->
          <div class="modal-header bg-primary text-white">
            <h5 class="modal-title font-weight-bold">
              <i class="fas mr-2" :class="isEditMode ? 'fa-edit' : 'fa-book-medical'"></i>
              {{ isEditMode ? 'Edit Book' : 'Add New Book' }}
            </h5>
            <button
              type="button"
              class="close text-white"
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

              <!-- Title Field -->
              <div class="form-group mb-3">
                <label class="font-weight-bold">
                  Book Title <span class="text-danger">*</span>
                </label>
                <div class="input-group">
                  <div class="input-group-prepend">
                    <span class="input-group-text"><i class="fas fa-heading"></i></span>
                  </div>
                  <input
                    v-model="form.title"
                    type="text"
                    class="form-control"
                    placeholder="e.g. The Pragmatic Programmer"
                    required
                    :disabled="submitting"
                  />
                </div>
              </div>

              <!-- Author Field -->
              <div class="form-group mb-3">
                <label class="font-weight-bold">
                  Author <span class="text-danger">*</span>
                </label>
                <div class="input-group">
                  <div class="input-group-prepend">
                    <span class="input-group-text"><i class="fas fa-user-edit"></i></span>
                  </div>
                  <input
                    v-model="form.author"
                    type="text"
                    class="form-control"
                    placeholder="e.g. Andrew Hunt & David Thomas"
                    required
                    :disabled="submitting"
                  />
                </div>
              </div>

              <!-- ISBN Field -->
              <div class="form-group mb-3">
                <label class="font-weight-bold">
                  ISBN <span class="text-danger">*</span>
                </label>
                <div class="input-group">
                  <div class="input-group-prepend">
                    <span class="input-group-text"><i class="fas fa-barcode"></i></span>
                  </div>
                  <input
                    v-model="form.isbn"
                    type="text"
                    class="form-control"
                    placeholder="e.g. 978-0-201-61622-4"
                    required
                    :disabled="submitting"
                  />
                </div>
                <small class="form-text text-muted">
                  Standard 10 or 13-digit ISBN (hyphens allowed, max 20 chars).
                </small>
              </div>

              <!-- Status Field -->
              <div class="form-group mb-0">
                <label class="font-weight-bold">
                  Inventory Status <span class="text-danger">*</span>
                </label>
                <div class="input-group">
                  <div class="input-group-prepend">
                    <span class="input-group-text"><i class="fas fa-tags"></i></span>
                  </div>
                  <select
                    v-model="form.status"
                    class="form-control"
                    required
                    :disabled="submitting"
                  >
                    <option value="AVAILABLE">Available</option>
                    <option value="CHECKED_OUT">Checked Out</option>
                    <option value="MAINTENANCE">In Maintenance</option>
                    <option value="LOST">Lost</option>
                  </select>
                </div>
              </div>
            </div>

            <!-- Modal Footer -->
            <div class="modal-footer bg-light">
              <button
                type="button"
                class="btn btn-secondary"
                :disabled="submitting"
                @click="close"
              >
                Cancel
              </button>
              <button
                type="submit"
                class="btn btn-primary font-weight-bold px-4"
                :disabled="submitting"
              >
                <span
                  v-if="submitting"
                  class="spinner-border spinner-border-sm mr-1"
                ></span>
                {{ isEditMode ? 'Save Changes' : 'Create Book' }}
              </button>
            </div>
          </form>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, watch } from 'vue'
import bookService from '../services/bookService'

const props = defineProps({
  show: {
    type: Boolean,
    default: false
  },
  book: {
    type: Object,
    default: null
  }
})

const emit = defineEmits(['close', 'saved'])

const form = ref({
  title: '',
  author: '',
  isbn: '',
  status: 'AVAILABLE'
})

const submitting = ref(false)
const errorMessage = ref('')

const isEditMode = computed(() => !!props.book && !!props.book.id)

// Define functions before any watchers/lifecycle hooks
function resetForm() {
  form.value = {
    title: '',
    author: '',
    isbn: '',
    status: 'AVAILABLE'
  }
  errorMessage.value = ''
}

function close() {
  if (!submitting.value) {
    emit('close')
  }
}

async function handleSubmit() {
  submitting.value = true
  errorMessage.value = ''

  try {
    let savedRecord
    if (isEditMode.value) {
      savedRecord = await bookService.updateBook(props.book.id, form.value)
    } else {
      savedRecord = await bookService.createBook(form.value)
    }

    emit('saved', {
      isEdit: isEditMode.value,
      book: savedRecord
    })
    close()
  } catch (error) {
    console.error('Failed to save book:', error)
    if (error.response?.data) {
      const errors = error.response.data
      const firstError = Object.entries(errors)
        .map(([k, v]) => `${k}: ${Array.isArray(v) ? v.join(' ') : v}`)
        .join(' | ')
      errorMessage.value = firstError || 'Failed to save book.'
    } else {
      errorMessage.value = 'Failed to connect to API server.'
    }
  } finally {
    submitting.value = false
  }
}

// Watchers placed after all function definitions
watch(
  () => props.book,
  (newVal) => {
    if (newVal) {
      form.value = {
        title: newVal.title || '',
        author: newVal.author || '',
        isbn: newVal.isbn || '',
        status: newVal.status || 'AVAILABLE'
      }
    } else {
      resetForm()
    }
  },
  { immediate: true }
)

watch(
  () => props.show,
  (show) => {
    if (show && !props.book) {
      resetForm()
    }
    errorMessage.value = ''
  }
)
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
  overflow-y: auto;
}
</style>
