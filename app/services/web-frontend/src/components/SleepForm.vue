<script setup>
import { reactive, ref, watch, onBeforeUnmount } from 'vue'

const props = defineProps({
  loading: { type: Boolean, default: false },
})

const emit = defineEmits(['submit'])

const showSpinner = ref(false)
let spinnerTimer = null

watch(
  () => props.loading,
  (isLoading) => {
    clearTimeout(spinnerTimer)
    if (isLoading) {
      spinnerTimer = setTimeout(() => {
        showSpinner.value = true
      }, 500)
    } else {
      showSpinner.value = false
    }
  },
)

onBeforeUnmount(() => clearTimeout(spinnerTimer))

const PRIMARY_BEDTIME_APPS = [
  'Instagram / Reddit',
  'YouTube',
  'TikTok / Reels',
  'News / Reading',
  'Streaming (Netflix/Hulu)',
]

const CHRONOTYPES = ['Intermediate', 'Night Owl', 'Morning Lark']

const BEDTIME_PHONE_OPTIONS = [
  { label: 'None', value: 0 },
  { label: 'Up to 15 min', value: 10 },
  { label: '15–30 min', value: 25 },
  { label: '30–60 min', value: 45 },
  { label: 'Over 60 min', value: 100 },
]

const CAFFEINE_OPTIONS = [
  { label: 'None', value: 0 },
  { label: 'Low (~50 mg)', value: 50 },
  { label: 'Moderate (~100 mg)', value: 100 },
  { label: 'High (~200 mg)', value: 200 },
  { label: 'Very high (400+ mg)', value: 400 },
]

const ACTIVITY_OPTIONS = [
  { label: 'None', value: 0 },
  { label: 'Light (up to 20 min)', value: 20 },
  { label: 'Moderate (20–45 min)', value: 35 },
  { label: 'Active (45–90 min)', value: 75 },
  { label: 'Intense (90+ min)', value: 120 },
]

const form = reactive({
  bedtime_phone_minutes: 0,
  blue_light_filter_active: 0,
  caffeine_post_5pm_mg: 0,
  physical_activity_min: 0,
  primary_bedtime_app: 'YouTube',
  chronotype: 'Intermediate',
})

function handleSubmit() {
  emit('submit', {
    bedtime_phone_minutes: Number(form.bedtime_phone_minutes),
    blue_light_filter_active: Number(form.blue_light_filter_active),
    caffeine_post_5pm_mg: Number(form.caffeine_post_5pm_mg),
    physical_activity_min: Number(form.physical_activity_min),
    primary_bedtime_app: form.primary_bedtime_app,
    chronotype: form.chronotype,
  })
}
</script>

<template>
  <form class="sleep-form" @submit.prevent="handleSubmit">
    <div class="field">
      <label for="bedtime_phone_minutes">Bedtime phone use</label>
      <div class="input-wrap">
        <select id="bedtime_phone_minutes" v-model.number="form.bedtime_phone_minutes" required>
          <option v-for="opt in BEDTIME_PHONE_OPTIONS" :key="opt.value" :value="opt.value">
            {{ opt.label }}
          </option>
        </select>
      </div>
    </div>

    <div class="field">
      <label for="blue_light_filter_active">Blue light filter</label>
      <div class="input-wrap">
        <select id="blue_light_filter_active" v-model.number="form.blue_light_filter_active" required>
          <option :value="1">Active</option>
          <option :value="0">Off</option>
        </select>
      </div>
    </div>

    <div class="field">
      <label for="caffeine_post_5pm_mg">Caffeine after 5 PM</label>
      <div class="input-wrap">
        <select id="caffeine_post_5pm_mg" v-model.number="form.caffeine_post_5pm_mg" required>
          <option v-for="opt in CAFFEINE_OPTIONS" :key="opt.value" :value="opt.value">
            {{ opt.label }}
          </option>
        </select>
      </div>
    </div>

    <div class="field">
      <label for="physical_activity_min">Physical activity</label>
      <div class="input-wrap">
        <select id="physical_activity_min" v-model.number="form.physical_activity_min" required>
          <option v-for="opt in ACTIVITY_OPTIONS" :key="opt.value" :value="opt.value">
            {{ opt.label }}
          </option>
        </select>
      </div>
    </div>

    <div class="field">
      <label for="primary_bedtime_app">Primary bedtime app</label>
      <div class="input-wrap">
        <select id="primary_bedtime_app" v-model="form.primary_bedtime_app" required>
          <option v-for="app in PRIMARY_BEDTIME_APPS" :key="app" :value="app">{{ app }}</option>
        </select>
      </div>
    </div>

    <div class="field">
      <label for="chronotype">Chronotype</label>
      <div class="input-wrap">
        <select id="chronotype" v-model="form.chronotype" required>
          <option v-for="type in CHRONOTYPES" :key="type" :value="type">{{ type }}</option>
        </select>
      </div>
    </div>

    <button type="submit" class="submit-btn" :disabled="loading">
      <span v-if="showSpinner" class="spinner" aria-hidden="true"></span>
      Predict fatigue
    </button>
  </form>
