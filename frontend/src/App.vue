<template>
  <!-- Render StudentLayout for student routes -->
  <StudentLayout v-if="route.meta.layout === 'student'">
    <router-view />
  </StudentLayout>

  <!-- Render AdminLayout for admin routes -->
  <AdminLayout v-else-if="route.meta.layout === 'admin' || (route.meta.layout !== 'blank' && !route.meta.layout)">
    <router-view />
  </AdminLayout>

  <!-- Render bare page for blank layout (Landing, Login) -->
  <router-view v-else />
</template>

<script setup>
import { useRoute } from 'vue-router'
import AdminLayout from './layouts/AdminLayout.vue'
import StudentLayout from './layouts/StudentLayout.vue'

const route = useRoute()
</script>

<style>
/* Global layout overrides for AdminLTE full-screen view */
html,
body,
#app {
  width: 100%;
  height: 100%;
  margin: 0;
  padding: 0;
}
</style>
