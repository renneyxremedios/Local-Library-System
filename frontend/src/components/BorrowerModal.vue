<template>
  <div v-if="show" class="modal-backdrop-custom">
    <div class="modal d-block" tabindex="-1" role="dialog">
      <div class="modal-dialog modal-dialog-centered" role="document">
        <div class="modal-content shadow-lg border-0">
          <!-- Modal Header -->
          <div class="modal-header bg-success text-white">
            <h5 class="modal-title font-weight-bold">
              <i class="fas mr-2" :class="isEditMode ? 'fa-user-edit' : 'fa-user-plus'"></i>
              {{ isEditMode ? 'Edit Borrower' : 'Register New Borrower' }}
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

              <!-- Name Field -->
              <div class="form-group mb-3">
                <label class="font-weight-bold">
                  Borrower Full Name <span class="text-danger">*</span>
                </label>
                <div class="input-group">
                  <div class="input-group-prepend">
                    <span class="input-group-text"><i class="fas fa-user"></i></span>
                  </div>
                  <input
                    v-model="form.name"
                    type="text"
                    class="form-control"
                    placeholder="e.g. Eleanor Vance"
                    required
                    :disabled="submitting"
                  />
                </div>
              </div>

              <!-- Email Field -->
              <div class="form-group mb-3">
                <label class="font-weight-bold">
                  Email Address <span class="text-danger">*</span>
                </label>
                <div class="input-group">
                  <div class="input-group-prepend">
                    <span class="input-group-text"><i class="fas fa-envelope"></i></span>
                  </div>
                  <input
                    v-model="form.email"
                    type="email"
                    class="form-control"
                    placeholder="e.g. eleanor.vance@example.com"
                    required
                    :disabled="submitting"
                  />
                </div>
                <small class="form-text text-muted">
                  Used for account identification and checkout notifications.
                </small>
              </div>

              <!-- Membership Date Field -->
              <div class="form-group mb-0">
                <label class="font-weight-bold">
                  Membership Date <span class="text-danger">*</span>
                </label>
                <div class="input-group">
                  <div class="input-group-prepend">
                    <span class="input-group-text"><i class="fas fa-calendar-alt"></i></span>
                  </div>
                  <input
                    v-model="form.membership_date"
                    type="date"
                    class="form-control"
                    required
                    :disabled="submitting"
                  />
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
                class="btn btn-success font-weight-bold px-4"
                :disabled="submitting"
              >
                <span
                  v-if="submitting"
                  class="spinner-border spinner-border-sm mr-1"
                ></span>
                {{ isEditMode ? 'Update Borrower' : 'Register Borrower' }}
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
import borrowerService from '../services/borrowerService'

const props = defineProps({
  show: {
    type: Boolean,
    default: false
  },
  borrower: {
    type: Object,
    default: null
  }
})

const emit = defineEmits(['close', 'saved'])

const getTodayDateString = () => new Date().toISOString().split('T')[0]

const form = ref({
  name: '',
  email: '',
  membership_date: getTodayDateString()
})

const submitting = ref(false)
const errorMessage = ref('')

const isEditMode = computed(() => !!props.borrower && !!props.borrower.id)

// Define functions before any watchers/lifecycle hooks
function resetForm() {
  form.value = {
    name: '',
    email: '',
    membership_date: getTodayDateString()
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
      savedRecord = await borrowerService.updateBorrower(props.borrower.id, form.value)
    } else {
      savedRecord = await borrowerService.createBorrower(form.value)
    }

    emit('saved', {
      isEdit: isEditMode.value,
      borrower: savedRecord
    })
    close()
  } catch (error) {
    console.error('Failed to save borrower:', error)
    if (error.response?.data) {
      const errors = error.response.data
      const firstError = Object.entries(errors)
        .map(([k, v]) => `${k}: ${Array.isArray(v) ? v.join(' ') : v}`)
        .join(' | ')
      errorMessage.value = firstError || 'Failed to save borrower.'
    } else {
      errorMessage.value = 'Failed to connect to API server.'
    }
  } finally {
    submitting.value = false
  }
}

// Watchers placed after function definitions
watch(
  () => props.borrower,
  (newVal) => {
    if (newVal) {
      form.value = {
        name: newVal.name || '',
        email: newVal.email || '',
        membership_date: newVal.membership_date || getTodayDateString()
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
    if (show && !props.borrower) {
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
