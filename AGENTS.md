# AGENTS.md

## Project Overview
This project is a **Local Library System** designed to manage book inventories, borrower records, and checkouts. It is built with a **Django** backend providing REST APIs and a **Vue 3** frontend providing a single-page application interface.

## System Architecture

### 1. High-Level Design
The system employs a decoupled **Client-Server Architecture**:
- **Backend (REST API)**: Django and Django REST Framework (DRF) running on `http://localhost:8000`.
- **Frontend (SPA)**: Vue 3 single-page application built with Vite running on `http://localhost:5173`.
- **Communication**: JSON over HTTP via Axios with CORS middleware enabled.

```
+-----------------------------------------------------------+
|                   Frontend (Vue 3 / Vite)                 |
|  - Views: Dashboard, Books, Borrowers, Checkouts, Settings|
|  - Layout: AdminLTE MainLayout (Dynamic Notifications)    |
|  - Modals: AddBookModal, BorrowerModal, CheckoutModal     |
|  - Services: api.js (Axios), bookService, borrowerService,|
|              checkoutService, authService                 |
|  - Router: vue-router with global auth guard              |
+-----------------------------+-----------------------------+
                              | HTTP / JSON REST APIs
                              v
+-----------------------------------------------------------+
|              Backend (Django + Django REST Framework)     |
|  - Endpoints: /api/books/, /api/borrowers/,               |
|               /api/checkout-records/, /api/analytics/     |
|  - ViewSets: BookViewSet, BorrowerViewSet,                |
|              CheckoutRecordViewSet (custom return action) |
|  - Serializers: BookSerializer, BorrowerSerializer,       |
|                 CheckoutRecordSerializer                  |
|  - Models / ORM: Book, Borrower, CheckoutRecord           |
|  - Database: SQLite (db.sqlite3)                          |
+-----------------------------------------------------------+
```

### 2. Backend Architecture (Django + DRF)
- **Data Models (`models.py`)**:
  - `Book`: Manages catalog records (`title`, `author`, `isbn`, `status` [Available, Checked Out, In Maintenance, Lost]).
  - `Borrower`: Manages library members (`name`, `email`, `membership_date`).
  - `CheckoutRecord`: Manages loans (`book` FK, `borrower` FK, `checkout_date`, `due_date`, `returned`).
- **Business Logic & Validation (`serializers.py`)**:
  - Validates due dates and book availability before loan creation.
  - Handles transactional state transitions (`Book.status` updates automatically to `CHECKED_OUT` on loan, and `AVAILABLE` on return).
- **API Routing & ViewSets (`views.py`, `urls.py`)**:
  - ModelViewSets with `SearchFilter` and `OrderingFilter`.
  - `@action(detail=True, methods=['post'], url_path='return')` on `CheckoutRecordViewSet` to process returns atomically.
  - Function-based view `analytics` for real-time aggregate statistics.

### 3. Frontend Architecture (Vue 3 + Vite)
- **Component Architecture**:
  - Composition API with `<script setup>` syntax for all components.
  - Modular structure: `views/` for pages, `components/` for reusable modals and widgets, `layouts/` for shell/navigation.
- **Service Layer (`src/services/`)**:
  - Centralized Axios instance (`api.js`) with configured `baseURL` and error interceptors.
  - Dedicated domain services (`bookService.js`, `borrowerService.js`, `checkoutService.js`) encapsulate API endpoints.
- **Routing & Authentication (`src/router/index.js`)**:
  - `vue-router` managing client-side navigation.
  - Global `beforeEach` navigation guard verifying `localStorage` authentication state, redirecting unauthorized traffic to `/login`.
- **UI & Layout**:
  - Styled with **AdminLTE 3**, Bootstrap grid, and FontAwesome icons.
  - `MainLayout.vue` provides responsive sidebar navigation and a dynamic top navbar badge fetching real-time overdue alerts from `/api/analytics/`.

## Tech Stack & Commands

### Backend (Django)
- **Environment Activation**:
  ```powershell
  .\venv\Scripts\Activate.ps1
  ```
- **Run Development Server**:
  ```powershell
  python manage.py runserver
  ```

### Frontend (Vue 3)
- **Navigate & Run Development Server**:
  ```powershell
  cd frontend
  npm run dev
  ```

## Coding Standards
- **API Requests**: Always use **Axios** for all HTTP and API requests.
- **UI & Styling**: Strictly adhere to the **AdminLTE** UI framework styles, classes, and conventions.
- **Vue Components**: Ensure all Vue components use the `<script setup>` syntax.

## Workflow Rules
- **Explicit Permission Required**:
  - The agent must **always** ask for explicit user permission before executing Git commits or pushes.
  - The agent must **always** ask for explicit user permission before installing new packages (via `pip`, `npm`, or any package manager).
