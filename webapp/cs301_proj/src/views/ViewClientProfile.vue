<template>
  <div class="page-container mate-sc-regular">
    <div class="header-section">
      <button @click="goBack" class="btn-back me-3">← Back</button>
      <h2 class="page-title">Edit Client Profile</h2>
    </div>

    <!-- Profile Details Section -->
    <div class="section-header">
      <h3 class="section-title">Client Information</h3>
    </div>

    <div class="table-container">
      <div class="profile-form">
        <div class="row">
          <!-- Column 1 -->
          <div class="col">
            <div class="mb-3">
              <label class="form-label">First Name:</label>
              <input v-model="firstName" class="form-control" placeholder="Enter first name" />
            </div>

            <div class="mb-3">
              <label class="form-label">Last Name:</label>
              <input v-model="lastName" class="form-control" placeholder="Enter last name" />
            </div>

            <div class="mb-3">
              <label class="form-label">Date of Birth:</label>
              <input type="date" v-model="dob" class="form-control" />
            </div>

            <div class="mb-3">
              <label class="form-label">Gender:</label>
              <select v-model="gender" class="form-control">
                <option value="">Select gender</option>
                <option value="Male">Male</option>
                <option value="Female">Female</option>
                <option value="Other">Other</option>
                <option value="Prefer not to say">Prefer not to say</option>
              </select>
            </div>

            <div class="mb-3">
              <label class="form-label">Documents Verified:</label>
              <input :value="verified ? 'Yes' : 'No'" class="form-control" disabled />
            </div>
          </div>

          <!-- Column 2 -->
          <div class="col">
            <div class="mb-3">
              <label class="form-label">Email:</label>
              <input type="email" v-model="email" class="form-control" placeholder="Enter email" />
            </div>
            <div class="mb-3">
              <label class="form-label">Phone:</label>
              <input type="tel" v-model="phone" class="form-control" placeholder="Enter phone" />
            </div>
            <div class="mb-3">
              <label class="form-label">Created At:</label>
              <input v-model="createdDatetime" class="form-control" disabled />
            </div>
            <div class="mb-3">
              <label class="form-label">Created By Agent:</label>
              <input v-model="createdFullName" class="form-control" disabled />
            </div>



            <!-- Dropdown -->
            <div class="mb-3">
              <label class="form-label">Managed By Agent:</label>

              <select v-model="managedByUserUuid" class="form-control"
                @change="console.log('Selected managed_by_user_uuid:', managedByUserUuid)">

                <!-- Show currently assigned agent as the first option if available -->
                <option v-if="managedFullName" :value="managedByUserUuid">
                  {{ managedFullName }}
                </option>

                <!-- List all available agents from users array, excluding current agent -->
                <option v-for="user in users" :key="user.user_uuid" v-show="user.user_uuid !== managedByUserUuid"
                  :value="user.user_uuid">
                  {{ user.first_name }} {{ user.last_name }}
                </option>
              </select>
            </div>

          </div>



          <!-- Column 3 -->
          <div class="col">
            <div class="mb-3">
              <label class="form-label">Address:</label>
              <input v-model="address" class="form-control" placeholder="Enter address" />
            </div>
            <div class="mb-3">
              <label class="form-label">City:</label>
              <input v-model="city" class="form-control" placeholder="Enter city" />
            </div>
            <div class="mb-3">
              <label class="form-label">State:</label>
              <input v-model="state" class="form-control" placeholder="Enter state" />
            </div>
            <div class="mb-3">
              <label class="form-label">Country:</label>
              <input v-model="country" class="form-control" placeholder="Enter country" />
            </div>
            <div class="mb-3">
              <label class="form-label">Postal Code:</label>
              <input v-model="postalCode" class="form-control" placeholder="Enter postal code" />
            </div>
          </div>
        </div>

        <div class="form-actions d-flex justify-content-between">
          <!-- Delete with modal for delete confirmation -->
          <button v-if="userRole === 'agent'" class="action-button rounded-2" @click="showDeleteClientModal = true"
            type="button">
            Delete Client
          </button>

          <div class="d-flex gap-2">
            <button class="action-button rounded-2" @click="showDocumentsModal = true">
              View Documents
            </button>

            <button v-if="userRole === 'agent'" class="action-button rounded-2" @click="updateClientDetails">
              Save Changes
            </button>
          </div>
        </div>
      </div>
    </div>

    <!-- Associated Accounts Section -->
    <div class="section-header">
      <h3 class="section-title">Associated Accounts</h3>
    </div>

    <div class="d-flex justify-content-end mb-3">
      <RouterLink :to="`/create-client-account/${clientUuid}`" class="action-button rounded-2">
        Create Account
      </RouterLink>
    </div>

    <div class="table-container">
      <DataTable :headers="['Account UUID[hidden]', 'Client UUID[hidden]', 'client name', 'type', 'initial deposit', 'opening datetime', 'currency code', 'branch id', 'branch name', 'manager', 'status', 'Action']" :data="filteredAccounts" />
    </div>

    <div class="section-header">
      <h3 class="section-title">Emails</h3>
    </div>

    <div class="table-container">
      <DataTable :headers="['action_by_full_name', 'log_type[hidden]', 'sent datetime', 'action_table[hidden]', 'crud_action[hidden]', 'attribute_name[hidden]', 'sending?', 'delivered?', 'API_path[hidden]', 'log_message', 'action_by_user_role[hidden]', 'managed_by_user_id[hidden]', 'managed_by_full_name[hidden]']" :data="filteredEmails" />
    </div>
    <div class="session-info">
      <strong>Client UUID:</strong> {{ clientUuid }}
    </div>
  </div>

  <!-- Delete Modal -->
  <div class="modal fade show" tabindex="-1" style="display: block;" v-if="showDeleteClientModal">
    <div class="modal-dialog modal-dialog-centered">
      <div class="modal-content">
        <div class="modal-header">
          <h5 class="modal-title text-danger">Confirm Delete</h5>
          <button type="button" class="btn-close" @click="showDeleteClientModal = false"></button>
        </div>
        <div class="modal-body">
          <p>Are you sure you want to delete this client profile? This action will mark the client as deleted.</p>
        </div>
        <div class="modal-footer">
          <button type="button" class="btn btn-secondary" @click="showDeleteClientModal = false">
            Cancel
          </button>
          <button type="button" class="btn btn-danger" @click="confirmClientDeletion">
            Yes, Delete Client
          </button>
        </div>
      </div>
    </div>
  </div>
  <div class="modal-backdrop fade show" v-if="showDeleteClientModal"></div>

  <ClientDocumentsModal :show="showDocumentsModal" :client-uuid="clientUuid" v-model:verified="verified"
    @close="showDocumentsModal = false" />
