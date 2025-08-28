<template>
  <div class="flex items-center justify-center h-screen bg-gray-100 mate-sc-regular">
    <div class="bg-white p-8 rounded-xl shadow-md w-full max-w-md">
      <h2 class="text-2xl font-bold mb-6 text-center">Login</h2>

      <form @submit.prevent="redirectToOIDC">
        <button
          type="submit"
          class="custom-button w-full bg-blue-600 hover:bg-blue-700 font-semibold py-2 px-4 rounded-xl transition duration-200 rounded-2"
          :disabled="loading"
        >
          {{ loading ? "Logging in..." : "Sign in with OIDC" }}
        </button>
      </form>

      <p v-if="error" class="text-red-600 mt-4 text-center">{{ error }}</p>

      <div v-if="userData" class="mt-6 text-sm text-gray-700 bg-gray-50 p-4 rounded-lg overflow-auto">
        <pre>{{ userData }}</pre>
      </div>
    </div>
  </div>
</template>

<script>
import axios from 'axios';

export default {
  name: "Login",
  data() {
    return {
      loading: false,
      error: null,
      userData: null,
    };
  },
  async mounted() {
    console.log("🔍 Vue mounted. Attempting to fetch OOID...");

    this.loading = true;
    this.error = null;
    this.loading = false;
    // try {
    //   const endpoint = "https://www.itsag1t3.com/crm-api/v1/get-oidc-data";
    //   console.log("📡 Fetching from:", endpoint);

    //   const response = await axios.post(endpoint, {
    //     username: username.value,
    //     password: password.value
    //   });

    //   console.log("✅ Fetch completed. Parsing response...");
    //   const data = response.data;
    //   console.log("📦 Response data:", data);

    //   if (data && data.ooid) {
    //     console.log("🎉 OOID found! Saving to localStorage...");

    //     localStorage.setItem("ooid_token", data.ooid);
    //     localStorage.setItem("oidc_full_response", JSON.stringify(data));
    //     this.userData = JSON.stringify(data, null, 2);

    //     console.log("🔁 Redirecting to dashboard in 1 second...");
    //     setTimeout(() => {
    //       this.$router.push({ name: "Dashboard" });
    //     }, 1000);
    //   } else {
    //     console.warn("⚠️ Login incomplete or OOID token not available.", data);
    //   }
    // } catch (err) {
    //   console.error("❌ Fetch failed:", err);
    //   this.error = "Unable to fetch login session.";
    // } finally {
    //   this.loading = false;
    // }
  },
  methods: {
    redirectToOIDC() {
      console.log("🔐 Redirecting to OIDC login...");
      window.location.href = "https://www.itsag1t3.com/crm-api/v1/login";
    },
  },
};
</script>

<style>

.custom-button {
  background-color: #800020;
  color: #FAF3E0;
}
.custom-button:hover {
  background-color: #FAF3E0;
  color: black;
  transition: all 0.2s ease;

}
</style>
