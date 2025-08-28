<template>
  <div class="datatable-container">
    <!-- Search Bar -->
    <div class="search-bar">
      <input
        type="text"
        v-model="localSearchQuery"
        placeholder="Search table..."
      />
    </div>

    <!-- Table Wrapper with Horizontal Scroll -->
    <div class="table-wrapper">
      <table>
        <thead>
          <tr>
            <th
              v-for="col in visibleHeaders"
              :key="col.index"
              @click="sortTable(col)"
            >
              {{ col.header.replace('[hidden]', '') }}
              <span v-if="sortKeyIndex === col.index">
                {{ sortOrder === 'asc' ? '🔼' : '🔽' }}
              </span>
            </th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="row in paginatedData" :key="row.id">
            <td v-for="col in visibleHeaders" :key="col.index">
              <span
                v-if="isHtml(getCell(row, col.index))"
                v-html="getCell(row, col.index)"
                @click="runAxiosCall(getCell(row, col.index))"
              ></span>
              <span v-else>
                <span v-if="getCell(row, col.index) != null">
                  {{ getCell(row, col.index) }}
                </span>
                <span v-else>NONE</span>
              </span>
            </td>
          </tr>
        </tbody>
      </table>
    </div>

    <!-- Pagination Controls -->
    <div class="pagination">
      <button
        @click="prevPage"
        :disabled="currentPage === 1"
        class="pagination-button"
      >
        Previous
      </button>
      <span v-if="totalPages > 0" class="pagination-info">
        Page {{ currentPage }} of {{ totalPages }}
      </span>
      <span v-else class="pagination-info">0 pages</span>
      <button
        @click="nextPage"
        :disabled="currentPage === totalPages || totalPages == 0"
        class="pagination-button"
      >
        Next
      </button>
    </div>
  </div>
</template>

<script>
import axios from 'axios';
export default {
  name: 'DataTable',
  props: {
    headers: {
      type: Array,
      required: true,
    },
    data: {
      type: Array,
      required: true,
    },
    itemsPerPage: {
      type: Number,
      default: 5,
    },
    searchQuery: {
      type: String,
      default: '',
    },
  },
  data() {
    return {
      currentPage: 1,
      sortKeyIndex: null,
      sortOrder: 'asc',
      localSearchQuery: this.searchQuery,
    };
  },
  computed: {
    visibleHeaders() {
      return this.headers
        .map((header, index) => ({ header, index }))
        .filter(item => !item.header.includes('[hidden]'));
    },
    sortedData() {
      if (this.sortKeyIndex === null) return this.data;
      return [...this.data].sort((a, b) => {
        const aValues = Object.values(a);
        const bValues = Object.values(b);
        const aValue = aValues[this.sortKeyIndex];
        const bValue = bValues[this.sortKeyIndex];
        if (aValue < bValue) {
          return this.sortOrder === 'asc' ? -1 : 1;
        }
        if (aValue > bValue) {
          return this.sortOrder === 'asc' ? 1 : -1;
        }
        return 0;
      });
    },
    filteredData() {
      const query = this.localSearchQuery.trim().toLowerCase();
      if (!query) return this.sortedData;
      return this.sortedData.filter(row => {
        return this.visibleHeaders.filter(col => {
          const headerTitle = col.header.replace('[hidden]', '').toLowerCase();
          if (headerTitle === 'action') return false;
          const cellValue = this.getCell(row, col.index);
          if (cellValue != null) {
            return cellValue.toString().toLowerCase().includes(query);
          }
          return false;
        }).length > 0;
      });
    },
    paginatedData() {
      const start = (this.currentPage - 1) * this.itemsPerPage;
      const end = start + this.itemsPerPage;
      return this.filteredData.slice(start, end);
    },
    totalPages() {
      return Math.ceil(this.filteredData.length / this.itemsPerPage);
    },
  },
  methods: {
    async runAxiosCall(value) {
      const urlData = this.getOnClickData(value);
      const [command, url, id] = urlData.split("|");
      let response = null;
      if (command === "delete") {
        this.$emit("onRemove", id);
        response = await axios.delete(url);
      } else if (command === "view") {
        this.$router.push({ path: url });
      }
    },
    getOnClickData(value) {
      const div = document.createElement("div");
      div.innerHTML = value;
      return div.children[0]?.getAttribute("func");
    },
    isHtml(value) {
      const div = document.createElement("div");
      div.innerHTML = value;
      return div.children.length > 0;
    },
    sortTable(col) {
      if (this.sortKeyIndex === col.index) {
        this.sortOrder = this.sortOrder === "asc" ? "desc" : "asc";
      } else {
        this.sortKeyIndex = col.index;
        this.sortOrder = "asc";
      }
    },
    prevPage() {
      if (this.currentPage > 1) {
        this.currentPage--;
      }
    },
    nextPage() {
      if (this.currentPage < this.totalPages) {
        this.currentPage++;
      }
    },
    getCell(row, headerIndex) {
      const values = Object.values(row);
      return values[headerIndex];
    },
  },
};
</script>

<style scoped>
/* Datatable container */
.datatable-container {
  max-width: 1000px;
  margin: 20px auto;
  padding: 20px;
  border-radius: 4px;
  background-color: #ffffff;
  box-shadow: 0 2px 10px rgba(0, 0, 0, 0.1);
}

/* Search bar styling */
.search-bar {
  margin-bottom: 15px;
  /* Removed text-align to let input span full width */
}
.search-bar input {
  width: 100%;            /* Takes full width of its container */
  background-color: white; /* White background */
  padding: 8px;
  border: 1px solid #ddd;
  border-radius: 4px;
  color: black;
}

/* Table wrapper with horizontal scroll */
.table-wrapper {
  overflow-x: auto;
  width: 100%;
  margin-bottom: 10px;
}

table {
  width: 100%;
  border-collapse: collapse;
  background-color: #f9f9f9;
  border-radius: 4px;
  min-width: 100%;
}

th,
td {
  padding: 12px 15px;
  text-align: left;
  font-size: 14px;
  border: 1px solid #dee2e6;
  white-space: nowrap;
}

th {
  cursor: pointer;
  background-color: #fff5d8;
  color: #4E2A1E;
  font-weight: 600;
  text-transform: uppercase;
  border-bottom: 2px solid #ddd;
  position: sticky;
  top: 0;
}

th:hover {
  background-color: #faf3e0;
}

td {
  background-color: #f9f9f9;
  border-bottom: 1px solid #ddd;
  transition: background-color 0.3s ease;
}

td:hover {
  background-color: #f1f1f1;
}

.pagination {
  margin-top: 20px;
  text-align: center;
  font-size: 14px;
}

.pagination-button {
  padding: 8px 16px;
  margin: 0 8px;
  background-color: #800020;
  color: white;
  border: none;
  border-radius: 4px;
  cursor: pointer;
  transition: background-color 0.3s ease;
}

.pagination-button:disabled {
  background-color: #cccccc;
  cursor: not-allowed;
}

.pagination-button:hover {
  background-color: #600017;
}

.pagination-info {
  font-size: 16px;
  font-weight: 500;
  color: #333;
}
</style>
