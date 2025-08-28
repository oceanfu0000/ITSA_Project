<template>
  <div class="page-container mate-sc-regular">
    <div class="header-section">
      <h2 class="page-title">Admin Dashboard</h2>
    </div>

    <div class="section-header">
      <h3 class="section-title">Agents</h3>
    </div>

    <div class="table-container">
      <DataTable :headers="['user_UUID[hidden]', 'Full Name', 'Email', 'role', 'Created datetime', 'Creator', 'Action']" :data="filteredAgents" />
    </div>

    <div class="section-header">
      <h3 class="section-title">Logs</h3>
    </div>

    <div class="table-container">
      <DataTable :headers="['action_by_full_name', 'log_type', 'date_time', 'action_table', 'crud_action', 'attribute_name', 'after_value', 'before_value', 'API_path', 'log_message', 'action_by_user_role', 'managed_by_user_id', 'managed_by_full_name']" :data="filteredLogs" />
    </div>
  </div>
</template>

<script>
import axios from 'axios';
import DataTable from '../components/DataTable.vue';
import { hostname } from '@/config.js';
const API_BASE_URL = hostname + "/crm-api/v1";
import { ref, computed, inject } from 'vue';
const showToast = inject('showToast');

export default {
  components: {
    DataTable
  },
  data() {
    return {
      agents: [],
      logs: []
    };
  },
  mounted() {
    this.refreshTable();
  },
  computed: {
    filteredAgents() {
      return this.agents;
    },
    filteredLogs() {
      return this.logs;
    }
  },
  methods: {
    refreshTable() {
      this.agents = [];
      this.logs = [];
      this.retrieveAll();
    },
    async retrieveAll() {
      try {
        var response = await axios.get(API_BASE_URL + '/users');
        for (let index = 0; index < response.data.length; index++) {
          const element = response.data[index];
          if (element.user_role == "agent" && element.deleted == false) {
            this.addAgentToList(element.user_uuid, element.user_full_name, element.email, element.user_role, element.created_datetime, element.created_full_name);
          }
        }
        response = await axios.get(API_BASE_URL + '/auditlogs/5');
        console.log(response.data);
        for (let index = 0; index < response.data.length; index++) {
          const element = response.data[index];
          this.addLogToList(element.action_by_full_name, element.log_type, element.date_time, element.action_table, element.crud_action, element.attribute_name, element.after_value, element.before_value, element.API_path, element.log_message, element.action_by_user_role, element.managed_by_user_id, element.managed_by_full_name);
          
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
    addLogToList(action_by_full_name, log_type, date_time, action_table, crud_action, attribute_name, after_value, before_value, API_path, log_message, action_by_user_role, managed_by_user_id, managed_by_full_name) {
      this.logs.push({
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
    },
    createAgent() {
      this.$router.push('/create-admin-agent');
    }
  }
};
</script>

<style>
.action-button:hover {
  background-color: #600017;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.2);
}


.view-button {
  background-color: transparent;
  color: #800020;
  border: 1px solid #800020;
  border-radius: 4px;
  padding: 0.2rem 0.6rem;
  font-size: 0.8rem;
  margin-right: 0.5rem;
  transition: all 0.2s ease;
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