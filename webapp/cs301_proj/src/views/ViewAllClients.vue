<template>
  <div class="page-container mate-sc-regular">
    <div class="header-section">
      <h2 class="page-title">View All Clients</h2>
      <button class="action-button rounded-2" @click="createClient">
        Create New Client
      </button>
    </div>

    <div class="table-container">
      <DataTable :headers="['client_UUID[hidden]', 'Name', 'Email', 'manager', 'DOB', 'gender', 'phone number', 'address', 'city', 'state', 'country', 'postal code', 'created datetime', 'creator', 'verified', 'Action']" :data="filteredClients"/>
    </div>
  </div>
</template>

<script>
import axios from 'axios';
import DataTable from '../components/DataTable.vue';
import { hostname } from '@/config.js';
const API_BASE_URL = hostname + "/crm-api/v1";

export default {
  components: {
    DataTable
  },
  data() {
    return {
      clients: [],
    };
  },
  computed: {
    filteredClients() {
      return this.clients;
    },
  },
  methods: {
    refreshTable() {
      this.clients = [];
      this.retrieveAll();
    },
    async retrieveAll() {
      try {
        // alert(await axios.get(`${API_BASE_URL}/clients`))
        const response = await axios.get(`${API_BASE_URL}/clients`);
        for (let index = 0; index < response.data.length; index++) {
          const element = response.data[index];
          if (element.deleted == false) {
            this.addClientToList(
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
        }
      } catch (error) {
        console.error("Error retrieving clients:", error);
      }
    },
    addClientToList(client_uuid,client_full_name,email,managed_full_name,date_of_birth,gender,phone,address,city,state,country,postal_code,created_datetime,created_full_name,verified) {
      this.clients.push({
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
    },
    
    createClient() {
      this.$router.push('/create-client-profile');
    },
    viewClientProfile(clientId) {
      this.$router.push(`/open-client-profile/${clientId}`);
    },
    editClient(clientId) {
      this.$router.push(`/edit-client/${clientId}`);
    }
  },
  mounted() {
    this.refreshTable();
  }
};
</script>

<style scoped>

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