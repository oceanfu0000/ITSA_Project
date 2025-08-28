import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue'
import path from 'path';  // Import path module

// https://vite.dev/config/
export default defineConfig({
  plugins: [vue()],
  resolve: {
    alias: {
      '@': path.resolve(__dirname, './src')  // Define @ as src directory
    }
  },
  define: {
    global: {}  // Fix for amazon-cognito-identity-js
  }
})