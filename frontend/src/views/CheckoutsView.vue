<template>
  <div class="checkouts-view">
    <div class="card card-warning card-outline shadow-sm">
      <div class="card-header">
        <h3 class="card-title font-weight-bold">
          <i class="fas fa-exchange-alt mr-2 text-warning"></i> Checkout & Return Records
        </h3>
        <div class="card-tools">
          <button type="button" class="btn btn-warning btn-sm" @click="newCheckout">
            <i class="fas fa-plus mr-1"></i> New Book Checkout
          </button>
        </div>
      </div>

      <div class="card-body table-responsive p-0">
        <table class="table table-hover table-striped text-nowrap align-middle mb-0">
          <thead class="thead-light">
            <tr>
              <th style="width: 60px">#</th>
              <th>Book Title</th>
              <th>Patron Name</th>
              <th>Checkout Date</th>
              <th>Due Date</th>
              <th class="text-center">Status</th>
              <th style="width: 140px" class="text-center">Actions</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="(record, index) in checkoutRecords" :key="record.id">
              <td>{{ index + 1 }}</td>
              <td><span class="font-weight-bold">{{ record.bookTitle }}</span></td>
              <td>{{ record.patronName }}</td>
              <td>{{ record.checkoutDate }}</td>
              <td>
                <span :class="{'text-danger font-weight-bold': isOverdue(record)}">
                  {{ record.dueDate }}
                </span>
              </td>
              <td class="text-center">
                <span class="badge" :class="record.returned ? 'badge-success' : 'badge-warning'">
                  {{ record.returned ? 'Returned' : 'Active Loan' }}
                </span>
              </td>
              <td class="text-center">
                <button
                  v-if="!record.returned"
                  class="btn btn-sm btn-outline-success"
                  @click="markReturned(record)"
                >
                  <i class="fas fa-undo mr-1"></i> Return Book
                </button>
                <span v-else class="text-muted small">
                  <i class="fas fa-check-circle text-success"></i> Completed
                </span>
              </td>
            </tr>
          </tbody>
        </table>
      </div>

      <div class="card-footer bg-white text-muted small">
        Showing {{ checkoutRecords.length }} checkout transactions
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'

const checkoutRecords = ref([
  { id: 1, bookTitle: 'Clean Code', patronName: 'Alice Johnson', checkoutDate: '2026-08-10', dueDate: '2026-08-24', returned: false },
  { id: 2, bookTitle: 'The Pragmatic Programmer', patronName: 'Bob Smith', checkoutDate: '2026-08-01', dueDate: '2026-08-15', returned: false },
  { id: 3, bookTitle: 'Design Patterns', patronName: 'Carol Danvers', checkoutDate: '2026-07-20', dueDate: '2026-08-03', returned: true }
])

const isOverdue = (record) => {
  if (record.returned) return false
  return new Date(record.dueDate) < new Date()
}

const newCheckout = () => {
  alert('Open New Checkout modal / form')
}

const markReturned = (record) => {
  record.returned = true
  alert(`Book "${record.bookTitle}" marked as returned!`)
}
</script>
