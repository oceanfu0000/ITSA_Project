<template>
  <div class="page-container mate-sc-regular">
    <div class="logout-container">
      <div class="content-wrapper">
        <h1 class="page-title">Logging Out</h1>
        <p class="message">You are being logged out of Infinity CRM</p>
        <div class="spinner-container">
          <div class="spinner"></div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { onMounted } from 'vue';
// import logo from '@/assets/scrooge_bank_logo.png';
import axios from 'axios';

onMounted(async () => {
  try {
    await axios.get('https://www.itsag1t3.com/crm-api/v1/logout', { withCredentials: true });
  } catch (error) {
    console.error("Error calling logout API:", error);
  }

  setTimeout(() => {
    localStorage.clear();
    sessionStorage.clear();
    document.cookie = "AWSELBAuthSessionCookie-0=x; expires=Thu, 18 Dec 2013 12:00:00 UTC; path=/";
    document.cookie = "AWSELBAuthSessionCookie-1=x; expires=Thu, 18 Dec 2013 12:00:00 UTC; path=/";
    // window.location.href = "https://www.itsag1t3.com/home";
  }, 3000);
});

</script>

<style scoped>
.page-container {
  padding: 1.5rem;
  min-height: 100vh;
  display: flex;
  align-items: center;
  justify-content: center;
  background-color: var(--primary-bg);
}

.logout-container {
  width: 100%;
  max-width: 500px;
}

.content-wrapper {
  text-align: center;
  padding: 2rem;
  background-color: white;
  border-radius: 8px;
  box-shadow: 0 2px 10px rgba(0, 0, 0, 0.1);
}

.logo {
  max-width: 200px;
  margin-bottom: 2rem;
}

.page-title {
  color: var(--accent-maroon);
  margin-bottom: 1rem;
  font-size: 1.8rem;
  font-weight: 600;
}

.message {
  color: #666;
  margin-bottom: 2rem;
  font-size: 1.1rem;
}

.spinner-container {
  display: flex;
  justify-content: center;
  margin-top: 1rem;
}

.spinner {
  width: 40px;
  height: 40px;
  border: 4px solid rgba(128, 0, 32, 0.1);
  border-radius: 50%;
  border-top-color: var(--accent-maroon);
  animation: spin 1s ease-in-out infinite;
}

@keyframes spin {
  to {
    transform: rotate(360deg);
  }
}

@media (max-width: 768px) {
  .content-wrapper {
    padding: 1.5rem;
  }
  
  .logo {
    max-width: 150px;
  }
  
  .page-title {
    font-size: 1.5rem;
  }
}
</style>
