<template>
  <nav class="sidebar p-4 mate-sc-regular">
    <Toast :message="notificationBus.message" />

    <!-- Wrap the logo in a router-link that uses the dashboardRoute computed property -->
    <router-link :to="dashboardRoute">
      <div class="logo-container mb-4 text-center mt-3">
        <img style="max-width:100%; height:auto" :src="logo" alt="Logo" />
      </div>
    </router-link>

    <!-- Dynamic Menu Section -->
    <div v-if="menu">
      <h6 class="section-header">
        {{ menu.section }}
      </h6>
      <div class="divider custom-border-color"></div>
      <ul class="nav flex-column mb-4 ps-2">
        <li class="nav-item" v-for="item in menu.items" :key="item.name">
          <router-link class="nav-link" :to="item.route">
            <span class="custom-color">{{ item.name }}</span>
          </router-link>
        </li>
      </ul>
    </div>
  </nav>
</template>

<script setup>
import Toast from '@/components/Toast.vue';
import logo from '@/assets/scrooge_bank_logo.png';
import { ref, computed, onMounted } from 'vue';
import { notificationBus } from '@/eventbus.js';

const user_role = ref(localStorage.getItem('user_role'));

// Function to update user_role value from localStorage
const updateUserRole = () => {
  user_role.value = localStorage.getItem('user_role');
};
const onLocalStorageChanged = (event) => {
      const { key, newValue } = event.detail;
      if (key === 'user_role') {
        user_role.value = newValue;
      }
    };

onMounted(() => {
  updateUserRole();
  window.addEventListener('localStorageChanged', onLocalStorageChanged);
});

// Compute the menu based on user_role
const menu = computed(() => {
  switch (user_role.value) {
    case 'root':
      return {
        section: 'ROOT ADMIN',
        items: [
          { name: 'Dashboard', route: '/admin-dashboard' },
          { name: 'Admins', route: '/view-all-admins' },
          { name: 'Logs', route: '/view-all-logs' },
          { name: 'Agents', route: '/view-all-agents' },
          { name: 'Clients', route: '/view-all-clients' },
          { name: 'Accounts', route: '/view-all-accounts' },
          { name: 'Transactions', route: '/view-all-transactions' },
        ]
      };
    case 'admin':
      return {
        section: 'Admin',
        items: [
          { name: 'Dashboard', route: '/admin-dashboard' },
          { name: 'Agents', route: '/view-all-agents' },
          { name: 'Logs', route: '/view-all-logs' },
          { name: 'Clients', route: '/view-all-clients' },
          { name: 'Accounts', route: '/view-all-accounts' },
          { name: 'Transactions', route: '/view-all-transactions' },
        ]
      };
    case 'agent':
      return {
        section: 'Agent',
        items: [
          { name: 'Dashboard', route: '/agent-dashboard' },
          { name: 'Clients', route: '/view-all-clients' },
          { name: 'Accounts', route: '/view-all-accounts' },
          { name: 'Transactions', route: '/view-all-transactions' },
          { name: 'Logs', route: '/view-all-logs' }
        ]
      };
    default:
      return null;
  }
});

// Compute the dashboard route based on the user's role.
// For 'agent', we route to '/agent-dashboard' and for 'root' and 'admin', we use '/admin-dashboard'.
const dashboardRoute = computed(() => {
  return user_role.value === 'agent' ? '/agent-dashboard' : '/admin-dashboard';
});

// Expose the updateUserRole function if parent components need to trigger it
defineExpose({ updateUserRole });
</script>

<style scoped>
.custom-color {
  color: #4E2A1E;
}

.sidebar {
  width: 280px;
  background-color: #FFF5D8;
  min-height: 100vh;
  display: flex;
  flex-direction: column;
  box-shadow: 2px 0 10px rgba(0, 0, 0, 0.2);
}

.logo-container {
  padding: 0.5rem 0;
}

.divider {
  height: 1px;
  background: rgba(255, 255, 255, 0.2);
  margin: 0.5rem 0;
}

.section-header {
  color: #800020;
  font-size: 0.85rem;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 1px;
  margin-top: 1rem;
  margin-bottom: 0.5rem;
}

.nav-link {
  color: #f8f9fa;
  font-weight: 400;
  font-size: 0.95rem;
  padding: 0.5rem 0.75rem;
  border-radius: 4px;
  margin-bottom: 0.25rem;
  transition: all 0.2s ease;
}

.nav-link:hover,
.nav-link.router-link-active {
  transform: translateX(3px);
  background-color: rgba(0, 0, 0, 0.05);
  color: #800020;
  font-weight: 500;
}

/* Hide icons if any remnants exist */
.nav-link i {
  display: none;
}

.menu-section {
  margin-bottom: 1rem;
}

.custom-border-color {
  background-color: black;
}

.divider {
  width: 50%;
  margin: auto;
}
</style>
