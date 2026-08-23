<template>
  <!-- Render standalone page (e.g. Login) if route layout is blank, otherwise render within MainLayout -->
  <MainLayout v-if="route.meta.layout !== 'blank'">
    <router-view />
  </MainLayout>
  <router-view v-else />
</template>

<script setup>
import { useRoute } from 'vue-router'
import MainLayout from './layouts/MainLayout.vue'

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
