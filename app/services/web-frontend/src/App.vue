<script setup>
import Header from './components/header.vue'
import Footer from './components/footer.vue'
</script>

<template>
  <div id="app-container">
    <Header />
    <main>
      <router-view />
    </main>
    <Footer />
  </div>
</template>
