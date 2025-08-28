<template>
  <div class="page-container mate-sc-regular">
    <div class="header-section">
      <button @click="goBack" class="btn-back me-3">← Back</button>
      <h2 class="page-title">View Agent Details</h2>
    </div>

    <div class="card">
      <div class="card-body">
        <div v-if="error" class="alert alert-danger mb-4">{{ error }}</div>
              <div v-if="successMessage" class="alert alert-success mb-4">{{ successMessage }}</div>

        <form @submit.prevent="saveUser">
          <div class="form-section">
            <h4 class="section-title">User Information</h4>

            <div class="row mb-3">
              <div class="col">
                <label for="firstName" class="form-label">First Name</label>
                <input type="text" class="form-control" id="firstName" v-model="userData.first_name" required
                  :disabled="loading">
              </div>
              <div class="col">
                <label for="lastName" class="form-label">Last Name</label>
                <input type="text" class="form-control" id="lastName" v-model="userData.last_name" required
                  :disabled="loading">
              </div>
            </div>

            <div class="mb-5">
              <label for="email" class="form-label">Email Address</label>
              <input type="email" class="form-control" id="email" v-model="userData.email" disabled>
            </div>

            <!-- Horizontal divider -->
            <hr class="divider my-4" style="border-top: 2px solid black;">



            <!-- User Role and Created Date in same row -->
            <div class="row mb-3">
              <div class="col">
                <label for="userRole" class="form-label">User Role</label>
                <input type="text" class="form-control" id="userRole" v-model="userData.user_role" disabled>
              </div>
              <div class="col">
                <label class="form-label">Created Date</label>
                <input type="text" class="form-control" v-model="userData.created_datetime" disabled>
              </div>

              <!-- User UUID Field - Always disabled -->
              <div class="my-3">
                <label for="userUuid" class="form-label">User ID</label>
                <input type="text" class="form-control" id="userUuid" v-model="userData.user_uuid" disabled>
              </div>
            </div>
          </div>
        </form>
      </div>
    </div>

    <div class="actions-container mt-4">
      <button class="action-button rounded-2" @click="updateUserDetails" :disabled="loading">
        {{ loading ? 'Saving...' : 'Save Changes' }}
      </button>
      <!-- Disable with modal for Disable confirmation -->
      <button class="action-disable-button rounded-2" @click="showDisableModal = true" type="button">Disable</button>
    </div>
  </div>

  <!-- Disable admin Confirmation Modal -->
  <div class="modal fade show" tabindex="-1" style="display: block;" v-if="showDisableModal">
    <div class="modal-dialog modal-dialog-centered">
      <div class="modal-content">
        <div class="modal-header">
          <h5 class="modal-title text-danger">Confirm Disable Agent</h5>
          <button type="button" class="btn-close" @click="showDisableModal = false"></button>
        </div>
        <div class="modal-body">
          <p>Are you sure you want to disable this agent? This action will revoke their access.
          </p>
        </div>
        <div class="modal-footer">
          <button type="button" class="btn btn-secondary" @click="showDisableModal = false">
            Cancel
          </button>
          <button type="button" class="btn btn-danger" @click="confirmAgentDisable">
            Yes, Disable Agent
          </button>
        </div>
      </div>
    </div>
  </div>
  <div class="modal-backdrop fade show" v-if="showDisableModal"></div>

</template>

<script setup>
import { ref, onMounted, inject } from 'vue';
import { useRouter, useRoute } from 'vue-router';
import axios from 'axios';
import { hostname } from '@/config.js';

const showToast = inject('showToast'); // Injected function to show toast notifications

const API_BASE_URL = hostname + "/crm-api/v1";
const router = useRouter();
const route = useRoute();

const uuid = route.params.uuid;


// Reactive state for agent data
const userData = ref({
  user_uuid: '',
  first_name: '',
  last_name: '',
  email: '',
  created_datetime: '',
  user_role: ''
});

const loading = ref(false);
const error = ref(null);
const successMessage = ref('');
const showDisableModal = ref(false);
const disabled = ref(false);

// Navigate back to agent list
const goBack = () => router.push('/view-all-agents');

// Show confirmation modal
const confirmAgentDisable = async () => {
  disabled.value = true;
  try {
    await axios.delete(`${API_BASE_URL}/users/${userData.value.user_uuid}`);
    showToast('success', 'Success', 'Agent account disabled successfully!')
    router.push('/view-all-agent');
  } catch (err) {
    console.error("Error disabling agent:", err);
    showToast('error', 'Error', 'Failed to disable agent. Please try again.')
  } finally {
    showDisableModal.value = false;
    disabled.value = false;
  }
};


