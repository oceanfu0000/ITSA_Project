<template>

  <div class="page-container mate-sc-regular">
    <div class="layout-wrapper">
      <!-- Row for Back Button -->
      <div class="row justify-content-start mb-3">
        <div class="col-auto">
          <button @click="goBack" class="btn-back">← Back</button>
        </div>
      </div>

       <!-- Row for Form -->
      <div class="form-container">
        <h2 class="form-title">Create Admin/Agent Account</h2>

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
          <input v-model="password" type="password" placeholder="Enter password" />
        </div>

        <div class="form-group">
          <label>Role:</label>
          <input v-if="user_role == 'admin'" v-model="role" type="text" disabled />
          <select v-else-if="user_role == 'root'" v-model="role">
            <option value="agent">agent</option>
            <option value="admin">admin</option>
          </select>
        </div>

        <div class="button-container">
          <button @click="createAgent">Create</button>
        </div>
      </div>
    </div>
  </div>
</template>


<script setup>
import { ref, onMounted, inject } from 'vue'
import { hostname } from '@/config.js'
import axios from 'axios'
import { useRouter } from 'vue-router';

const showToast = inject('showToast')
const API_BASE_URL = hostname + "/crm-api/v1"; // Define API_BASE_URL
// Form data
const firstName = ref('')
const lastName = ref('')
const email = ref('')
const password = ref('')
const role = ref('')
const user_role = ref('');

const router = useRouter();

// Watch for changes in localStorage
window.addEventListener('storage', (e) => {
  if (e.key === 'user_role') {
    user_role.value = e.newValue;
  }
});
onMounted(() => {
  user_role.value = localStorage.getItem('user_role');
  // Assign role immediately based on user_role
  if (user_role.value === 'admin') {
    role.value = 'agent'
  } else if (user_role.value === 'root') {
    role.value = 'admin'
  }
  else {
    role.value = 'unknown'
  }
});

const goBack = () => router.go(-1);

// Create user with validation
const createAgent = async () => {
  if (!firstName.value || !lastName.value || !email.value || !password.value) {
    showToast('error', 'Error', 'Please fill in all fields.')
    return;
  }
  if (password.value.length < 8) {
    showToast('error', 'Error', 'Password must be at least 8 characters long.')
    return;
  }
  const passwordRegex = /^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@$!%*?&])[A-Za-z\d@$!%*?&]{8,}$/;
  if (!passwordRegex.test(password.value)) {
    showToast('error', 'Error', 'Password must be at least 8 characters long, include at least 1 number, 1 lowercase letter, 1 uppercase letter, and 1 special character.');
    return;
  }
  if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email.value)) {
    showToast('error', 'Error', 'Please enter a valid email address.');
    return;
  }
  try {
    const payload = {
      first_name: firstName.value,
      last_name: lastName.value,
      email: email.value,
      password: password.value,
      user_role: role.value
    }

    const response = await axios.post(API_BASE_URL + "/users", payload)
    console.log('Agent Created:', response.data)
    showToast('success', 'Success', 'User created successfully!')
  } catch (error) {
    console.error('Error creating agent:', error)
    showToast('error', 'Error', 'Failed to create user.')
  }
}

</script>

<style scoped>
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

.button-container {
  text-align: center;
  margin-top: 1rem;
}

button {
  background-color: #C49A6C;
  color: white;
  border: none;
  padding: 0.75rem 1.5rem;
  font-size: 1rem;
  border-radius: 4px;
  cursor: pointer;
  width: 100%;
}

/* button:hover {
  background-color: #A6784F;
} */

.form-group input,
.form-group select {
  width: 100%;
  padding: 0.5rem;
  border: 1px solid #ccc;
  border-radius: 4px;
  font-size: 1rem;
}
</style>