</template>

<script setup>
import { ref, computed, onMounted, inject } from 'vue';
import { useRoute, useRouter } from 'vue-router';
import axios from 'axios';
import DataTable from '../components/DataTable.vue';
import ClientDocumentsModal from '@/components/client-documents-modal.vue';
import { hostname } from '@/config.js';
const showToast = inject('showToast');

const API_BASE_URL = hostname + "/crm-api/v1";

const router = useRouter();
const route = useRoute();
const uuid = route.params.uuid;

const showDocumentsModal = ref(false);
const showDeleteClientModal = ref(false);
const userRole = ref(localStorage.getItem("user_role"));

const clientUuid = ref('');
const firstName = ref('');
const lastName = ref('');
const dob = ref('');
const gender = ref('');
const email = ref('');
const phone = ref('');
const address = ref('');
const city = ref('');
const state = ref('');
const country = ref('');
const postalCode = ref('');
const createdDatetime = ref('');
const createdByUserUuid = ref('');
const createdFullName = ref('');
const managedByUserUuid = ref('');
const managedFullName = ref('');
const deleted = ref(false);
const verified = ref(false);
const accounts = ref([]);
const emails = ref([]);
const users = ref([]);


const goBack = () => router.push('/view-all-clients');


const updateClientDetails = async () => {
  try {
    const clientData = {
      first_name: firstName.value,
      last_name: lastName.value,
      date_of_birth: dob.value,
      gender: gender.value,
      email: email.value,
      phone: phone.value,
      address: address.value,
      city: city.value,
      state: state.value,
      country: country.value,
      postal_code: postalCode.value,
      managed_by_user_uuid: managedByUserUuid.value
    };

    console.log(clientData, "selected agent")

    const response = await axios.put(`${API_BASE_URL}/clients/${uuid}`, clientData);

    console.log("PUT response:", response.data);

    showToast('success', 'Success', 'Client details updated successfully')
  } catch (err) {
    console.error("Error updating client details:", err);
    showToast('error', 'Error', 'Error updating client details');
  }
};