// Load agent details
const loadUserData = async () => {
  try {
    loading.value = true;
    error.value = null;

    const response = await axios.get(`${API_BASE_URL}/users/${uuid}`, {
      withCredentials: true
    });

    const user = response.data;

    userData.value = {
      user_uuid: user.user_uuid,
      first_name: user.first_name,
      last_name: user.last_name,
      email: user.email,
      created_datetime: user.created_datetime,
      user_role: user.user_role
    };

  } catch (err) {
    console.error('Failed to load agent details:', err);
    // Show toast notification for error
    showToast('error', 'Error', 'Failed to load agent details. Please try again.');
    // error.value = 'Failed to load agent details. Please try again.';
  } finally {
    loading.value = false;
  }
};

// Save agent data
const updateUserDetails = async () => {
  try {
    loading.value = true;
    error.value = null;
    successMessage.value = '';

    const payload = {
      first_name: userData.value.first_name,
      last_name: userData.value.last_name,
      email: userData.value.email,
      user_role: userData.value.user_role
    };

    await axios.put(`${API_BASE_URL}/users/${userData.value.user_uuid}`, payload, {
      withCredentials: true
    });
    successMessage.value = `User updated successfully!`;

  } catch (err) {
    console.error('Failed to update user data:', err);
    error.value = 'Failed to update user. Please try again.';
  } finally {
    loading.value = false;
  }
};

// Fetch agent info on page load
onMounted(() => {
  loadUserData();
});
</script>


<style scoped>
/* Header */
.header-section {
  align-items: center;
  gap: 1rem;
}

.btn-back {
  background-color: transparent;
  border: none;
  color: #800020;
  font-size: 1rem;
  font-weight: 500;
  cursor: pointer;
  padding: 0.3rem 0.75rem;
  transition: color 0.2s ease;
}

.btn-back:hover {
  color: #600017;
  text-decoration: underline;
}

@media (max-width: 768px) {
  .page-container {
    padding-left: 1rem;
    padding-right: 1rem;
    max-width: 100%;
  }

  .header-section {
    flex-direction: column;
    align-items: flex-start;
  }

  .btn-back {
    margin-bottom: 0.5rem;
  }
}

.page-container {
  padding: 1.5rem;
  min-height: 100vh;
  width: 50%;
  margin: 0 auto;
}

.form-section {
  margin-bottom: 2rem;
  padding-bottom: 1.5rem;
  border-bottom: 1px solid #e9ecef;
}

.form-section:last-child {
  border-bottom: none;
  margin-bottom: 0;
  padding-bottom: 0;
}

.divider {
  border-top: 1px solid #d3d3d3;
}

.section-title {
  color: #495057;
  font-size: 1.1rem;
  margin-bottom: 1rem;
  font-weight: 500;
}

.form-label {
  font-weight: 500;
  color: #495057;
}

.form-control,
.form-select {
  border: 1px solid #ced4da;
  border-radius: 4px;
  padding: 0.375rem 0.75rem;
}

.form-control:focus,
.form-select:focus {
  border-color: #80002033;
  box-shadow: 0 0 0 0.25rem rgba(128, 0, 32, 0.1);
}

.form-control:disabled,
.form-select:disabled {
  background-color: #e9ecef;
  cursor: not-allowed;
}

.form-text {
  color: #6c757d;
  font-size: 0.875rem;
  margin-top: 0.25rem;
}

.actions-container {
  display: flex;
  justify-content: flex-end;
  gap: 1rem;
}

/* Button styles */
.action-disable-button {
  background-color: #800020;
  color: white;
  border: none;
  padding: 0.5rem 1.25rem;
  font-weight: 500;
  display: flex;
  align-items: center;
  transition: all 0.2s ease;
  text-decoration: none;
}

.action-button {
  background-color: #C49A6C;
  color: white;
}

.action-button:hover:not(:disabled) {
  background-color: #A6784F;
}

.action-button:disabled {
  background-color: #800020;
  opacity: 0.65;
  cursor: not-allowed;
}

.alert {
  border-radius: 4px;
  padding: 0.75rem 1.25rem;
}

.form-control:disabled {
  background-color: #F7F2E5;
  /* ← warm, cream-brown tone */
  color: #4E2A1E;
  /* optional: richer brown text */
  opacity: 1;
  /* make sure it's not faded */
}
</style>