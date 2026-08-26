<template>
  <div class="wrapper">
    <!-- Top Navbar -->
    <nav class="main-header navbar navbar-expand navbar-white navbar-light border-bottom">
      <!-- Left navbar links -->
      <ul class="navbar-nav">
        <li class="nav-item">
          <a class="nav-link" data-widget="pushmenu" href="#" role="button">
            <i class="fas fa-bars"></i>
          </a>
        </li>
        <li class="nav-item d-none d-sm-inline-block">
          <router-link to="/dashboard" class="nav-link">Dashboard</router-link>
        </li>
        <li class="nav-item d-none d-sm-inline-block">
          <router-link to="/books" class="nav-link">Books</router-link>
        </li>
        <li class="nav-item d-none d-sm-inline-block">
          <router-link to="/borrowers" class="nav-link">Borrowers</router-link>
        </li>
        <li class="nav-item d-none d-sm-inline-block">
          <router-link to="/checkouts" class="nav-link">Checkouts</router-link>
        </li>
        <li class="nav-item d-none d-sm-inline-block">
          <router-link to="/student-info" class="nav-link">Student Information</router-link>
        </li>
        <li class="nav-item d-none d-sm-inline-block">
          <router-link to="/student-portal" class="nav-link text-primary font-weight-bold">
            <i class="fas fa-user-graduate mr-1"></i> Student Portal
          </router-link>
        </li>
      </ul>

      <!-- Right navbar links -->
      <ul class="navbar-nav ml-auto align-items-center">
        <!-- Notifications Dropdown -->
        <li class="nav-item dropdown mr-2">
          <a class="nav-link" data-toggle="dropdown" href="#">
            <i class="far fa-bell"></i>
            <span
              v-if="notificationCount > 0"
              class="badge badge-danger navbar-badge font-weight-bold"
            >
              {{ notificationCount }}
            </span>
            <span
              v-else
              class="badge badge-secondary navbar-badge"
            >
              0
            </span>
          </a>
          <div class="dropdown-menu dropdown-menu-lg dropdown-menu-right shadow">
            <span class="dropdown-item dropdown-header font-weight-bold">
              {{ notificationCount > 0 ? `${notificationCount} Urgent Alert${notificationCount > 1 ? 's' : ''}` : 'System Notifications' }}
            </span>
            <div class="dropdown-divider"></div>

            <!-- Overdue Books Alert -->
            <router-link
              v-if="analyticsData.overdue_items > 0"
              to="/checkouts"
              class="dropdown-item bg-light text-danger"
            >
              <i class="fas fa-exclamation-triangle mr-2 text-danger"></i>
              <strong>{{ analyticsData.overdue_items }}</strong> Overdue Book{{ analyticsData.overdue_items > 1 ? 's' : '' }}
              <span class="float-right text-muted text-xs">Action Required</span>
            </router-link>
            <div v-if="analyticsData.overdue_items > 0" class="dropdown-divider"></div>

            <!-- Active Loans Notice -->
            <router-link to="/checkouts" class="dropdown-item">
              <i class="fas fa-book-reader mr-2 text-warning"></i>
              <strong>{{ analyticsData.checked_out_records }}</strong> Active Loan{{ analyticsData.checked_out_records !== 1 ? 's' : '' }}
            </router-link>
            <div class="dropdown-divider"></div>

            <!-- Total Catalog Notice -->
            <router-link to="/books" class="dropdown-item">
              <i class="fas fa-book mr-2 text-primary"></i>
              <strong>{{ analyticsData.total_books }}</strong> Books Cataloged
            </router-link>

            <div class="dropdown-divider"></div>
            <router-link to="/checkouts" class="dropdown-item dropdown-footer text-center font-weight-bold">
              View All Checkouts <i class="fas fa-arrow-circle-right ml-1"></i>
            </router-link>
          </div>
        </li>

        <!-- User Profile Dropdown -->
        <li class="nav-item dropdown user-menu mr-2">
          <a href="#" class="nav-link dropdown-toggle" data-toggle="dropdown">
            <img
              src="https://adminlte.io/themes/v3/dist/img/user2-160x160.jpg"
              class="user-image img-circle elevation-2"
              alt="Librarian Avatar"
            />
            <span class="d-none d-md-inline ml-1 font-weight-bold">{{ currentUser.name }}</span>
          </a>
          <ul class="dropdown-menu dropdown-menu-lg dropdown-menu-right shadow">
            <li class="user-header bg-primary">
              <img
                src="https://adminlte.io/themes/v3/dist/img/user2-160x160.jpg"
                class="img-circle elevation-2"
                alt="User Image"
              />
              <p>
                {{ currentUser.name }}
                <small>{{ currentUser.role }} (@{{ currentUser.username }})</small>
              </p>
            </li>
            <li class="user-footer d-flex justify-content-between bg-light">
              <router-link to="/settings" class="btn btn-default btn-flat">
                <i class="fas fa-cog mr-1"></i> Settings
              </router-link>
              <button
                type="button"
                class="btn btn-danger btn-flat font-weight-bold"
                @click="handleLogout"
              >
                <i class="fas fa-sign-out-alt mr-1"></i> Logout
              </button>
            </li>
          </ul>
        </li>

        <!-- Direct Quick Logout Navbar Button -->
        <li class="nav-item">
          <button
            type="button"
            class="btn btn-outline-danger btn-sm font-weight-bold ml-1"
            title="Sign out of library system"
            @click="handleLogout"
          >
            <i class="fas fa-sign-out-alt mr-1"></i> Logout
          </button>
        </li>
      </ul>
    </nav>

    <!-- Main Sidebar Container -->
    <aside class="main-sidebar sidebar-dark-primary elevation-4">
      <!-- Brand Logo -->
      <router-link to="/dashboard" class="brand-link d-flex align-items-center">
        <i class="fas fa-book-open ml-3 mr-2 fa-lg text-info"></i>
        <span class="brand-text font-weight-bold">Library Manager</span>
      </router-link>

      <!-- Sidebar -->
      <div class="sidebar">
        <!-- Sidebar user panel -->
        <div class="user-panel mt-3 pb-3 mb-3 d-flex align-items-center">
          <div class="image">
            <img
              src="https://adminlte.io/themes/v3/dist/img/user2-160x160.jpg"
              class="img-circle elevation-2"
              alt="User Image"
            />
          </div>
          <div class="info">
            <a href="#" class="d-block font-weight-bold">{{ currentUser.name }}</a>
          </div>
        </div>

        <!-- Sidebar Menu -->
        <nav class="mt-2">
          <ul class="nav nav-pills nav-sidebar flex-column" data-widget="treeview" role="menu">
            <li class="nav-header">CORE MODULES</li>

            <li class="nav-item">
              <router-link to="/dashboard" class="nav-link" active-class="active">
                <i class="nav-icon fas fa-tachometer-alt"></i>
                <p>Dashboard</p>
              </router-link>
            </li>

            <li class="nav-item">
              <router-link to="/student-portal" class="nav-link" active-class="active">
                <i class="nav-icon fas fa-user-graduate text-info"></i>
                <p>
                  Student Portal
                  <span class="right badge badge-primary">Portal</span>
                </p>
              </router-link>
            </li>

            <li class="nav-item">
              <router-link to="/books" class="nav-link" active-class="active">
                <i class="nav-icon fas fa-book"></i>
                <p>
                  Books
                  <span class="right badge badge-info">Catalog</span>
                </p>
              </router-link>
            </li>

            <li class="nav-item">
              <router-link to="/borrowers" class="nav-link" active-class="active">
                <i class="nav-icon fas fa-users"></i>
                <p>Borrowers</p>
              </router-link>
            </li>

            <li class="nav-item">
              <router-link to="/student-info" class="nav-link" active-class="active">
                <i class="nav-icon fas fa-id-card text-success"></i>
                <p>
                  Student Information
                  <span class="right badge badge-success">Directory</span>
                </p>
              </router-link>
            </li>

            <li class="nav-item">
              <router-link to="/checkouts" class="nav-link" active-class="active">
                <i class="nav-icon fas fa-exchange-alt"></i>
                <p>
                  Checkout Records
                  <span
                    v-if="analyticsData.overdue_items > 0"
                    class="right badge badge-danger"
                  >
                    {{ analyticsData.overdue_items }} Overdue
                  </span>
                  <span
                    v-else-if="analyticsData.checked_out_records > 0"
                    class="right badge badge-warning"
                  >
                    {{ analyticsData.checked_out_records }} Active
                  </span>
                </p>
              </router-link>
            </li>

            <li class="nav-header">SYSTEM</li>
            <li class="nav-item">
              <router-link to="/settings" class="nav-link" active-class="active">
                <i class="nav-icon fas fa-cog"></i>
                <p>Settings</p>
              </router-link>
            </li>
          </ul>
        </nav>
      </div>
    </aside>

    <!-- Content Wrapper -->
    <div class="content-wrapper">
      <!-- Content Header (Page header) -->
      <div class="content-header">
        <div class="container-fluid">
          <div class="row mb-2">
            <div class="col-sm-6">
              <h1 class="m-0 text-dark font-weight-bold">
                {{ route.meta.title || pageTitle || 'Library Management' }}
              </h1>
            </div>
            <div class="col-sm-6">
              <ol class="breadcrumb float-sm-right">
                <li class="breadcrumb-item"><router-link to="/dashboard">Home</router-link></li>
                <li class="breadcrumb-item active">
                  {{ route.meta.breadcrumb || breadcrumb || 'Library' }}
                </li>
              </ol>
            </div>
          </div>
        </div>
      </div>

      <!-- Main content slot / router view -->
      <section class="content">
        <div class="container-fluid">
          <slot>
            <router-view />
          </slot>
        </div>
      </section>
    </div>

    <!-- Footer -->
    <footer class="main-footer">
      <div class="float-right d-none d-sm-inline">
        <b>Version</b> 1.0.0
      </div>
      <strong>&copy; 2026 <a href="#">Local Library System</a>.</strong> All rights reserved.
    </footer>
  </div>
