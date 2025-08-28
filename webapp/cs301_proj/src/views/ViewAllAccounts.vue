<template>
  <div class="page-container mate-sc-regular">
    <div class="header-section">
      <h2 class="page-title">View All Accounts</h2>
      <button class="action-button rounded-2" @click="createAccount">
        Create New Account
      </button>
    </div>

    <div class="table-container">
      <DataTable
        :headers="['Account UUID[hidden]', 'Client UUID[hidden]', 'client name', 'type', 'initial deposit', 'opening datetime', 'currency code', 'branch id', 'branch name', 'manager', 'status', 'Action']"
        :data="filteredAccounts" />
    </div>
  </div>
</template>

<script>
import axios from 'axios';
import DataTable from '../components/DataTable.vue';
import { hostname } from '@/config.js'; // Import hostname
const API_BASE_URL = hostname + "/crm-api/v1"; // Define API_BASE_URL
// alert(await axios.get(API_BASE_URL + '/accounts')); // Debugging line to check the API base URL
export default {
  components: {
    DataTable
  },
  data() {
    return {
      accounts: []
    };
  },
  mounted() {
    this.refreshTable();
  },
  computed: {
    filteredAccounts() {
      return this.accounts;
    },
  },
  methods: {
    refreshTable() {
      this.accounts = [];
      this.retrieveAll();
    },
    async retrieveAll() {
      try {
        const response = await axios.get(API_BASE_URL + '/accounts');
        for (let index = 0; index < response.data.length; index++) {
          const element = response.data[index];
          this.addAccountToList(element.account_uuid, element.client_uuid, element.client_full_name, element.type, element.initial_deposit, element.opening_date, element.currency_code, element.branch_id, element.branch, element.agent_full_name, element.status);
        }
      } catch (error) {
        console.error("Error fetching accounts:", error);
      }
    },
    createAccount() {
      this.$router.push('/create-client-account');
    },
    //'Account UUID[hidden]', 'Client UUID[hidden]', 'client name', 'type', 'initial deposit', 'opening datetime', 'currency code', 'branch id', 'branch name', 'manager', 'status', 'Action'
    addAccountToList(account_uuid, client_uuid, client_full_name, type, initial_deposit, opening_date, currency_code, branch_id, branch, agent_full_name, status) {
      this.accounts.push({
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
        Action: `<button class="view-button" func="view|/view-account-details/${account_uuid}|${account_uuid}">
                  <i class="bi bi-trash"></i> View
                </button>`
      });
    },
  }
};
</script>

<style scoped>
.table-container {
  margin-bottom: 1rem;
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
  margin-right: 0.5rem;
  transition: all 0.2s ease;
}

:deep(.edit-button:hover) {
  background-color: #ffc107;
  color: #212529;
}

:deep(.delete-button) {
  background-color: transparent;
  color: #dc3545;
  border: 1px solid #dc3545;
  border-radius: 4px;
  padding: 0.2rem 0.6rem;
  font-size: 0.8rem;
  transition: all 0.2s ease;
}

:deep(.delete-button:hover) {
  background-color: #dc3545;
  color: white;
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