</template>


<style scoped>
.sleep-form {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 1.3rem 1.2rem;
}

.field {
  display: flex;
  flex-direction: column;
  gap: 0.5rem;
  min-width: 0;
}

label {
  font-size: 0.8125rem;
  font-weight: 500;
  color: var(--text-muted);
  transition: color var(--dur) var(--ease);
}

.field:focus-within label {
  color: var(--accent);
}

.input-wrap {
  position: relative;
  display: flex;
  align-items: center;
}

input,
select {
  width: 100%;
  height: 42px;
  padding: 0 0.55rem;
  border: 1px solid var(--border-strong);
  border-radius: var(--radius-sm);
  background: var(--surface);
  box-shadow: var(--shadow-sm);
  transition:
    border-color var(--dur) var(--ease),
    box-shadow var(--dur) var(--ease),
    transform var(--dur) var(--ease),
    background-color var(--dur) var(--ease);
}

input:hover,
select:hover {
  border-color: var(--accent);
  /*background: #fbfcff;*/
}

input:focus,
select:focus {
  outline: none;
  border-color: var(--accent);
  box-shadow: 0 0 0 3px var(--accent-ring);
  transform: translateY(-1px);
}

input:active,
select:active {
  transform: translateY(0) scale(0.995);
}


select {
  appearance: none;
  padding-right: 2rem;
  background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='12' height='12' viewBox='0 0 12 12'%3E%3Cpath d='M2.5 4.5 6 8l3.5-3.5' fill='none' stroke='%235d6b8a' stroke-width='1.5' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E");
  background-repeat: no-repeat;
  background-position: right 0.85rem center;
  cursor: pointer;
}

.submit-btn {
  grid-column: 1 / -1;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 0.5rem;
  height: 46px;
  margin-top: 0.35rem;
  border: none;
  border-radius: var(--radius-sm);
  font-weight: 600;
  color: #fff;
  background: linear-gradient(135deg, var(--accent), var(--accent-strong));
  box-shadow: 0 10px 20px -12px var(--accent);
  cursor: pointer;
  transition:
    transform var(--dur) var(--ease),
    box-shadow var(--dur) var(--ease),
    filter var(--dur) var(--ease);
}

.submit-btn:hover:not(:disabled) {
  transform: translateY(-2px);
  box-shadow: 0 16px 28px -14px var(--accent);
  filter: saturate(1.1);
}

.submit-btn:active:not(:disabled) {
  transform: translateY(0) scale(0.99);
  box-shadow: 0 6px 14px -10px var(--accent);
}

.submit-btn:disabled {
  cursor: progress;
  opacity: 0.75;
}

.spinner {
  width: 14px;
  height: 14px;
  border: 2px solid rgba(255, 255, 255, 0.4);
  border-top-color: #fff;
  border-radius: 50%;
  animation: spin 700ms linear infinite;
}

@keyframes spin {
  to {
    transform: rotate(360deg);
  }
}

@media (max-width: 560px) {
  .sleep-form {
    grid-template-columns: 1fr;
  }
}
</style>
