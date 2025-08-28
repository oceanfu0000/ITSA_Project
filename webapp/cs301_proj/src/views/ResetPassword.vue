<template>
    <div class="container d-flex justify-content-center align-items-center vh-100 mate-sc-regular">
      <div class="form-box p-4 border rounded shadow">
        <!-- Back Button -->
        <button class="btn btn-secondary mb-3" @click="goBack">Back</button>
  
        <h2 class="text-center mb-4">Reset Password</h2>
  
        <!-- Form Fields -->
        <div class="mb-3">
          <label class="form-label">Email:</label>
          <input v-model="email" type="email" class="form-control" placeholder="Enter your email" />
        </div>
  
        <div class="mb-3">
          <label class="form-label">New Password:</label>
          <input v-model="newPassword" type="password" class="form-control" placeholder="Enter new password" />
        </div>
  
        <div class="mb-3">
          <label class="form-label">Confirm Password:</label>
          <input v-model="confirmPassword" type="password" class="form-control" placeholder="Confirm new password" />
        </div>
  
        <p v-if="errorMsg" class="text-danger">{{ errorMsg }}</p>
  
        <!-- Reset Password Button -->
        <div class="text-center">
          <button class="btn btn-success w-100" @click="resetPassword">Reset Password</button>
        </div>
      </div>
    </div>
  </template>
  
  <script setup>
  import { ref, inject } from 'vue';
  import { useRouter } from 'vue-router';
  const showToast = inject('showToast');
  
  const router = useRouter();
  const email = ref('');
  const newPassword = ref('');
  const confirmPassword = ref('');
  
  // Function to handle reset password logic
  const resetPassword = () => {
    if ( !email.value || !newPassword.value || !confirmPassword.value) {
      showToast('error', 'Error', 'Please fill in all fields!');
      return;
    }
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email.value)) {
      showToast('error', 'Error', 'Please enter a valid email address.');
      return;
    }
    const passwordRegex = /^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@$!%*?&])[A-Za-z\d@$!%*?&]{8,}$/;
    if (!passwordRegex.test(newPassword.value)) {
      showToast('error', 'Error', 'Password must be at least 8 characters long, include at least 1 number, 1 lowercase letter, 1 uppercase letter, and 1 special character.');
      return;
    }
    if (newPassword.value !== confirmPassword.value) {
      showToast('error', 'Error', 'Passwords do not match!');
      return;
    }
  
    console.log("Password Reset Requested:", {
      email: email.value,
      newPassword: newPassword.value,
    });
  
    showToast('success', 'Success', 'Password reset successful!');
  };
  
  // Function to go back to the previous page
  const goBack = () => {
    router.go(-1);
  };
  </script>
  
  <style scoped>
  .form-box {
    width: 400px;
    background: white;
  }
  
  .container {
    background-color: #f8f9fa;
  }
  </style>
