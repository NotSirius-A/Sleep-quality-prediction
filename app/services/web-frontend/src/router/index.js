import { createRouter, createWebHistory } from 'vue-router'
import PredictView from '../views/PredictView.vue'

const router = createRouter({
  history: createWebHistory(),
  routes: [
    {
      path: '/',
      name: 'predict',
      component: PredictView,
    },
  ],
})

export default router
