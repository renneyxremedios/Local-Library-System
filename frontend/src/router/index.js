import { createRouter, createWebHistory } from 'vue-router'
import Landing from '../views/Landing.vue'
import Login from '../views/Login.vue'
import StudentLogin from '../views/StudentLogin.vue'
import DashboardView from '../views/DashboardView.vue'
import BookList from '../views/BookList.vue'
import BorrowersView from '../views/BorrowersView.vue'
import CheckoutsView from '../views/CheckoutsView.vue'
import SettingsView from '../views/SettingsView.vue'
import StudentPortal from '../views/StudentPortal.vue'
import StudentInfoView from '../views/StudentInfoView.vue'

const routes = [
  {
    path: '/',
    name: 'Landing',
    component: Landing,
    meta: {
      title: 'Welcome - Library System',
      layout: 'blank',
      public: true
    }
  },
  {
    path: '/admin/login',
    name: 'AdminLogin',
    component: Login,
    meta: {
      title: 'Librarian Sign In',
      layout: 'blank',
      public: true
    }
  },
  {
    path: '/student/login',
    name: 'StudentLogin',
    component: StudentLogin,
    meta: {
      title: 'Student Sign In',
      layout: 'blank',
      public: true
    }
  },
  {
    path: '/dashboard',
    name: 'Dashboard',
    component: DashboardView,
    meta: {
      title: 'Library Dashboard',
      breadcrumb: 'Dashboard',
      layout: 'admin',
      role: 'Admin'
    }
  },
  {
    path: '/student-portal',
    name: 'StudentPortal',
    component: StudentPortal,
    meta: {
      title: 'Student Library Portal',
      breadcrumb: 'Student Portal',
      layout: 'student',
      role: 'Student'
    }
  },
  {
    path: '/student-info',
    name: 'StudentInfo',
    component: StudentInfoView,
    meta: {
      title: 'Student Information',
      breadcrumb: 'Student Information',
      layout: 'admin',
      role: 'Admin'
    }
  },
  {
    path: '/books',
    name: 'Books',
    component: BookList,
    meta: {
      title: 'Books Inventory',
      breadcrumb: 'Books',
      layout: 'admin',
      role: 'Admin'
    }
  },
  {
    path: '/borrowers',
    name: 'Borrowers',
    component: BorrowersView,
    meta: {
      title: 'Borrowers Management',
      breadcrumb: 'Borrowers',
      layout: 'admin',
      role: 'Admin'
    }
  },
  {
    path: '/checkouts',
    name: 'Checkouts',
    component: CheckoutsView,
    meta: {
      title: 'Checkout & Return Records',
      breadcrumb: 'Checkouts',
      layout: 'admin',
      role: 'Admin'
    }
  },
  {
    path: '/settings',
    name: 'Settings',
    component: SettingsView,
    meta: {
      title: 'System Settings',
      breadcrumb: 'Settings',
      layout: 'admin',
      role: 'Admin'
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

const publicPaths = ['/', '/admin/login', '/student/login']

// Global Navigation Guard: Protect internal dashboards and enforce role isolation
router.beforeEach((to, from, next) => {
  const isAuthenticated = localStorage.getItem('isAuthenticated') === 'true'
  const isPublicRoute = publicPaths.includes(to.path) || to.meta.public === true

  if (!isPublicRoute && !isAuthenticated) {
    // If not authenticated and trying to access any protected internal route, redirect to landing/login
    if (to.path === '/student-portal') {
      next({
        path: '/student/login',
        query: { redirect: to.fullPath }
      })
    } else {
      next({
        path: '/admin/login',
        query: { redirect: to.fullPath }
      })
    }
  } else if ((to.path === '/admin/login' || to.path === '/student/login') && isAuthenticated) {
    // If already logged in, redirect away from login screens to appropriate dashboard
    try {
      const authUser = JSON.parse(localStorage.getItem('authUser') || '{}')
      if (authUser.role === 'Student') {
        next({ path: '/student-portal' })
      } else {
        next({ path: '/dashboard' })
      }
    } catch {
      next({ path: '/dashboard' })
    }
  } else if (isAuthenticated && to.meta.role) {
    // Role isolation: prevent students from viewing admin routes and vice versa
    try {
      const authUser = JSON.parse(localStorage.getItem('authUser') || '{}')
      if (authUser.role === 'Student' && to.meta.role === 'Admin') {
        // Redirect student trying to view admin dashboards back to student portal
        next({ path: '/student-portal' })
      } else {
        next()
      }
    } catch {
      next()
    }
  } else {
    next()
  }
})

export default router
