import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue'
import { existsSync } from 'node:fs'
import { fileURLToPath, URL } from 'node:url'

// Docker build copies ./src contents straight into /app, so index.html sits at the root there.
const srcDir = fileURLToPath(new URL('./src', import.meta.url))
const useSrcRoot = existsSync(`${srcDir}/index.html`)


export default defineConfig({
  root: useSrcRoot ? 'src' : '.',
  plugins: [vue()],
  build: {
    outDir: useSrcRoot ? '../dist' : 'dist',
    emptyOutDir: true,
  },
})
