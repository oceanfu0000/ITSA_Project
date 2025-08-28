<template>
  <div class="page-container mate-sc-regular">
    <div class="header-section">
      <h2 class="page-title">View All Agents</h2>
      <button class="action-button rounded-2" @click="createAgent">
        Create New Agent
      </button>
    </div>

    <div class="table-container">
      <DataTable :headers="['user_UUID[hidden]', 'Full Name', 'Email', 'role', 'Created datetime', 'Creator', 'Action']" :data="filteredAgents" @onRemove="deleteAgent" />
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
      agents: []
    };
  },
  mounted() {
    this.refreshTable();
  },
  computed: {
    filteredAgents() {
      return this.agents;
    }
  },
  methods: {
    refreshTable() {
      this.agents = [];
      this.retrieveAll();
    },
    async retrieveAll() {
      try {
        const response = await axios.get(API_BASE_URL + '/users');
        for (let index = 0; index < response.data.length; index++) {
          const element = response.data[index];
          if (element.user_role == "agent" && element.deleted == false) {
            this.addAgentToList(element.user_uuid, element.user_full_name, element.email, element.user_role, element.created_datetime, element.created_full_name);
          }
        }
      } catch (error) {
        console.error("Error retrieving agents:", error);
      }
    },
    addAgentToList(uuid, name, email, role, created_datetime, creator) {
      this.agents.push({
        id: uuid,
        Name: name,
        Email: email,
        role: role,
        created_datetime: created_datetime,
        creator: creator,
        Action: `<button class="view-button" func="view|/view-agent-profile/${uuid}|${uuid}">
                  View
                </button>`
      });
    },
    createAgent() {
      this.$router.push('/create-admin-agent');
    },
    deleteAgent(id) {
      this.agents = this.agents.filter(agent => agent.id !== id);
    }
  }
};
</script>

<style>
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