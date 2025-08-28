<template>
  <div class="page-container mate-sc-regular">
    <div class="form-container">

      <h2 class="form-title">Settings</h2>

      <!-- Form Fields -->
      <div class="form-group">
        <label>First Name:</label>
        <input v-model="firstName" type="text" placeholder="Enter first name" />
      </div>

      <div class="form-group">
        <label>Last Name:</label>
        <input v-model="lastName" type="text" placeholder="Enter last name" />
      </div>

      <div class="form-group">
        <label>Email:</label>
        <input v-model="email" type="email" placeholder="Enter email" />
      </div>

      <div class="form-group">
        <label>Password:</label>
        <input v-model="password" type="password" placeholder="Enter new password" />
      </div>

      <div class="password-reset-link">
        <RouterLink to="/reset-password">Reset Password</RouterLink>
      </div>

      <div class="form-group">
        <label>Role:</label>
        <div class="readonly-field">{{ role }}</div>
      </div>

      <div class="form-group">
        <label>User UUID:</label>
        <div class="readonly-field text-truncate" title="Decoded UUID">{{ userId }}</div>
      </div>

      <!-- Action Buttons -->
      <div class="button-group">
        <button class="update-button" @click="updateUserAccountDetails">Update</button>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, inject } from 'vue';
import { useRouter } from 'vue-router';
import { hostname } from '@/config.js'; // Import hostname
import axios from 'axios'; // Import axios
const API_BASE_URL = hostname + "/crm-api/v1"; // Define API_BASE_URL

const router = useRouter();
const firstName = ref('');
const lastName = ref('');
const email = ref('');
const password = ref('');
const decodedUuid = ref('');
// const rawUuid = ref('');
const role = ref('');

const showToast = inject('showToast')

const userId = localStorage.getItem("user_id");

// Function to fetch user data from API
const getUserDetailsByUuid = async () => {
  try {
    const response = await axios.get(`${API_BASE_URL}/users/profile`);
    const userData = response.data;

    // Populate the form with user data
    firstName.value = userData.first_name || '';
    lastName.value = userData.last_name || '';
    email.value = userData.email || '';
    role.value = userData.user_role || '';
    // Don't set password as it's sensitive
  } catch (error) {
    console.error("Error fetching user data:", error);
    alert("Error connecting to server. Please check your connection.");
  }
};

const updateUserAccountDetails = async () => {
  try {
    const response = await axios.put(`${API_BASE_URL}/users/profile`, {
      first_name: firstName.value,
      last_name: lastName.value,
      email: email.value,
      user_role: role.value
    });

    if (response.status === 200) {
      showToast('success', 'Success', 'Agent account created successfully!')
      // alert("Admin account updated successfully!");
      // Refresh user data after update
      getUserDetailsByUuid();
    } else {
      console.error("Failed to update user data:", response.statusText);
      showToast('error', 'Error', 'Please fill in all fields.')
      // alert("Failed to update user data. Please try again.");
    }
  } catch (error) {
    console.error("Error updating user data:", error);
    showToast('error', 'Error', 'Please fill in all fields.')
    // alert("Error connecting to server. Please check your connection.");
  }
};

// const disableAccount = () => {
//   alert("Admin account disabled!");
// };

// Function to go back to the previous page
const goBack = () => {
  router.go(-1);
};

// Call API on component mount
onMounted(() => {
  getUserDetailsByUuid();
});
</script>

<style scoped>
.page-container {
  display: flex;
  justify-content: center;
  align-items: center;
  min-height: 100vh;
}

.form-container {
  width: 400px;
  padding: 2rem;
  border: 1px solid #ddd;
  box-shadow: 0 2px 10px rgba(0, 0, 0, 0.1);
  background-color: #FAF3E0;
}

.form-title {
  text-align: center;
  margin-bottom: 1.5rem;
  font-size: 1.5rem;
}

.form-group {
  margin-bottom: 1rem;
}

.form-group label {
  display: block;
  margin-bottom: 0.5rem;
  font-weight: 500;
}

.form-group input {
  width: 100%;
  padding: 0.5rem;
  border: 1px solid #ccc;
  border-radius: 4px;
  font-size: 1rem;
}

.readonly-field {
  width: 100%;
  padding: 0.5rem;
  border: 1px solid #ccc;
  border-radius: 4px;
  font-size: 1rem;
  background-color: #f8f8f8;
}

.text-truncate {
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.password-reset-link {
  margin-bottom: 1rem;
}

.password-reset-link a {
  color: #C49A6C;
  text-decoration: none;
}

.password-reset-link a:hover {
  text-decoration: underline;
}

.button-group {
  display: flex;
  justify-content: space-between;
  margin-top: 1.5rem;
}

.back-button {
  background-color: #6c757d;
  color: white;
  border: none;
  padding: 0.5rem 1rem;
  font-size: 0.9rem;
  border-radius: 4px;
  cursor: pointer;
  margin-bottom: 1rem;
}

.update-button,
.disable-button {
  background-color: #C49A6C;
  color: white;
  border: none;
  padding: 0.75rem 0;
  font-size: 1rem;
  border-radius: 4px;
  cursor: pointer;
  width: 48%;
}

.update-button:hover {
  background-color: #A6784F;
}

.disable-button {
  background-color: #dc3545;
}

.disable-button:hover {
  background-color: #c82333;
}
</style>