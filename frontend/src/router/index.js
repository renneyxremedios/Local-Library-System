import { createRouter, createWebHistory } from 'vue-router'
import authService from '../services/authService'
import Login from '../views/Login.vue'
import DashboardView from '../views/DashboardView.vue'
import BookList from '../views/BookList.vue'
import PatronsView from '../views/PatronsView.vue'
import CheckoutsView from '../views/CheckoutsView.vue'
import SettingsView from '../views/SettingsView.vue'

const routes = [
  {
    path: '/login',
    name: 'Login',
    component: Login,
    meta: {
      title: 'Sign In - Library System',
      guestOnly: true,
      layout: 'blank'
    }
  },
  {
    path: '/',
    name: 'Dashboard',
    component: DashboardView,
    meta: {
      title: 'Library Dashboard',
      breadcrumb: 'Dashboard',
      requiresAuth: true
    }
  },
  {
    path: '/books',
    name: 'Books',
    component: BookList,
    meta: {
      title: 'Books Inventory',
      breadcrumb: 'Books',
      requiresAuth: true
    }
  },
  {
    path: '/patrons',
    name: 'Patrons',
    component: PatronsView,
    meta: {
      title: 'Patrons Management',
      breadcrumb: 'Patrons',
      requiresAuth: true
    }
  },
  {
    path: '/checkouts',
    name: 'Checkouts',
    component: CheckoutsView,
    meta: {
      title: 'Checkout & Return Records',
      breadcrumb: 'Checkouts',
      requiresAuth: true
    }
  },
  {
    path: '/settings',
    name: 'Settings',
    component: SettingsView,
    meta: {
      title: 'System Settings',
      breadcrumb: 'Settings',
      requiresAuth: true
    }
  },
  {
    path: '/:pathMatch(.*)*',
    redirect: '/'
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

// Navigation Guard for authentication
router.beforeEach((to, from, next) => {
  const isAuth = authService.isAuthenticated()

  if (to.meta.requiresAuth && !isAuth) {
    // Redirect to login if route requires auth and user is not authenticated
    next({
      path: '/login',
      query: { redirect: to.fullPath }
    })
  } else if (to.meta.guestOnly && isAuth) {
    // If logged in, redirect away from guest-only pages like /login
    next({ path: '/' })
  } else {
    next()
  }
})

export default router
