<template>
  <div class="page-container mate-sc-regular">
    <div class="header-section">
      <h2 class="page-title">View All Transactions</h2>
    </div>
    

    <div class="table-container">
      <DataTable :headers="['id', 'UserID', 'Type', 'Amount', 'Date', 'Status']" :data="filteredTransactions" @onRemove="deleteTransaction" />
    </div>
  </div>
</template>

<script>
import axios from 'axios';
import DataTable from '../components/DataTable.vue';
import { hostname } from '@/config.js'; // Import hostname
const API_BASE_URL = hostname + "/transact-api/v1"; // Define API_BASE_URL

export default {
  components: {
    DataTable
  },
  data() {
    return {
      transactions: []
    };
  },
  mounted() {
    this.refreshTable();
  },
  computed: {
    filteredTransactions() {
      return this.transactions;
    }
  },
  methods: {
    refreshTable() {
      this.transactions = [];
      this.retrieveAll();
    },
    async retrieveAll() {
      try {
        const response = await axios.get(API_BASE_URL + '/get-all');
        for (let index = 0; index < response.data.length; index++) {
          const element = response.data[index];
          this.addTransactionToList(element.transaction_id, element.user_id, element.transaction_type, element.amount, element.date, element.status);
        }
      } catch (error) {
        console.error("Error fetching transactions:", error);
      }
    },
    //'transaction_id', 'UserID', 'Type', 'Amount', 'Date', 'Status'
    addTransactionToList(transaction_id, UserID, Type, Amount, Date, Status) {
      this.transactions.push({ 
        id: transaction_id, 
        uuid: UserID, 
        type: Type, 
        amount: Amount,
        date: Date,
        status: Status,
      });
    },
    createTransaction() {
      this.$router.push('/create-transaction');
    },
    deleteTransaction(id) {
      this.transactions = this.transactions.filter(transaction => transaction.id !== id);
    }
  }
};
</script>

<style scoped>

.table-container {
  margin-bottom: 1rem;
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