</template>

<script setup>
import { reactive, computed, onMounted, watch } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import apiClient from '../services/api'

const route = useRoute()
const router = useRouter()

defineProps({
  pageTitle: {
    type: String,
    default: ''
  },
  breadcrumb: {
    type: String,
    default: ''
  }
})

const analyticsData = reactive({
  total_books: 0,
  active_borrowers: 0,
  checked_out_records: 0,
  overdue_items: 0
})

const notificationCount = computed(() => {
  return analyticsData.overdue_items || 0
})

const fetchAnalytics = async () => {
  try {
    const response = await apiClient.get('/analytics/')
    if (response.data) {
      Object.assign(analyticsData, response.data)
    }
  } catch (err) {
    console.error('Failed to fetch analytics in layout:', err)
  }
}

// Refresh analytics whenever the route changes (e.g. returning a book on checkouts page and switching tabs)
watch(
  () => route.path,
  () => {
    fetchAnalytics()
  }
)

onMounted(() => {
  fetchAnalytics()
})

const currentUser = computed(() => {
  try {
    return (
      JSON.parse(localStorage.getItem('authUser')) || {
        name: 'Admin Librarian',
        username: 'admin',
        role: 'Library Administrator'
      }
    )
  } catch {
    return {
      name: 'Admin Librarian',
      username: 'admin',
      role: 'Library Administrator'
    }
  }
})

const handleLogout = () => {
  // Clear authentication and user details from localStorage
  localStorage.removeItem('isAuthenticated')
  localStorage.removeItem('authUser')
  // Redirect back to Landing page
  router.push('/')
}
</script>

<style scoped>
.wrapper {
  min-height: 100vh;
  display: flex;
  flex-direction: column;
}
.brand-link {
  font-size: 1.15rem;
  text-decoration: none;
}
.main-sidebar {
  min-height: 100vh;
}
.content-wrapper {
  flex: 1;
  padding-bottom: 20px;
}
</style>
