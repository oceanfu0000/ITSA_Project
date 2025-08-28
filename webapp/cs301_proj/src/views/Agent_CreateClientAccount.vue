<template>
  <div class="page-container mate-sc-regular">
    <!-- Row for Back Button -->
    <div class="row justify-content-start mb-3">
      <div class="col-auto">
        <button @click="goBack" class="btn-back">← Back</button>
      </div>
    </div>

    <div class="form-container">
      <h2 class="form-title">Create New Account</h2>


      <div class="columns-container">
        <!-- Left Column -->
        <div class="column">
          <!-- <div class="form-group">
            <label>Account ID:</label>
            <input type="text" class="form-control" disabled>
          </div> -->

          <!-- <div class="form-group">
            <label>Client ID:</label>
            <input v-model="clientId" type="text" placeholder="Enter existing client ID" :readonly="!!paramClientId" />
          </div> -->

          <!-- Update the clientId input field to be a dropdown -->
          <div class="form-group">
            <label>Client:</label>

            <select v-model="clientId" :disabled="!!paramClientId">
              <option v-if="paramClientId" :value="paramClientId">
                {{ paramClientName || paramClientId }}
              </option>
              <option v-for="client in clients" :key="client.client_uuid" v-show="client.client_uuid !== paramClientId"
                :value="client.client_uuid">
                {{ client.first_name }} {{ client.last_name }}
              </option>
            </select>
          </div>


          <div class="form-group">
            <label>Account Type:</label>
            <select v-model="accountType">
              <option v-for="type in accountTypeOptions" :key="type.id" :value="type.type">
                {{ type.type }}
              </option>
            </select>
          </div>

          <div class="form-group">
            <label>Account Status:</label>
            <select v-model="accountStatus">
              <option v-for="status in accountStatusOptions" :key="status.id" :value="status.status">
                {{ status.status }}
              </option>
              <option v-if="accountStatusOptions.length === 0" value="Active">Active</option>
            </select>
          </div>
        </div>

        <!-- Right Column -->
        <div class="column">
          <!-- <div class="form-group">
            <label>Opening Date:</label>
            <input v-model="openingDate" type="date" />
          </div> -->

          <div class="form-group">
            <label>Initial Deposit:</label>
            <input v-model="initialDeposit" type="number" placeholder="Enter amount" />
          </div>

          <div class="form-group">
            <label>Currency:</label>
            <select v-model="currency">
              <option v-for="curr in currencyOptions" :key="curr.id" :value="curr.code">
                {{ curr.code }} - {{ curr.name }}
              </option>
            </select>
          </div>

          <div class="form-group">
            <label>Branch:</label>
            <select v-model="branchId">
              <option v-for="branch in branchOptions" :key="branch.branch_id" :value="branch.branch_id">
                {{ branch.branch }}
              </option>
            </select>
          </div>
        </div>
      </div>

      <!-- Create Button -->
      <div class="button-container">
        <button @click="createClientAccount">Create Account</button>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, inject } from 'vue'
import { useRoute } from 'vue-router'
import axios from 'axios'
import { hostname } from '@/config.js'
import { useRouter } from 'vue-router'


const showToast = inject('showToast')

const router = useRouter();
const route = useRoute()
const paramClientId = route.params.uuid || ''
const paramClientName = ref('')

// Reactive form fields
const clientId = ref(paramClientId)
const accountType = ref('Savings')
const accountStatus = ref('Active')
const openingDate = ref('')
const initialDeposit = ref('')
const currency = ref('SGD')
const branchId = ref('')

// To store options for dropdowns
const accountStatusOptions = ref([])
const accountTypeOptions = ref([])
const currencyOptions = ref([])
const branchOptions = ref([])

const clients = ref([])

const API_BASE_URL = hostname + "/crm-api/v1"

const goBack = () => router.go(-1);


// Fetch account statuses from API
async function fetchAccountStatuses() {
  try {
    const response = await axios.get(`${API_BASE_URL}/account_statuses`)
    accountStatusOptions.value = response.data
    console.log("Fetched Account Statuses:", response.data)
  } catch (error) {
    console.error('Failed to fetch account statuses:', error)
  }
}

// Fetch account types from API
async function fetchAccountTypes() {
  try {
    const response = await axios.get(`${API_BASE_URL}/account_types`)
    accountTypeOptions.value = response.data
    console.log("Fetched Account Types:", response.data)
  } catch (error) {
    console.error('Failed to fetch account types:', error)
  }
}

// Fetch currencies from API
async function fetchCurrencies() {
  try {
    const response = await axios.get(`${API_BASE_URL}/currencies`)
    currencyOptions.value = response.data
    console.log("Fetched Currencies:", response.data)
  } catch (error) {
    console.error('Failed to fetch currencies:', error)
  }
}

// Fetch branches from API
async function fetchBranches() {
  try {
    const response = await axios.get(`${API_BASE_URL}/branches`)
    branchOptions.value = response.data
    console.log("Fetched Branches:", response.data)
  } catch (error) {
    console.error('Failed to fetch branches:', error)
  }
}

