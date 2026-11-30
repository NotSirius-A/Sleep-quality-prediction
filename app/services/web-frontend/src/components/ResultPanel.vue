<script setup>
import { computed } from 'vue'

const props = defineProps({
  score: { type: Number, default: null },
  loading: { type: Boolean, default: false },
  error: { type: String, default: null },
})

const MIN = 1
const MAX = 9

const clamped = computed(() => {
  if (props.score === null) return 0
  return Math.min(MAX, Math.max(MIN, props.score))
})

const percent = computed(() => ((clamped.value - MIN) / (MAX - MIN)) * 100)

const level = computed(() => {
  if (props.score === null) return null
  if (clamped.value < 3) return 'low'
  if (clamped.value < 6) return 'moderate'
  return 'high'
})

const LEVEL_COPY = {
  low: {
    title: 'Low fatigue',
    description:
      'Your habits point to a restful night. You should wake up refreshed and ready for the day.',
    tips: [
      'Keep your bedtime routine consistent, even on weekends.',
      'Maintain your current screen-time cut-off before bed.',
    ],
  },
  moderate: {
    title: 'Moderate fatigue',
    description:
      'You may feel somewhat tired tomorrow. A few small adjustments could noticeably improve your recovery.',
    tips: [
      'Reduce phone use in the hour before bed.',
      'Keep caffeine intake earlier in the day.',
      'Add a short walk or light workout in the afternoon.',
    ],
  },
  high: {
    title: 'High fatigue',
    description:
      'Your habits suggest a rough night ahead. Expect low energy and consider prioritizing rest tomorrow.',
    tips: [
      'Cut caffeine after 5 PM entirely.',
      'Enable a blue light filter and dim screens at night.',
      'Aim for a consistent wind-down routine and earlier bedtime.',
    ],
  },
}
</script>

<template>
  <aside class="result-panel card" :class="level ? `is-${level}` : ''">
    <header class="panel-head">
      <h2>Predicted fatigue</h2>
    </header>

    <div v-if="error" class="state state-error" role="alert">
      <p>{{ error }}</p>
    </div>

    <div v-else-if="loading" class="state state-loading">
      <div class="skeleton skeleton-bar"></div>
      <div class="skeleton skeleton-line"></div>
      <div class="skeleton skeleton-line short"></div>
    </div>

    <template v-else>
      <div class="bar" role="img" :aria-label="score !== null ? `Fatigue score ${clamped} out of ${MAX}` : 'No prediction yet'">
        <div class="bar-fill" :style="{ clipPath: `inset(0 ${100 - percent}% 0 0)` }"></div>
      </div>


      <div class="result-body">
        <template v-if="score !== null">
          <h3 class="result-title">{{ LEVEL_COPY[level].title }}</h3>
          <p class="result-desc">{{ LEVEL_COPY[level].description }}</p>

          <!-- <div class="tips">
            <h4>Tips to improve</h4>
            <ul>
              <li v-for="tip in LEVEL_COPY[level].tips" :key="tip">{{ tip }}</li>
            </ul>
          </div> -->
        </template>

        <p v-else class="placeholder">
          Fill in your habits and run a prediction to see your estimated fatigue and personalized tips.
        </p>
      </div>
    </template>
  </aside>
</template>

<style scoped>
.result-panel {
  --level-color: var(--accent);
  display: flex;
  flex-direction: column;
  gap: 1.25rem;
  transition: box-shadow var(--dur) var(--ease);
}

.result-panel.is-low {
  --level-color: var(--mint);
}

.result-panel.is-moderate {
  --level-color: var(--amber);
}

.result-panel.is-high {
  --level-color: var(--rose);
}

.panel-head {
  display: flex;
  align-items: baseline;
  justify-content: space-between;
  gap: 0.75rem;
}

h2 {
  font-size: 1rem;
  font-weight: 600;
}

.scale-hint {
  font-size: 0.75rem;
  color: var(--text-faint);
}

.bar {
  position: relative;
  height: 14px;
  border-radius: 999px;
  background: var(--surface-muted);
  overflow: hidden;
  box-shadow: inset 0 1px 2px rgba(27, 36, 64, 0.06);
  transition: 700ms all;
}

.bar-fill {
  position: absolute;
  inset: 0;
  border-radius: inherit;
  background: linear-gradient(90deg, var(--mint), var(--amber) 55%, var(--rose));
  transition: clip-path 700ms var(--ease);
}

.result-panel:not(.is-low):not(.is-moderate):not(.is-high) .bar-fill {
  background: var(--surface-muted);
}

.result-body {
  display: flex;
  flex-direction: column;
  gap: 0.75rem;
  min-height: 12rem;
}

.result-title {
  font-size: 1.05rem;
  font-weight: 600;
  color: var(--level-color);
  animation: fade-up 720ms var(--ease) both;
}

.result-desc {
  font-size: 0.875rem;
  color: var(--text-muted);
  animation: fade-up 720ms var(--ease) both;
}

.tips {
  margin-top: 0.25rem;
  padding: 0.9rem 1rem;
  border-radius: var(--radius-md);
  background: var(--surface-muted);
  animation: fade-up 720ms var(--ease) both;
}

.tips h4 {
  margin: 0 0 0.5rem;
  font-size: 0.75rem;
  font-weight: 600;
  letter-spacing: 0.04em;
  text-transform: uppercase;
  color: var(--text-faint);
}

.tips ul {
  margin: 0;
  padding-left: 1.1rem;
  display: flex;
  flex-direction: column;
  gap: 0.35rem;
  font-size: 0.875rem;
  color: var(--text-muted);
}

.placeholder {
  font-size: 0.875rem;
  color: var(--text-faint);
}

.state-error {
  padding: 0.85rem 1rem;
  border-radius: var(--radius-md);
  font-size: 0.875rem;
  color: #a3313f;
  background: rgba(240, 122, 138, 0.12);
  border: 1px solid rgba(240, 122, 138, 0.3);
}

.skeleton {
  border-radius: var(--radius-sm);
  background: linear-gradient(90deg, var(--surface-muted) 25%, #e9eefa 50%, var(--surface-muted) 75%);
  background-size: 200% 100%;
  animation: shimmer 1.2s linear infinite;
}

.skeleton-bar {
  height: 14px;
  border-radius: 999px;
}

.skeleton-line {
  height: 12px;
  margin-top: 1rem;
}

.skeleton-line.short {
  width: 60%;
}

@keyframes shimmer {
  to {
    background-position: -200% 0;
  }
}

@keyframes fade-up {
  from {
    opacity: 0;
    transform: translateY(6px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}
</style>
