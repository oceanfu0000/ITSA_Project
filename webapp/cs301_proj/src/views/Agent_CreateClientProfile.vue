<template>
  <div class="page-container mate-sc-regular">
    <div class="form-container">
      <h2 class="form-title">Create Client Details</h2>

      <div class="columns-container">
        <!-- Left Column -->
        <div class="column">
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
            <label>Phone:</label>
            <input v-model="phone" type="text" placeholder="Enter phone number" />
          </div>

          <div class="form-group">
            <label>Date of Birth:</label>
            <input v-model="dob" type="date" />
          </div>

          <div class="form-group">
            <label>Gender:</label>
            <select v-model="gender">
              <option value="">Select Gender</option>
              <option value="Male">Male</option>
              <option value="Female">Female</option>
              <option value="Other">Other</option>
            </select>
          </div>
        </div>

        <!-- Right Column -->
        <div class="column">
          <div class="form-group">
            <label>Address:</label>
            <input v-model="address" type="text" placeholder="Enter address" />
          </div>

          <div class="form-group">
            <label>City:</label>
            <input v-model="city" type="text" placeholder="Enter city" />
          </div>

          <div class="form-group">
            <label>State:</label>
            <input v-model="state" type="text" placeholder="Enter state" />
          </div>

          <div class="form-group">
            <label>Country:</label>
            <input v-model="country" type="text" placeholder="Enter country" />
          </div>

          <div class="form-group">
            <label>Postal Code:</label>
            <input v-model="postalCode" type="text" placeholder="Enter postal code" />
          </div>
        </div>
      </div>

      <!-- Create Button -->
      <div class="button-container">
        <button @click="createClient">Create</button>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, inject } from 'vue'
import { hostname } from '@/config.js'
import axios from 'axios'
const showToast = inject('showToast')

// Form data
const firstName = ref('')
const lastName = ref('')
const email = ref('')
const phone = ref('')
const dob = ref('')
const gender = ref('')
const address = ref('')
const city = ref('')
const state = ref('')
const country = ref('')
const postalCode = ref('')

const API_BASE_URL = hostname + "/crm-api/v1"

// Get the user_id from localStorage
const userId = localStorage.getItem('user_id')

// Create client with validation
const createClient = async () => {

  const alphabetOnly = /^[A-Za-z\s]+$/
  const phonePattern = /^\+?\d{10,15}$/
  const postalPattern = /^[A-Za-z0-9\s\-]{4,10}$/

  // Validate required fields
  if (
    !firstName.value ||
    !lastName.value ||
    !email.value ||
    !phone.value ||
    !dob.value ||
    !gender.value ||
    !address.value ||
    !city.value ||
    !state.value ||
    !country.value ||
    !postalCode.value
  ) {
    showToast('error', 'Error', 'Please fill in all fields.')
    return
  }

  // First/Last name: alphabet only, 2 to 50 chars
  const validateName = (name) =>
  name.length >= 2 && name.length <= 50 && alphabetOnly.test(name)

  if (!validateName(firstName.value)) {
    showToast('error', 'Error', "First name must be 2-50 characters long and contain only letters and spaces.")
    return
  }

  if (!validateName(lastName.value)) {
    showToast('error', 'Error', "Last name must be 2-50 characters long and contain only letters and spaces.")
    return
  }

  // Validate email format
  if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email.value)) {
    showToast('error', 'Error', "Please enter a valid email address.")
    return
  }

    // Phone format
    if (!phonePattern.test(phone.value)) {
    showToast('error', 'Error', "Phone number must be 10 to 15 digits and in a valid format (e.g., +1234567890).")
    return
  }

  // Validate date of birth
  const currentDate = new Date()
  const dobDate = new Date(dob.value)

  if (dobDate >= currentDate) {
    showToast('error', 'Error', "Date of birth must be before the current date.")
    return
  }

  const monthDiff = currentDate.getMonth() - dobDate.getMonth()
  const dayDiff = currentDate.getDate() - dobDate.getDate()
  const yearDiff = currentDate.getFullYear() - dobDate.getFullYear()
  const actualAge = monthDiff < 0 || (monthDiff === 0 && dayDiff < 0) ? yearDiff - 1 : yearDiff

  if (actualAge < 18 || actualAge > 100) {
    showToast('error', 'Error', "Client must be between 18 and 100 years old.")
    return
  }

  // Address: 5 to 100 chars
  if (address.value.length < 5 || address.value.length > 100) {
    showToast('error', 'Error', "Address must be between 5 to 100 characters.")
    return
  }

  // City/State/Country: alphabet only, 2 to 50 chars
  const validateLocation = (location) =>
  location.length >= 2 && location.length <= 50 && alphabetOnly.test(location)

  if(!validateLocation(city.value)) {
    showToast('error', 'Error', "City must be 2 to 50 characters long and alphabets only.")
    return
  }
  
  if(!validateLocation(state.value)) {
    showToast('error', 'Error', "State must be 2 to 50 characters long and alphabets only.")
    return
  }

  if(!validateLocation(country.value)) {
    showToast('error', 'Error', "Country must be 2 to 50 characters long and alphabets only.")
    return
  }

  // Postal Code: 4 to 10 chars, alphanumeric format
  if (!postalPattern.test(postalCode.value)) {
    showToast('error', 'Error', "Postal code must be 4 to 10 characters and match valid format.")
    return
  }
  

  try {
    const payload = {
      first_name: firstName.value,
      last_name: lastName.value,
      email: email.value,
      phone: phone.value,
      date_of_birth: dob.value,
      gender: gender.value,
      address: address.value,
      city: city.value,
      state: state.value,
      country: country.value,
      postal_code: postalCode.value,
      created_by_user_uuid: userId,
      managed_by_user_uuid: userId
    }

    const response = await axios.post(`${API_BASE_URL}/clients`, payload, {
      headers: { 'Content-Type': 'application/json' }
    })
    
    console.log('Client Created:', response.data)
    showToast('success', 'Success', 'Client account created successfully!')
  } catch (error) {
    console.error('Error creating client:', error.response?.data || error.message)
    showToast('error', 'Error', 'Failed to create client. Please try again.')
  }
}
</script>

<style scoped>
.page-container {
  display: flex;
  justify-content: center;
  align-items: center;
  min-height: 100vh;
  /* background-color: #FAF3E0; */
  padding: 2rem;
}

.form-container {
  width: 800px;
  padding: 2rem;
  border: 1px solid #ddd;
  box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
  background-color: #FAF3E0;
  border-radius: 4px;
}

.form-title {
  text-align: center;
  margin-bottom: 1.5rem;
  font-size: 1.5rem;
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

.form-group input:focus,
.form-group select:focus {
  outline: none;
  box-shadow: 0 0 0 3px rgba(30, 144, 255, 0.3);
}

.button-container {
  text-align: center;
  margin-top: 1.5rem;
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
  font-weight: 500;
  transition: all 0.2s ease;
}

button:hover {
  background-color: #A6784F;
}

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