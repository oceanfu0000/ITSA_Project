<template>
  <div class="auth-container mate-sc-regular">
    <h1>this is homepage</h1>
    <button @click="logout" class="custom-button logout-btn rounded-2">Logout</button>

    <p v-if="error" class="error">{{ error }}</p>

    <div v-if="userData" class="user-data">
      <h3>Authenticated User</h3>
      <pre>{{ userData }}</pre>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue';
import { useRouter } from 'vue-router';
import { jwtDecode } from 'jwt-decode';
import { hostname } from '@/config.js'; // Import hostname
import axios from 'axios'; // Import axios

const API_BASE_URL = hostname + "/crm-api/v1"; // Define API_BASE_URL

const userData = ref(null);
const error = ref(null);
const loading = ref(false);
const router = useRouter();

// Function to retrieve user role
async function fetchUserRole() {
  const userId = localStorage.getItem("user_id");
  if (!userId) {
    console.warn("No user_id in localStorage.");
    return;
  }

  const endpoint = `${API_BASE_URL}/users/profile`;
  console.log("Fetching user role from:", endpoint);

  try {
    const response = await axios.get(endpoint, {
      withCredentials: true,
    });

    const userInfo = response.data;
    console.log("🧑‍💼 User Info:", userInfo);

    localStorage.setItem("user_role", userInfo.user_role);
    console.log(`Role '${userInfo.user_role}' saved to localStorage.`);

  } catch (err) {
    console.error("Failed to fetch user role:", err);
  }
}


onMounted(async () => {
  console.log("🏠 /home mounted. Attempting to fetch OIDC token...");
  loading.value = true;

  try {
    const endpoint = `${API_BASE_URL}/get-oidc-data`;
    console.log("📡 Fetching from:", endpoint);

    const response = await axios.get(endpoint, {
      withCredentials: true,
    });

    console.log("✅ Fetch completed. Parsing response...");
    const data = response.data;
    console.log("📦 Raw data received:", data);
    console.log("🔍 OIDC token:", data?.oidc);

    if (data?.oidc && typeof data.oidc === "string" && data.oidc.length > 100) {
      const decoded = jwtDecode(data.oidc);
      console.log("🔓 Decoded JWT:", decoded);

      const userId = decoded.sub //|| decoded.username || decoded.email || "unknown-user";

      // Save to localStorage
      localStorage.setItem("oidc_token", data.oidc);
      localStorage.setItem("user_id", userId);
      localStorage.setItem("oidc_decoded", JSON.stringify(decoded));

      userData.value = decoded;
      console.log("✅ Stored user info.");

      // Fetch role after storing user_id
      await fetchUserRole();
      var user_role = localStorage.getItem("user_role");
      if (user_role == "agent") {
        console.log("agent role detected");
        router.push('/agent-dashboard');
      }
      else if (user_role == "admin") {
        console.log("admin role detected");
        router.push('/admin-dashboard');
      }
      else if (user_role == "root") {
        router.push('/root-login');
      }
      else {
        router.push('/login');
      }
    } else {
      console.warn("⚠️ Login incomplete or OIDC token not available.", data);
      router.push('/login');
    }
  } catch (err) {
    console.error("❌ Fetch failed:", err);
    error.value = "Unable to fetch login session.";
    router.push('/login');
  } finally {
    loading.value = false;
  }
});

function logout() {
  console.log("🚪 Logging out...");
  localStorage.clear();
  router.push('/login');
}
function delete_cookie(name) {
  document.cookie = name +'=; Path=/; Expires=Thu, 01 Jan 1970 00:00:01 GMT;';
  console.log("Deleted cookie:", name);
}

</script>



<style scoped>
.auth-container {
  text-align: center;
}

.error {
  color: red;
}

.user-data {
  margin-top: 20px;
  text-align: left;
  max-width: 600px;
  margin-inline: auto;
  background: #f9f9f9;
  padding: 1rem;
  border-radius: 4px;
}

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
