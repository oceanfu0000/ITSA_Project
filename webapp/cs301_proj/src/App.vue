<script setup>
import { ref, computed, provide } from 'vue';
import { useRoute } from 'vue-router';
import SidebarNavigation from './components/SideNavBar.vue';
import Toast from '@/components/Toast.vue';
import axios from 'axios';

// Global Toast state
const globalToastTitle = ref('');
const globalToastMessage = ref('');
const globalToastType = ref('');  // for toast type styling
const showSidebar = ref(true);

// Provide a showToast function to components
const showToast = (type, title, message) => {
  globalToastType.value = type;
  globalToastTitle.value = title;
  globalToastMessage.value = message;
};
provide("showToast", showToast);

// Use the current route to check if we need to render the full authenticated layout.
const route = useRoute();
const isNoAuthRoute = computed(() => {
  // If the route meta includes noAuth or public, treat it as unprotected
  return route.meta && (route.meta.noAuth === true || route.meta.public === true);
});

const handleLogout = async () => {
  console.log("🚪 Logging out...");

  // 1. Clear browser storages
  localStorage.clear();
  sessionStorage.clear();

  // 2. Clear ALB cookies from the client side (if not HttpOnly)
  document.cookie = "AWSALBAuthNonce=; expires=Thu, 01 Jan 1970 00:00:00 UTC; path=/; domain=www.itsag1t3.com";
  document.cookie = "AWSELBAuthSessionCookie-0=; expires=Thu, 01 Jan 1970 00:00:00 UTC; path=/; domain=www.itsag1t3.com";
  document.cookie = "AWSELBAuthSessionCookie-1=; expires=Thu, 01 Jan 1970 00:00:00 UTC; path=/; domain=www.itsag1t3.com";

  // 3. Make a backend call to delete any HttpOnly cookies
  try {
    await axios.get('https://www.itsag1t3.com/crm-api/v1/logout', { withCredentials: true });
  } catch (error) {
    console.error("Error calling logout API:", error);
  }

  // 4. Redirect to the Cognito logout URL.
  // Ensure that the logout_uri you include is registered in your Cognito app settings.
  const cognitoLogoutUrl = "https://itsag1t3.auth.ap-southeast-1.amazoncognito.com/logout?" +
    new URLSearchParams({
      client_id: "5jar1shhrj88iak5apa12qm1ok",
      response_type: "code",
      redirect_uri: "https://www.itsag1t3.com/",  // Must match one of your whitelisted URLs
      logout_uri: "https://www.itsag1t3.com/"      // Must be a whitelisted URL in Cognito
    }).toString();

  window.location.href = cognitoLogoutUrl;
};
</script>

<template>
  <!-- Conditionally render the layout.
       If we're on a noAuth route (e.g. /logout), show only the router-view.
       Otherwise, show the header, sidebar, and main content. -->
  <div>
    <template v-if="!isNoAuthRoute">
      <!-- Top Title Bar -->
      <header class="title-bar text-white mate-sc-regular">
        <!-- Sidebar Toggle Button -->
        <button class="nav-button rounded-2" @click="showSidebar = !showSidebar">
          <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="currentColor" class="bi bi-list"
            viewBox="0 0 16 16">
            <path fill-rule="evenodd"
              d="M2.5 12a.5.5 0 0 1 .5-.5h10a.5.5 0 0 1 0 1H3a.5.5 0 0 1-.5-.5m0-4a.5.5 0 0 1 .5-.5h10a.5.5 0 0 1 0 1H3a.5.5 0 0 1-.5-.5m0-4a.5.5 0 0 1 .5-.5h10a.5.5 0 0 1 0 1H3a.5.5 0 0 1-.5-.5" />
          </svg>
        </button>
        <div class="brand-container">
          <h4 class="brand-title">Infinity CRM</h4>
        </div>
        <div class="action-buttons fw-medium">
          <button class="nav-button rounded-2">
            <RouterLink class="nav-link" to="/settings">My Profile</RouterLink>
          </button>
          <button class="nav-button rounded-2" @click="handleLogout">
            <span class="nav-link">Logout</span>
          </button>
        </div>
      </header>

      <!-- Main Layout: Sidebar + Content -->
      <div class="d-flex flex-grow-1 w-100">
        <!-- Sidebar Component -->
        <transition name="sidebar-slide">
          <SidebarNavigation v-if="showSidebar" />
        </transition>

        <!-- Main Content -->
        <div class="flex-grow-1 px-3 py-4">
          <router-view />
        </div>
      </div>
    </template>
    <template v-else>
      <!-- Minimal layout for noAuth routes (e.g., /logout or /post-logout) -->
      <router-view />
    </template>

    <!-- Global Toast Component -->
    <Toast 
      :type="globalToastType"
      :title="globalToastTitle" 
      :message="globalToastMessage" 
    />
  </div>
</template>

<style scoped>
/* Global styles */
:root {
  --primary-bg: #FAF3E0;
  --accent-maroon: #800020;
  --text-color: #212121;
  --border-radius: 20px;
}

body {
  background-color: var(--primary-bg);
  margin: 0;
  padding: 0;
  overflow-x: hidden;
  font-family: system-ui, -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
}

/* Title Bar Styles */
.title-bar {
  display: flex;
  align-items: center;
  height: 60px;
  background-color: #800020;
  border-bottom: 1px solid rgba(0, 0, 0, 0.1);
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05);
  padding: 0 20px;
  position: relative;
  z-index: 10;
}

.brand-container {
  position: absolute;
  left: 50%;
  transform: translateX(-50%);
}

.brand-title {
  margin: 0;
  font-weight: 700;
  color: var(--accent-maroon);
  letter-spacing: 0.5px;
}

.action-buttons {
  margin-left: auto;
  display: flex;
  gap: 15px;
}

.nav-button {
  background-color: transparent;
  border: none;
  border-radius: var(--border-radius);
  padding: 8px 16px;
  display: flex;
  align-items: center;
  transition: all 0.2s ease;
  font-weight: 500;
  font-size: 0.9rem;
  color: var(--text-color);
}

.nav-button:hover {
  background-color: #FAF3E0;
  color: #800020;
}

.nav-button:hover .nav-link {
  color: #800020;
}

.nav-link {
  text-decoration: none;
  color: var(--text-color);
  transition: color 0.2s ease;
}

/* Layout Styles */
.app-container {
  display: flex;
  min-height: calc(100vh - 60px);
  /* Subtract title bar height */
}

.main-content {
  flex-grow: 1;
  padding: 20px;
  background-color: var(--primary-bg);
}

/* Animate sidebar in/out */
.sidebar-slide-enter-active,
.sidebar-slide-leave-active {
  transition: transform 0.3s ease, opacity 0.3s ease;
}

.sidebar-slide-enter-from,
.sidebar-slide-leave-to {
  transform: translateX(-100%);
  opacity: 0;
}

.sidebar-slide-enter-to,
.sidebar-slide-leave-from {
  transform: translateX(0);
  opacity: 1;
}
</style>
