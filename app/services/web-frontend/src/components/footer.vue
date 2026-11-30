<template>
  <footer class="site-footer">
    <small>Sleep Quality Predictor</small>
    <span class="sep" aria-hidden="true">·</span>
    <a href="https://github.com/NotSirius-A" target="_blank" rel="noopener">GitHub</a>
  </footer>
</template>

<style scoped>
.site-footer {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: center;
  gap: 0.5rem;
  padding: 1.5rem;
  font-size: 0.8125rem;
  color: var(--text-faint);
  border-top: 1px solid var(--border);
}

a {
  color: var(--text-muted);
  text-decoration: none;
  border-radius: 4px;
  transition: color var(--dur) var(--ease);
}

a:hover {
  color: var(--accent);
}

.sep {
  opacity: 0.5;
}
</style>
