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
      breadcrumb: 'Dashboard'
    }
  },
  {
    path: '/student-portal',
    name: 'StudentPortal',
    component: StudentPortal,
    meta: {
      title: 'Student Library Portal',
      breadcrumb: 'Student Portal'
    }
  },
  {
    path: '/student-info',
    name: 'StudentInfo',
    component: StudentInfoView,
    meta: {
      title: 'Student Information',
      breadcrumb: 'Student Information'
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
    redirect: '/'
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

const publicPaths = ['/', '/admin/login', '/student/login']

// Global Navigation Guard: Protect internal dashboards
router.beforeEach((to, from, next) => {
  const isAuthenticated = localStorage.getItem('isAuthenticated') === 'true'
  const isPublicRoute = publicPaths.includes(to.path) || to.meta.public === true

  if (!isPublicRoute && !isAuthenticated) {
    // If not authenticated and trying to access any protected internal route, redirect to /admin/login
    next({
      path: '/admin/login',
      query: { redirect: to.fullPath }
    })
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
  } else {
    next()
  }
})

export default router
