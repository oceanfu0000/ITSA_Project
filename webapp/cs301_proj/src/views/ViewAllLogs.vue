<template>
  <div class="page-container mate-sc-regular">
    <div class="header-section">
      <h2 class="page-title">View All Logs</h2>
    </div>

    <div class="table-container">
      <DataTable :headers="['action_by_full_name', 'log_type', 'date_time', 'action_table', 'crud_action', 'attribute_name', 'after_value', 'before_value', 'API_path', 'log_message', 'action_by_user_role', 'managed_by_user_id', 'managed_by_full_name']" :data="filteredLogs" />
    </div>

    <!-- session-info area with grid layout -->
    <div class="session-info">
      <div class="dropdown-container">
        <label for="dropdown">Select a value:</label>
        <select
          id="dropdown"
          name="dropdown"
          v-model="selectedValue"
          @change="onValueChanged"
        >
          <option value="5">5</option>
          <option value="50">50</option>
          <option value="200">200</option>
          <option value="500">500</option>
          <option value="1000">1000</option>
          <option value="2000">2000</option>
        </select>
      </div>
      <!-- If you later decide to add session text or other elements, place them here -->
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
    DataTable,
  },
  data() {
    return {
      logs: [],
      selectedValue: "5", // Default value for the dropdown
    };
  },
  mounted() {
    this.refreshTable();
  },
  computed: {
    filteredLogs() {
      return this.logs;
    },
  },
  methods: {
    refreshTable() {
      this.logs = [];
      this.retrieveAll();
    },
    async retrieveAll() {
      try {
        const response = await axios.get(API_BASE_URL + '/auditlogs/'+this.selectedValue.toString());
        for (let index = 0; index < response.data.length; index++) {
          const element = response.data[index];
          this.addLogToList(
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
      } catch (error) {
        console.error("Error retrieving logs:", error);
      }
    },
    addLogToList(
      action_by_full_name,
      log_type,
      date_time,
      action_table,
      crud_action,
      attribute_name,
      after_value,
      before_value,
      API_path,
      log_message,
      action_by_user_role,
      managed_by_user_id,
      managed_by_full_name
    ) {
      this.logs.push({
        action_by_full_name: action_by_full_name,
        log_type: log_type,
        date_time: date_time,
        action_table: action_table,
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
    onValueChanged() {
      this.refreshTable();
    },
  },
};
</script>

<style scoped>
/* session-info styling using CSS Grid */
.session-info {
  display: grid;
  grid-template-columns: auto 1fr auto;
  align-items: center;
  width: 100%;
  margin-top: 1rem;
}

.dropdown-container {
  /* Left aligned content */
}
</style>