const confirmClientDeletion = async () => {
  deleted.value = true;
  try {
    await axios.delete(`${API_BASE_URL}/clients/${uuid}`);
    showToast('success', 'Success', 'Client deleted successfully');
    router.push('/view-all-clients');
  } catch (err) {
    console.error("Error deleting client:", err);
    showToast('error', 'Error', 'Failed to delete client');
  } finally {
    showDeleteClientModal.value = false;
    deleted.value = false;
  }
};

const addEmailToList = (action_by_full_name, log_type, date_time, action_table, crud_action, attribute_name, after_value, before_value, API_path, log_message, action_by_user_role, managed_by_user_id, managed_by_full_name) => {
  emails.value.push({
    action_by_full_name: action_by_full_name,
    log_type: log_type,
    date_time: date_time,
    action_table: action_table,
    crud_action: crud_action,
    attribute_name: attribute_name,
    before_value: before_value,
    after_value: after_value,
    API_path: API_path,
    log_message: log_message,
    action_by_user_role: action_by_user_role,
    managed_by_user_id: managed_by_user_id,
    managed_by_full_name: managed_by_full_name,
  });
};

  
const addAccountToList = (account_uuid, client_uuid, client_full_name, type, initial_deposit, opening_date, currency_code, branch_id, branch, agent_full_name, status) => {
  accounts.value.push({
    id: account_uuid,
    client_uuid: client_uuid,
    client_full_name: client_full_name,
    type: type,
    initial_deposit: initial_deposit,
    opening_date: opening_date,
    currency_code: currency_code,
    branch_id: branch_id,
    branch: branch,
    agent_full_name: agent_full_name,
    status: status,
    Action: `<button class="view-button" func="view|/view-account-details/${account_uuid}|${account_uuid}">View</button>`
  });
};

const retrieveAll = async () => {
  try {
    var response = await axios.get(`${API_BASE_URL}/accounts/byclientid/${uuid}`);
    if (response.status == 200)
    {
      for (const element of response.data) {
        addAccountToList(element.account_uuid, element.client_uuid, element.client_full_name, element.type, element.initial_deposit, element.opening_date, element.currency_code, element.branch_id, element.branch, element.agent_full_name, element.status);
      }
    }
  } catch (error) {
    //console.error("Error retrieving accounts:", error);
  }
  try {
    response = await axios.get(`${API_BASE_URL}/auditlogs/email/${uuid}/50`);
    if (response.status == 200)
    {
      for (const element of response.data) {
        addEmailToList(element.action_by_full_name,element.log_type,element.date_time,element.action_table,element.crud_action,element.attribute_name,element.after_value,element.before_value,element.API_path,element.log_message,element.action_by_user_role,element.managed_by_user_id,element.managed_by_full_name);
      }
    }
  } catch (error) {
    //console.error("Error retrieving emails:", error);
  }
  
};

const refreshTable = () => {
  accounts.value = [];
  emails.value = [];
  retrieveAll();
};


const getUserList = async () => {
  try {
    const res = await axios.get(`${API_BASE_URL}/users/getAgentDropdown`);
    users.value = res.data;
  } catch (err) {
    console.error("Error fetching users:", err);
  }
};

