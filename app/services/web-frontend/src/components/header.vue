<template>
  <header class="site-header">
    <div class="brand">
      <span class="brand-mark" aria-hidden="true">
        <svg viewBox="0 0 24 24" width="18" height="18" fill="none">
          <path
            d="M20 14.5A8.5 8.5 0 0 1 9.5 4a8.5 8.5 0 1 0 10.5 10.5Z"
            fill="currentColor"
          />
        </svg>
      </span>
      <h1>Sleep Quality Predictor</h1>
    </div>
    <p class="tagline">Estimate tomorrow's fatigue from today's habits</p>
  </header>
</template>

<style scoped>
.site-header {
  width: 100%;
  max-width: 1120px;
  margin: 0 auto;
  padding: 2rem 1.5rem 0;
  backdrop-filter: blur(14px) saturate(1.4);
  -webkit-backdrop-filter: blur(14px) saturate(1.4);
}

.brand {
  display: flex;
  align-items: center;
  gap: 0.65rem;
}

.brand-mark {
  display: grid;
  place-items: center;
  width: 34px;
  height: 34px;
  border-radius: var(--radius-sm);
  color: #fff;
  background: linear-gradient(140deg, var(--accent), var(--lavender));
  box-shadow: var(--shadow-md);
  transition: transform var(--dur) var(--ease);
}

.brand:hover .brand-mark {
  transform: rotate(-12deg) scale(1.06);
}

h1 {
  font-size: 1.15rem;
  font-weight: 600;
  letter-spacing: -0.01em;
}

.tagline {
  margin-top: 0.35rem;
  font-size: 0.875rem;
  color: var(--text-muted);
}

@media (max-width: 640px) {
  .site-header {
    padding: 1.5rem 1rem 0;
  }
}
</style>
