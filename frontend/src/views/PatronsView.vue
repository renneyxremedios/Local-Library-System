<template>
  <div class="patrons-view">
    <div class="card card-success card-outline shadow-sm">
      <div class="card-header">
        <h3 class="card-title font-weight-bold">
          <i class="fas fa-users mr-2 text-success"></i> Registered Patrons
        </h3>
        <div class="card-tools">
          <button type="button" class="btn btn-success btn-sm" @click="addPatron">
            <i class="fas fa-user-plus mr-1"></i> Add New Patron
          </button>
        </div>
      </div>

      <div class="card-body table-responsive p-0">
        <table class="table table-hover table-striped text-nowrap align-middle mb-0">
          <thead class="thead-light">
            <tr>
              <th style="width: 60px">#</th>
              <th>Full Name</th>
              <th>Email Address</th>
              <th>Membership Date</th>
              <th>Active Loans</th>
              <th style="width: 140px" class="text-center">Actions</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="(patron, index) in patrons" :key="patron.id">
              <td>{{ index + 1 }}</td>
              <td><span class="font-weight-bold">{{ patron.name }}</span></td>
              <td>{{ patron.email }}</td>
              <td>{{ patron.membershipDate }}</td>
              <td>
                <span class="badge badge-info">{{ patron.activeLoans }} Loans</span>
              </td>
              <td class="text-center">
                <div class="btn-group btn-group-sm">
                  <button class="btn btn-info" title="View Profile"><i class="fas fa-eye"></i></button>
                  <button class="btn btn-warning" title="Edit Patron"><i class="fas fa-pencil-alt"></i></button>
                  <button class="btn btn-danger" title="Delete Patron"><i class="fas fa-trash"></i></button>
                </div>
              </td>
            </tr>
          </tbody>
        </table>
      </div>

      <div class="card-footer bg-white text-muted small">
        Showing {{ patrons.length }} registered patrons
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'

const patrons = ref([
  { id: 1, name: 'Alice Johnson', email: 'alice.johnson@example.com', membershipDate: '2025-01-15', activeLoans: 2 },
  { id: 2, name: 'Bob Smith', email: 'bob.smith@example.com', membershipDate: '2025-03-22', activeLoans: 0 },
  { id: 3, name: 'Carol Danvers', email: 'carol.d@example.com', membershipDate: '2026-02-10', activeLoans: 1 }
])

const addPatron = () => {
  alert('Open Add Patron modal / form')
}
</script>
