<template>
  <div class="page-container mate-sc-regular">
    <div class="header-section">
      <button @click="goBack" class="btn-back me-3">← Back</button>
      <h2 class="page-title">View Account Details</h2>
    </div>

    <!-- Account Details Section -->
    <div class="section-header">
      <h3 class="section-title">Account Information</h3>
    </div>

    <div class="table-container">
      <div class="profile-form">
        <div class="row">
          <!-- Column 1 -->
          <div class="col">
            <div class="mb-3">
              <label class="form-label">Account ID:</label>
              <input class="form-control" disabled :value="accountId || 'Auto-generated'" />
            </div>
            <div class="mb-3">
              <label class="form-label">Client:</label>
              <input class="form-control" disabled :value="clientFullName" />
            </div>

            <!-- <div class="mb-3">
              <label class="form-label">Client ID:</label>
              <input class="form-control" disabled :value="clientId" />
            </div> -->
            <div class="mb-3">
              <label class="form-label">Account Type:</label>
              <input class="form-control" disabled :value="accountType" />
            </div>
            <div class="mb-3">
              <label class="form-label">Account Status:</label>
              <input class="form-control" disabled :value="accountStatus" />
            </div>
          </div>

          <!-- Column 2 -->
          <div class="col">
            <div class="mb-3">
              <label class="form-label">Currency:</label>
              <input class="form-control" disabled :value="currency" />
            </div>
            <div class="mb-3">
              <label class="form-label">Branch:</label>
              <input class="form-control" disabled :value="branch" />
            </div>
            <div class="mb-3">
              <label class="form-label">Opening Date:</label>
              <input type="date" class="form-control" disabled :value="openingDate" />
            </div>
            <div class="mb-3">
              <label class="form-label">Initial Deposit:</label>
              <input class="form-control" disabled :value="initialDeposit" />
            </div>
          </div>
        </div>

        <div class="form-actions d-flex justify-content-end">
          <!-- Delete with modal for delete confirmation -->
          <button v-if="userRole === 'agent'" class="action-button rounded-2" @click="showDeleteAccountModal = true"
            type="button">
            Delete Account
          </button>

        </div>
      </div>
    </div>

    <!-- Transaction History Section -->
    <div class="section-header">
      <h3 class="section-title">Transaction History</h3>
    </div>

    <div class="table-container">
      <DataTable :headers="['id', 'UserID', 'Type', 'Amount', 'Date', 'Status']" :data="filteredTransactions"
        @onRemove="deleteTransaction" />
    </div>
  </div>

  <!-- Delete Modal -->
  <div class="modal fade show" tabindex="-1" style="display: block;" v-if="showDeleteAccountModal">
    <div class="modal-dialog modal-dialog-centered">
      <div class="modal-content">
        <div class="modal-header">
          <h5 class="modal-title text-danger">Confirm Delete</h5>
          <button type="button" class="btn-close" @click="showDeleteAccountModal = false"></button>
        </div>
        <div class="modal-body">
          <p>Are you sure you want to delete this account? This action will mark the account as deleted.</p>
        </div>
        <div class="modal-footer">
          <button type="button" class="btn btn-secondary" @click="showDeleteAccountModal = false">
            Cancel
          </button>
          <button type="button" class="btn btn-danger" @click="confirmAccountDeletion">
            Yes, Delete Account
          </button>
        </div>
      </div>
    </div>
  </div>
  <div class="modal-backdrop fade show" v-if="showDeleteAccountModal"></div>
</template>

<script setup>
import { ref, computed, onMounted, inject } from 'vue';
import { useRoute, useRouter } from 'vue-router';
import axios from 'axios';
import DataTable from '../components/DataTable.vue';
import { hostname } from '@/config.js'; // Import hostname
const API_BASE_URL = hostname + "/crm-api/v1"; // Define API_BASE_URL
const TRANS_BASE_URL = hostname + "/transact-api/v1"; // Define API_BASE_URL
const router = useRouter();
const route = useRoute();
const accountId = route.params.uuid;
console.log(accountId, "accountID");
const userRole = ref(localStorage.getItem("user_role"));


// Reactive form fields
const clientId = ref('');
const accountType = ref('');
const accountStatus = ref('');
const currency = ref('');
const branch = ref('');
const openingDate = ref('');
const initialDeposit = ref('');
const clientFullName = ref('');

// Reactive state
const transactions = ref([]);

// Computed property to filter transactions
const filteredTransactions = computed(() => {
  return transactions.value;
});

const showToast = inject('showToast');
const showDeleteAccountModal = ref(false);

const confirmAccountDeletion = async () => {
  try {
    await axios.delete(`${API_BASE_URL}/accounts/${accountId}`);
    showToast('success', 'Success', 'Account deleted successfully');
    router.push('/view-all-accounts');
  } catch (err) {
    console.error("Error deleting client:", err);
    showToast('error', 'Error', 'Failed to delete account');
  } finally {
    showDeleteAccountModal.value = false;
  }
};

// Function to add a transaction to the list
const addTransactionToList = (transaction_id, UserID, Type, Amount, Date, Status) => {
  transactions.value.push({
    id: transaction_id,
    uuid: UserID,
    type: Type,
    amount: Amount,
    date: Date,
    status: Status,
  });
};

// Function to retrieve all transactions from the API
const retrieveAll = async () => {
  try {
    const response = await axios.get(TRANS_BASE_URL + '/get/' + accountId);
    console.log(response); // Debugging: Check the full response
    console.log(response.data); // Debugging: Check the response data
    response.data.forEach(element => {
      addTransactionToList(
        element.transaction_id,
        element.user_id,
        element.transaction_type,
        element.amount,
        element.date,
        element.status
      );
    });
  } catch (error) {
    console.error("Error fetching transactions:", error);
  }
};

// Function to refresh the table
const refreshTable = () => {
  transactions.value = [];
  retrieveAll();
};

// Lifecycle hook: call refreshTable when the component is mounted
onMounted(async () => {
  getAccountByAccID();
  refreshTable();
});


// Back btn
const goBack = () => router.push('/view-all-accounts');

// Status class helper
const getStatusClass = (status) => {
  switch (status?.toLowerCase()) {
    case 'completed':
      return 'badge-create';
    case 'pending':
      return 'badge-update';
    case 'failed':
      return 'badge-delete';
    default:
      return 'badge-read';
  }
};



// Fetch Account Details
const getAccountByAccID = async () => {
  try {
    const response = await axios.get(`${API_BASE_URL}/accounts/${accountId}`);
    const account = response.data;

    if (account) {
      clientId.value = account.client_uuid;
      accountType.value = account.type;
      accountStatus.value = account.status;
      currency.value = account.currency_code;
      branch.value = account.branch;
      openingDate.value = account.opening_date ? account.opening_date.slice(0, 10) : '';
      initialDeposit.value = account.initial_deposit;
      clientFullName.value = account.client_full_name; // Assuming this is returned from the API
      console.log(branch, "branch name");
    }
  } catch (err) {
    console.error("Failed to fetch account or branch details:", err);
  }
};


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