<template>
  <div class="page-container mate-sc-regular">
    <div class="header-section">
      <h2 class="page-title">View All Admins</h2>
      <button class="action-button rounded-2" @click="createNewAdmin">
        Create New Admin
      </button>
    </div>
    

    <div class="table-container">
      <DataTable :headers="['user_UUID[hidden]', 'Full Name', 'Email', 'role', 'Created datetime', 'Creator', 'Action']" :data="filteredAdmins" @onRemove="deleteAdmin" />
    </div>
  </div>
</template>

<script>
import axios from 'axios';
import DataTable from '../components/DataTable.vue';
import { hostname } from '@/config.js'; // Import hostname
const API_BASE_URL = hostname + "/crm-api/v1"; // Define API_BASE_URL

export default {
  components: {
    DataTable
  },
  data() {
    return {
      admins: []
    };
  },
  mounted() {
    this.refreshTable();
  },
  computed: {
    filteredAdmins() {
      return this.admins;
    }
  },
  methods: {
    refreshTable() {
      this.admins = [];
      this.retrieveAll();
    },
    async retrieveAll() {
      try {
        const response = await axios.get(`${API_BASE_URL}/users`);
        for (let index = 0; index < response.data.length; index++) {
          const element = response.data[index];
          if (element.user_role == "admin" && element.deleted == false) {
            this.addAdminToList(element.user_uuid, element.user_full_name, element.email, element.user_role, element.created_datetime, element.created_full_name);
          }
        }
      } catch (error) {
        console.error("Error retrieving admins:", error);
      }
    },
    addAdminToList(uuid, name, email, role, created_datetime, creator) {
      this.admins.push({
        id: uuid,
        Name: name,
        Email: email,
        role: role,
        created_datetime: created_datetime,
        creator: creator,
        Action: `<button class="view-button" func="view|/view-admin-profile/${uuid}|${uuid}">
                  View
                </button>`
      });
    },
    createNewAdmin() {
      this.$router.push('/create-admin-agent');
    },
    deleteAdmin(id) {
      this.admins = this.admins.filter(admin => admin.id !== id);
    }
  }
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

.card {
  background-color: white;
  border-radius: 4px;
  box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
  border: none;
  margin-bottom: 2rem;
}

.card-body {
  padding: 1.5rem;
}


.input-group-text {
  background-color: #f8f9fa;
  border-right: none;
}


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