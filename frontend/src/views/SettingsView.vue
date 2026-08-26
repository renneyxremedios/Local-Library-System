<template>
  <div class="settings-view">
    <div class="card card-secondary card-outline shadow-sm">
      <div class="card-header">
        <h3 class="card-title font-weight-bold">
          <i class="fas fa-cog mr-2"></i> System & Library Preferences
        </h3>
      </div>
      <div class="card-body">
        <form @submit.prevent="saveSettings">
          <div class="form-group">
            <label>Library Name</label>
            <input v-model="settings.libraryName" type="text" class="form-control" />
          </div>

          <div class="form-group">
            <label>Default Loan Duration (Days)</label>
            <input v-model.number="settings.defaultLoanDays" type="number" class="form-control" />
          </div>

          <div class="form-group">
            <label>Max Books Per Borrower</label>
            <input v-model.number="settings.maxBooksPerBorrower" type="number" class="form-control" />
          </div>

          <div class="form-group">
            <label>API Endpoint Base URL</label>
            <input v-model="settings.apiBaseUrl" type="text" class="form-control" readonly />
          </div>

          <button type="submit" class="btn btn-primary">
            <i class="fas fa-save mr-1"></i> Save Settings
          </button>
        </form>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'

const settings = ref({
  libraryName: 'Community Local Library',
  defaultLoanDays: 14,
  maxBooksPerBorrower: 5,
  apiBaseUrl: 'http://localhost:8000/api/'
})

const saveSettings = () => {
  alert('Settings saved successfully!')
}
</script>
