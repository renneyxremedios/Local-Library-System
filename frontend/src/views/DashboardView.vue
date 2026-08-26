<template>
  <div class="dashboard-view">
    <!-- Small boxes (Stat box) -->
    <div class="row">
      <div class="col-lg-3 col-6">
        <div class="small-box bg-info">
          <div class="inner">
            <h3>{{ stats.total_books }}</h3>
            <p>Total Books</p>
          </div>
          <div class="icon">
            <i class="fas fa-book"></i>
          </div>
          <router-link to="/books" class="small-box-footer">
            View Inventory <i class="fas fa-arrow-circle-right"></i>
          </router-link>
        </div>
      </div>

      <div class="col-lg-3 col-6">
        <div class="small-box bg-success">
          <div class="inner">
            <h3>{{ stats.active_borrowers }}</h3>
            <p>Active Borrowers</p>
          </div>
          <div class="icon">
            <i class="fas fa-users"></i>
          </div>
          <router-link to="/borrowers" class="small-box-footer">
            Manage Borrowers <i class="fas fa-arrow-circle-right"></i>
          </router-link>
        </div>
      </div>

      <div class="col-lg-3 col-6">
        <div class="small-box bg-warning">
          <div class="inner">
            <h3>{{ stats.checked_out_records }}</h3>
            <p>Checked Out</p>
          </div>
          <div class="icon">
            <i class="fas fa-exchange-alt"></i>
          </div>
          <router-link to="/checkouts" class="small-box-footer">
            Checkout History <i class="fas fa-arrow-circle-right"></i>
          </router-link>
        </div>
      </div>

      <div class="col-lg-3 col-6">
        <div class="small-box bg-danger">
          <div class="inner">
            <h3>{{ stats.overdue_items }}</h3>
            <p>Overdue Records</p>
          </div>
          <div class="icon">
            <i class="fas fa-exclamation-triangle"></i>
          </div>
          <router-link to="/checkouts" class="small-box-footer">
            Review Overdue <i class="fas fa-arrow-circle-right"></i>
          </router-link>
        </div>
      </div>
    </div>

    <!-- Quick Overview Card -->
    <div class="card card-primary card-outline">
      <div class="card-header">
        <h3 class="card-title font-weight-bold">
          <i class="fas fa-chart-line mr-1"></i> Library System Overview
        </h3>
      </div>
      <div class="card-body">
        <p class="text-muted">
          Welcome to the <strong>Local Library Management System</strong>. Use the sidebar to navigate between catalog management, borrower records, checkouts, and system settings.
        </p>
        <div class="row mt-3">
          <div class="col-md-4">
            <div class="info-box bg-light">
              <span class="info-box-icon bg-primary"><i class="fas fa-book-reader"></i></span>
              <div class="info-box-content">
                <span class="info-box-text">Today's Checkouts</span>
                <span class="info-box-number">12 Books</span>
              </div>
            </div>
          </div>
          <div class="col-md-4">
            <div class="info-box bg-light">
              <span class="info-box-icon bg-success"><i class="fas fa-undo"></i></span>
              <div class="info-box-content">
                <span class="info-box-text">Returns Processed</span>
                <span class="info-box-number">8 Books</span>
              </div>
            </div>
          </div>
          <div class="col-md-4">
            <div class="info-box bg-light">
              <span class="info-box-icon bg-info"><i class="fas fa-user-plus"></i></span>
              <div class="info-box-content">
                <span class="info-box-text">New Members</span>
                <span class="info-box-number">3 Borrowers</span>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { onMounted, reactive, ref } from 'vue'
import apiClient from '../services/api'

const stats = reactive({
  total_books: 0,
  active_borrowers: 0,
  checked_out_records: 0,
  overdue_items: 0
})
const loading = ref(true)
const hasError = ref(false)

onMounted(async () => {
  try {
    const response = await apiClient.get('/analytics/')
    Object.assign(stats, response.data)
  } catch {
    hasError.value = true
  } finally {
    loading.value = false
  }
})
</script>
