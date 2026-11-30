<script setup>
import { ref } from 'vue'
import SleepForm from '../components/SleepForm.vue'
import ResultPanel from '../components/ResultPanel.vue'
import { predictFatigue } from '../api/predict'

const result = ref(null)
const error = ref(null)
const loading = ref(false)

async function handleSubmit(payload) {
  loading.value = true
  error.value = null
  result.value = null

  try {
    const data = await predictFatigue(payload)
    result.value = data.next_day_fatigue_score
  } catch (err) {
    error.value = err.message
  } finally {
    loading.value = false
  }
}
</script>

<template>
  <section class="predict-view">
    <div class="intro">
      <h2>How will you sleep tonight?</h2>
      <p>Describe today's habits and get an estimate of tomorrow's fatigue.</p>
    </div>

    <div class="layout">
      <div class="card form-card">
        <SleepForm :loading="loading" @submit="handleSubmit" />
      </div>

      <ResultPanel class="card" :score="result" :loading="loading" :error="error" />
    </div>
  </section>
</template>

<style scoped>


.predict-view {
  margin-top: 7vh;
  display: flex;
  flex-direction: column;
  gap: 1.75rem;
}

.intro {
    font-family: "Noto Serif", serif;
    font-optical-sizing: auto;
}

.intro h2 {
  font-size: 1.6rem;
  font-weight: 800;
  letter-spacing: -0.02em;
  background: var(--accent-soft);
  border-radius: var(--radius-sm);
  border: 1px solid var(--border-strong);
  padding: 3px 5px;
  width: fit-content;

}

.intro p {
  margin-top: 0.35rem;
  color: var(--text-muted);
}

.layout {
  display: grid;
  grid-template-columns: minmax(0, 1.3fr) minmax(0, 1.1fr);
  gap: 2rem;
  align-items: stretch;
}



@media (max-width: 860px) {
  .layout {
    grid-template-columns: 1fr;
  }
}
</style>