const filteredAccounts = computed(() => {
  return accounts.value;
});
const filteredEmails = computed(() => {
  return emails.value;
});
onMounted(async () => {
  try {
    const res = await axios.get(`${API_BASE_URL}/clients/${uuid}`);
    const client = res.data;

    clientUuid.value = client.client_uuid || '';
    firstName.value = client.first_name || '';
    lastName.value = client.last_name || '';
    dob.value = client.date_of_birth || '';
    gender.value = client.gender || '';
    email.value = client.email || '';
    phone.value = client.phone || '';
    address.value = client.address || '';
    city.value = client.city || '';
    state.value = client.state || '';
    country.value = client.country || '';
    postalCode.value = client.postal_code || '';
    createdDatetime.value = client.created_datetime || '';
    createdByUserUuid.value = client.created_by_user_uuid || '';
    createdFullName.value = client.created_full_name || '';
    managedFullName.value = client.managed_full_name || '';
    managedByUserUuid.value = client.managed_by_user_uuid || '';
    deleted.value = client.deleted;
    verified.value = client.verified;

    await getUserList();
    refreshTable();
  } catch (err) {
    console.error("Error fetching client detail:", err);
    showToast('error', 'Error', 'Error loading client detail');
  }
});
</script>


<style scoped>
/* Header */
.header-section {
  display: flex;
  align-items: center;
  margin-bottom: 1.5rem;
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

/* Page layout */
.page-container {
  padding: 1.5rem;
  min-height: 100vh;
  max-width: 75%;
  margin: 0 auto;
}

/* .header-section {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 1.5rem;
} */

.page-title {
  color: #800020;
  font-weight: 600;
  margin: 0;
}

.section-header {
  margin-bottom: 1rem;
}

.section-title {
  color: #555;
  font-weight: 500;
  margin: 0;
}

/* Table styles */
.table-container {
  margin-bottom: 1.5rem;
  overflow-x: auto;
  box-shadow: 0 2px 10px rgba(0, 0, 0, 0.1);
  border-radius: 4px;
  background-color: #FAF3E0;
}

.data-table {
  width: 100%;
  border-collapse: collapse;
}

.data-table th {
  text-align: center;
  padding: 10px;
  font-weight: 600;
  border: 1px solid #dee2e6;
}

.data-table td {
  text-align: left;
  padding: 8px 10px;
  border: 1px solid #dee2e6;
}

.data-table tr:hover {
  background-color: #f8f9fa;
}

/* Form styles */
.profile-form {
  padding: 1.5rem;
}

.form-control {
  padding: 0.5rem;
  border: 1px solid #ccc;
  border-radius: 4px;
  width: 100%;
}

.form-control:disabled {
  background-color: #F7F2E5;
}

.form-label {
  font-weight: 500;
  margin-bottom: 0.5rem;
  display: block;
}

.form-actions {
  margin-top: 1.5rem;
  padding-top: 1rem;
  border-top: 1px solid #dee2e6;
}

/* Button styles */
.action-button {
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

.action-button:hover {
  background-color: #600017;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.2);
  color: white;
}

.action-button i {
  margin-right: 0.5rem;
}

/* Status badges */
.badge-create,
.badge-read,
.badge-update,
.badge-delete {
  display: inline-block;
  padding: 0.25rem 0.5rem;
  border-radius: 20px;
  font-size: 0.75rem;
  font-weight: 500;
  text-align: center;
}

.badge-create {
  background-color: #d4edda;
  color: #155724;
}

.badge-read {
  background-color: #d1ecf1;
  color: #0c5460;
}

.badge-update {
  background-color: #fff3cd;
  color: #856404;
}

.badge-delete {
  background-color: #f8d7da;
  color: #721c24;
}

.btn-group {
  display: flex;
  gap: 0.5rem;
}

.btn {
  padding: 0.25rem 0.5rem;
  border-radius: 4px;
  cursor: pointer;
}

.btn-warning {
  background-color: #ffc107;
  border-color: #ffc107;
  color: #212529;
}

.btn-danger {
  background-color: #dc3545;
  border-color: #dc3545;
  color: white;
}

.session-info {
  text-align: center;
  padding: 0.75rem;
  margin-top: 1.5rem;
  border: 1px solid #ddd;
  border-radius: 4px;
  background-color: #f8f9fa;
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