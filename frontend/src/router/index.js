import { createRouter, createWebHistory } from 'vue-router'
import Login from '../views/Login.vue'
import DashboardView from '../views/DashboardView.vue'
import BookList from '../views/BookList.vue'
import BorrowersView from '../views/BorrowersView.vue'
import CheckoutsView from '../views/CheckoutsView.vue'
import SettingsView from '../views/SettingsView.vue'

const routes = [
  {
    path: '/login',
    name: 'Login',
    component: Login,
    meta: {
      title: 'Sign In - Library System',
      layout: 'blank'
    }
  },
  {
    path: '/',
    redirect: '/dashboard'
  },
  {
    path: '/dashboard',
    name: 'Dashboard',
    component: DashboardView,
    meta: {
      title: 'Library Dashboard',
      breadcrumb: 'Dashboard'
    }
  },
  {
    path: '/books',
    name: 'Books',
    component: BookList,
    meta: {
      title: 'Books Inventory',
      breadcrumb: 'Books'
    }
  },
  {
    path: '/borrowers',
    name: 'Borrowers',
    component: BorrowersView,
    meta: {
      title: 'Borrowers Management',
      breadcrumb: 'Borrowers'
    }
  },
  {
    path: '/checkouts',
    name: 'Checkouts',
    component: CheckoutsView,
    meta: {
      title: 'Checkout & Return Records',
      breadcrumb: 'Checkouts'
    }
  },
  {
    path: '/settings',
    name: 'Settings',
    component: SettingsView,
    meta: {
      title: 'System Settings',
      breadcrumb: 'Settings'
    }
  },
  {
    path: '/:pathMatch(.*)*',
    redirect: '/dashboard'
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

// Global Navigation Guard: Protect all routes except /login
router.beforeEach((to, from, next) => {
  const isAuthenticated = localStorage.getItem('isAuthenticated') === 'true'

  if (to.path !== '/login' && !isAuthenticated) {
    // If not authenticated and trying to access any protected route, redirect to /login
    next({
      path: '/login',
      query: { redirect: to.fullPath }
    })
  } else if (to.path === '/login' && isAuthenticated) {
    // If already logged in, redirect away from /login to /dashboard
    next({ path: '/dashboard' })
  } else {
    next()
  }
})

export default router