// Create account function
async function createClientAccount() {
  // Validation
  if (!clientId.value || !accountType.value || !accountStatus.value || !initialDeposit.value || !currency.value || !branchId.value) {
    showToast('error', 'Error', 'Please fill in all fields.')
    return
  }

  if (isNaN(initialDeposit.value) || parseFloat(initialDeposit.value) <= 0) {
    showToast('error', 'Error', 'Initial deposit must be a valid positive number.')
    return
  }

  const currentDate = new Date()
  const openingDateValue = new Date(openingDate.value)
  if (openingDateValue > currentDate) {
    showToast('error', 'Error', 'Opening date cannot be in the future.')
    return
  }

  const accountData = {
    client_uuid: clientId.value || "8793d5b4-8f08-48ca-8758-0d2408966668",
    type: accountType.value,
    status: accountStatus.value,
    initial_deposit: parseFloat(initialDeposit.value),
    currency_code: currency.value,
    branch_id: parseInt(branchId.value)
  }

  try {
    console.log("Creating Account:", accountData)
    const response = await axios.post(`${API_BASE_URL}/accounts`, accountData, {
      headers: { 'Content-Type': 'application/json' }
    })
    console.log("API Response:", response.data)
    showToast('success', 'Success', 'Account created successfully!')
  } catch (error) {
    console.error("Error creating account:", error.response?.data || error.message)
    showToast('error', 'Error', 'Failed to create account. Please try again.')
  }
}

// conver paramClientId to clientName
const fetchClientDetails = async (uuid) => {
  try {
    const response = await axios.get(`${API_BASE_URL}/clients/${uuid}`)
    if (response.data) {
      paramClientName.value = `${response.data.first_name} ${response.data.last_name}`
    }
  } catch (error) {
    console.error('Failed to fetch client details:', error)
  }
}

const getClientList = async () => {
  try {
    const res = await axios.get(`${API_BASE_URL}/clients`);
    clients.value = res.data;
  } catch (err) {
    console.error("Error fetching clients:", err);
  }
};


// Run on component mount
onMounted(async () => {
  try {
    const response = await axios.get(`${API_BASE_URL}/health`)
    console.log("API Health Check:", response.data)
    // Fetch data for dropdowns
    await fetchAccountStatuses()
    await fetchAccountTypes()
    await fetchCurrencies()
    await fetchBranches()
    await getClientList()

    if (paramClientId) {
      await fetchClientDetails(paramClientId)
    }

  } catch (err) {
    console.error("Health Check Failed:", err)
  }
})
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

/* Fixed the class name by adding the dot */
.page-container {
  display: flex;
  flex-direction: column;
  align-items: center;
  min-height: 100vh;
  padding: 2rem;
  width: calc(100% - 175px); /* Adjust based on sidebar width */
  margin-left: auto; /* Push content away from sidebar */
}

/* This positions the back button to the left side above the form */
.row.justify-content-start {
  width: 800px; /* Match form width */
  margin-bottom: 1rem;
  align-self: center;
}

@media (max-width: 768px) {
  .row.justify-content-start {
    width: 90%; /* Match form width at smaller screens */
  }
}


/* .page-container {
  display: flex;
  justify-content: center;
  align-items: center;
  min-height: 100vh;
  padding: 2rem;
} */

.form-container {
  width: 800px;
  padding: 2rem;
  border: 1px solid #ddd;
  box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
  border-radius: 4px;
  background-color: #FAF3E0;
}

.form-title {
  text-align: center;
  margin-bottom: 1.5rem;
  font-size: 1.5rem;
  color: #800020;
  font-weight: 700;
  letter-spacing: 0.5px;
}

.columns-container {
  display: flex;
  gap: 1.5rem;
  margin-bottom: 1rem;
}

.column {
  flex: 1;
}

.form-group {
  margin-bottom: 1rem;
}

.form-group label {
  display: block;
  margin-bottom: 0.5rem;
  font-weight: 500;
  color: #212121;
}

.form-group input,
.form-group select {
  width: 100%;
  padding: 0.75rem 1rem;
  border: 1px solid rgba(0, 0, 0, 0.1);
  border-radius: 4px;
  font-size: 1rem;
  transition: all 0.2s ease;
}

.form-display {
  width: 100%;
  padding: 0.75rem 1rem;
  border: 1px solid rgba(0, 0, 0, 0.1);
  border-radius: 4px;
  font-size: 1rem;
  background-color: #F7F2E5;
  margin: 0;
}

.form-group input:focus,
.form-group select:focus {
  outline: none;
  border-color: #800020;
  box-shadow: 0 0 0 3px rgba(128, 0, 32, 0.1);
}

.form-control:disabled {
  background-color: #F7F2E5;
}

.button-container {
  text-align: center;
  margin-top: 1.5rem;
}

button {
  background-color: #800020;
  color: white;
  border: none;
  padding: 0.75rem 1.5rem;
  font-size: 1rem;
  border-radius: 4px;
  cursor: pointer;
  width: 100%;
  font-weight: 500;
  transition: all 0.2s ease;
}

/* button:hover {
  background-color: #600018;
} */

/* Responsive layout for smaller screens */
@media (max-width: 768px) {
  .form-container {
    width: 90%;
  }

  .columns-container {
    flex-direction: column;
    gap: 0;
  }
}
</style>