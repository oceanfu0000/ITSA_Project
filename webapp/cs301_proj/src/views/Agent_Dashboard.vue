<template>
  <div class="page-container mate-sc-regular">
    <div class="header-section">
      <h2 class="page-title">Agent Dashboard</h2>
    </div>

    <div class="section-header">
      <h3 class="section-title">Clients</h3>
    </div>

    
    <div class="table-container mb-4">
      <DataTable :headers="['client_UUID[hidden]', 'Name', 'Email', 'manager', 'DOB', 'gender', 'phone number', 'address', 'city', 'state', 'country', 'postal code', 'created datetime', 'creator', 'verified', 'Action']" :data="filteredClients"/>
    </div>

    <div class="section-header">
      <h3 class="section-title">Logs</h3>
    </div>

    <div class="table-container">
      <DataTable :headers="['action_by_full_name', 'log_type', 'date_time', 'action_table', 'crud_action', 'attribute_name', 'after_value', 'before_value', 'API_path', 'log_message', 'action_by_user_role', 'managed_by_user_id', 'managed_by_full_name']" :data="filteredLogs" />
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue';
import { useRouter } from 'vue-router';
import axios from 'axios';
import DataTable from '../components/DataTable.vue';
import { hostname } from '@/config.js'; // Import hostname
const API_BASE_URL = hostname + "/crm-api/v1"; // Define API_BASE_URL
const router = useRouter();
// Reactive state
const clients = ref([]);
const logs = ref([]);
// Computed property to filter clients
const filteredClients = computed(() => {
  return clients.value;
});
const filteredLogs = computed(() => {
  return logs.value;
});

// Helper function to add a client to the list
const addClientToList = (client_uuid,client_full_name,email,managed_full_name,date_of_birth,gender,phone,address,city,state,country,postal_code,created_datetime,created_full_name,verified) => {
  clients.value.push({
    id: client_uuid,
    Name: client_full_name,
    Email: email,
    ManagedBy: managed_full_name,
    date_of_birth: date_of_birth,
    gender: gender,
    phone: phone,
    address: address,
    city: city,
    state: state,
    country: country,
    postal_code: postal_code,
    created_datetime: created_datetime,
    created_full_name: created_full_name,
    verified: verified,
    Action: `<button class="view-button" func="view|/view-client-profile/${client_uuid}|${client_uuid}">
                <i class="bi bi-trash"></i> View
              </button>`
  });
};
const addLogToList = (action_by_full_name, log_type, date_time, action_table, crud_action, attribute_name, after_value, before_value, API_path, log_message, action_by_user_role, managed_by_user_id, managed_by_full_name) => {
  logs.value.push({
    action_by_full_name: action_by_full_name,
    log_type: log_type,
    date_time: date_time,
    action_table, action_table,
    crud_action: crud_action,
    attribute_name: attribute_name,
    after_value: after_value,
    before_value: before_value,
    API_path: API_path,
    log_message: log_message,
    action_by_user_role: action_by_user_role,
    managed_by_user_id: managed_by_user_id,
    managed_by_full_name: managed_by_full_name,
  });
};

// Function to retrieve all clients from the API
const retrieveAll = async () => {
  try {
    var response = await axios.get(`${API_BASE_URL}/clients`);
    response.data.forEach(element => {
      if (element.deleted === false) {
        addClientToList(
          element.client_uuid,
          element.client_full_name,
          element.email,
          element.managed_full_name,
          element.date_of_birth,
          element.gender,
          element.phone,
          element.address,
          element.city,
          element.state,
          element.country,
          element.postal_code,
          element.created_datetime,
          element.created_full_name,
          element.verified
        );
      }
    });
    response = await axios.get(API_BASE_URL + '/auditlogs/5');
    response.data.forEach(element => {
        addLogToList(
          element.action_by_full_name, 
          element.log_type, 
          element.date_time, 
          element.action_table, 
          element.crud_action, 
          element.attribute_name, 
          element.after_value, 
          element.before_value, 
          element.API_path, 
          element.log_message, 
          element.action_by_user_role, 
          element.managed_by_user_id, 
          element.managed_by_full_name
        );
      }
    );
  } catch (error) {
    console.error("Error retrieving clients:", error);
  }
};

// Function to refresh the client table
const refreshTable = () => {
  clients.value = [];
  logs.value = [];
  retrieveAll();
};

// Initialize data when component mounts
onMounted(() => {
  refreshTable();
});

const createClient = () => {
  router.push('/create-client');
};

const viewClientProfile = (clientId) => {
  router.push(`/open-client-profile/${clientId}`);
};

const editClient = (clientId) => {
  router.push(`/edit-client/${clientId}`);
};

</script>

<style scoped>
.page-container {
  padding: 1.5rem;
  min-height: 100vh;
}

.header-section {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 1.5rem;
}

.page-title {
  color: #800020;
  font-weight: 600;
  margin: 0;
}


.input-group-text {
  background-color: #f8f9fa;
  border-right: none;
}


.table-container {
  margin-bottom: 1rem;
}

.loading-text {
  text-align: center;
  padding: 2rem;
  color: #6c757d;
}

.no-results {
  text-align: center;
  padding: 2rem;
  color: #6c757d;
  background-color: #f8f9fa;
  border-radius: 4px;
}

.action-button {
  background-color: #800020;
  color: white;
  border: none;
  padding: 0.5rem 1.25rem;
  font-weight: 500;
  display: flex;
  align-items: center;
  transition: all 0.2s ease;
}

.action-button:hover {
  background-color: #600017;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.2);
}

/* Custom styles that will be applied to the DataTable's buttons through CSS */

:deep(.edit-button) {
  background-color: transparent;
  color: #ffc107;
  border: 1px solid #ffc107;
  border-radius: 4px;
  padding: 0.2rem 0.6rem;
  font-size: 0.8rem;
  transition: all 0.2s ease;
}

:deep(.edit-button:hover) {
  background-color: #ffc107;
  color: #212529;
}

:deep(.view-button) {
  background-color: transparent;
  color: #800020;
  border: 1px solid #800020;
  border-radius: 4px;
  padding: 0.2rem 0.6rem;
  font-size: 0.8rem;
  margin-right: 0.5rem;
  transition: all 0.2s ease;
}

:deep(.view-button:hover) {
  background-color: #600017;
  color: white;
}
</style>