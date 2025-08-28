<template>
  <div class="login-container mate-sc-regular">
    <div class="login-card">
      <div class="logo-container">
        <img :src="logo" alt="Company Logo" class="logo" />
      </div>
      
      <h2 class="login-title">Root Login</h2>
      
      <form @submit.prevent="handleLogin" class="login-form">

        <div class="form-group">
          <label for="password">Password</label>
          <input 
            type="password" 
            id="password"
            v-model="password"
            class="form-control"
            required
            placeholder="Enter your password"
          />
        </div>

        <div v-if="error" class="alert alert-danger">
          {{ error }}
        </div>

        <button 
          type="submit" 
          class="login-button" 
          :disabled="loading"
        >
          {{ loading ? 'Logging in...' : 'Login' }}
        </button>
      </form>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue';
import { useRouter } from 'vue-router';
import axios from 'axios';
import { hostname } from '@/config.js';
import logo from '@/assets/scrooge_bank_logo.png';

const router = useRouter();
const password = ref('');
const error = ref('');
const loading = ref(false);

const handleLogin = async () => {
  try {
    loading.value = true;
    error.value = '';

    const response = await axios.post(`${hostname}/crm-api/v1/root/login`, {
      password: password.value
    },{withCredentials:true});

    if (response.data) {
      document.cookie = `session_token=${response.data.session_token}; path=/; max-age=3600; secure; samesite=none`;
      router.push('/view-all-admins');
    }
  } catch (err) {
    error.value = err.response?.data?.message || 'Login failed. Please try again.';
  } finally {
    loading.value = false;
  }
};
</script>

<style scoped>
.login-container {
  display: flex;
  justify-content: center;
  align-items: center;
  min-height: 100vh;
  background-color: #f8f9fa;
}

.login-card {
  background: white;
  padding: 2rem;
  border-radius: 8px;
  box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
  width: 100%;
  max-width: 400px;
}

.logo-container {
  text-align: center;
  margin-bottom: 2rem;
}

.logo {
  max-width: 200px;
  height: auto;
}

.login-title {
  color: #800020;
  text-align: center;
  margin-bottom: 2rem;
  font-weight: 600;
}

.login-form {
  display: flex;
  flex-direction: column;
  gap: 1.5rem;
}

.form-group {
  display: flex;
  flex-direction: column;
  gap: 0.5rem;
}

.form-group label {
  color: #495057;
  font-weight: 500;
}

.form-control {
  padding: 0.75rem;
  border: 1px solid #ced4da;
  border-radius: 4px;
  font-size: 1rem;
  background-color: #f8f9fa !important;  /* Force background color */
  -webkit-appearance: none;  /* Remove default styling on Safari */
  appearance: none;  /* Remove default styling on other browsers */
  opacity: 1;  /* Ensure full opacity */
}

.form-control:focus {
  outline: none;
  border-color: #800020;
  box-shadow: 0 0 0 2px rgba(128, 0, 32, 0.1);
  background-color: #f8f9fa !important;  /* Force background color when focused */
}

.login-button {
  background-color: #800020;
  color: white;
  padding: 0.75rem;
  border: none;
  border-radius: 4px;
  font-weight: 500;
  cursor: pointer;
  transition: background-color 0.2s;
}

.login-button:hover {
  background-color: #600017;
}

.login-button:disabled {
  background-color: #b3b3b3;
  cursor: not-allowed;
}

.alert-danger {
  background-color: #f8d7da;
  color: #721c24;
  padding: 0.75rem;
  border-radius: 4px;
  text-align: center;
}

.forgot-password {
  text-align: center;
}

.forgot-password a {
  color: #800020;
  text-decoration: none;
}

.forgot-password a:hover {
  text-decoration: underline;
}
</style>