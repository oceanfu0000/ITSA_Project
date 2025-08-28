<template>
  <div v-if="show" class="modal-overlay">
    <div class="modal-container mate-sc-regular">
      <div class="modal-header">
        <h3>Client Documents</h3>
        <button class="close-button" @click="closeModal">&times;</button>
      </div>

      <div class="modal-body">
        <div class="upload-section">
          <label for="file-upload" class="upload-button">
            Upload Document
          </label>
          <input
            id="file-upload"
            type="file"
            @change="handleFileUpload"
            accept=".png,.webp,.jpeg,.jpg"
            class="hidden-input"
          />
        </div>

        <div v-if="!verified && documents.length > 0" class="verify-section">
          <button @click="verifyClient" class="verify-button">
            Verify Client Documents
          </button>
        </div>

        <div v-if="uploadError" class="error-state">
          <p>{{ uploadError }}</p>
        </div>

        <div v-if="loading" class="loading-state">
          <p>Loading documents...</p>
        </div>

        <div v-else-if="error" class="error-state">
          <p>{{ error }}</p>
        </div>

        <div v-else-if="documents.length === 0" class="empty-state">
          <p>No documents found for this client.</p>
        </div>

        <div v-else class="documents-grid">
          <div v-for="doc in documents" :key="doc.file_key" class="document-card">
            <div class="document-preview">
              <img 
                :src="doc.imageUrl" 
                :alt="doc.file_name"
                @click="openFullSize(doc)"
              />
            </div>
            <div class="document-info">
              <p class="document-name">{{ doc.file_name }}</p>
              <p class="document-details">
                Size: {{ formatFileSize(doc.size) }} <br>
                Modified: {{ formatDate(doc.last_modified) }}
              </p>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, watch, inject } from 'vue';
import axios from 'axios';
import { hostname } from '@/config.js';

// Inject the global showToast function
const showToast = inject('showToast');

const props = defineProps({
  show: Boolean,
  clientUuid: String,
  verified: Boolean
});

// Change emits to include update:verified
const emit = defineEmits(['close', 'update:verified']);

const documents = ref([]);
const loading = ref(false);
const error = ref(null);
const uploadError = ref(null);

const closeModal = () => {
  emit('close');
};

const loadDocuments = async () => {
  if (!props.clientUuid) return;
  
  loading.value = true;
  error.value = null;

  try {
    const response = await axios.get(
      `${hostname}/crm-api/v1/clients/${props.clientUuid}/files`,
      { withCredentials: true }
    );

    documents.value = await Promise.all(response.data.files.map(async (file) => {
      const imageUrl = `${hostname}/crm-api/v1/clients/${props.clientUuid}/files/${file.file_key}`;
      return {
        ...file,
        imageUrl
      };
    }));
    
  } catch (err) {
    console.error('Error loading documents:', err);
    error.value = 'Failed to load documents. Please try again.';
  } finally {
    loading.value = false;
  }
};

const formatFileSize = (bytes) => {
  if (bytes < 1024) return bytes + ' B';
  if (bytes < 1024 * 1024) return (bytes / 1024).toFixed(1) + ' KB';
  return (bytes / (1024 * 1024)).toFixed(1) + ' MB';
};

const formatDate = (dateStr) => {
  return new Date(dateStr).toLocaleDateString('en-US', {
    year: 'numeric',
    month: 'short',
    day: 'numeric'
  });
};

const openFullSize = (doc) => {
  window.open(doc.imageUrl, '_blank');
};

const handleFileUpload = async (event) => {
  const file = event.target.files[0];
  if (!file) return;

  const formData = new FormData();
  formData.append('file', file);

  try {
    uploadError.value = null;
    loading.value = true;

    await axios.post(
      `${hostname}/crm-api/v1/clients/${props.clientUuid}/files`,
      formData,
      {
        withCredentials: true,
        headers: {
          'Content-Type': 'multipart/form-data',
        },
      }
    );
    emit('update:verified', false);
    await loadDocuments();
    showToast('success', 'Success', 'File uploaded successfully');
  } catch (err) {
    console.error('Error uploading file:', err);
    uploadError.value = 'Failed to upload file. Please try again.';
    showToast('error', 'Error', 'Failed to upload file');
  } finally {
    loading.value = false;
    event.target.value = '';
  }
};

const verifyClient = async () => {
  try {
    const response = await axios.put(
      `${hostname}/crm-api/v1/clients/client_verify/${props.clientUuid}/true`,
      {},
      { withCredentials: true }
    );
    
    if (response.status === 200) {
      // Emit event to update parent's verified status
      emit('update:verified', true);
      
      // Use toast instead of alert
      showToast('success', 'Success', 'Client documents verified successfully');
    }
    
  } catch (err) {
    console.error('Error verifying client:', err);
    error.value = 'Failed to verify client. Please try again.';
    showToast('error', 'Error', 'Failed to verify client documents');
  }
};

watch(() => props.show, (newVal) => {
  if (newVal) {
    loadDocuments();
  }
});

onMounted(() => {
  if (props.show) {
    loadDocuments();
  }
});
</script>

<style scoped>
.modal-overlay {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background-color: rgba(0, 0, 0, 0.5);
  display: flex;
  justify-content: center;
  align-items: center;
  z-index: 1000;
}

.modal-container {
  background-color: #FAF3E0;
  border-radius: 8px;
  width: 90%;
  max-width: 800px;
  max-height: 90vh;
  box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
}

.modal-header {
  padding: 1rem;
  border-bottom: 1px solid #dee2e6;
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.modal-header h3 {
  margin: 0;
  color: #800020;
}

.close-button {
  background: none;
  border: none;
  font-size: 1.5rem;
  color: #800020;
  cursor: pointer;
  padding: 0.5rem;
}

.modal-body {
  padding: 1.5rem;
  overflow-y: auto;
  max-height: calc(90vh - 4rem);
}

.upload-section {
  margin-bottom: 1.5rem;
  text-align: center;
}

.upload-button {
  display: inline-block;
  padding: 0.5rem 1rem;
  background-color: #800020;
  color: white;
  border-radius: 4px;
  cursor: pointer;
  transition: background-color 0.2s;
}

.upload-button:hover {
  background-color: #600018;
}

.hidden-input {
  display: none;
}

.verify-section {
  text-align: center;
  margin-bottom: 1.5rem;
}

.verify-button {
  display: inline-block;
  padding: 0.5rem 1rem;
  background-color: #007bff;
  color: white;
  border-radius: 4px;
  cursor: pointer;
  transition: background-color 0.2s;
}

.verify-button:hover {
  background-color: #0056b3;
}

.documents-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(200px, 1fr));
  gap: 1.5rem;
}

.document-card {
  background-color: white;
  border-radius: 4px;
  overflow: hidden;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
}

.document-preview {
  height: 150px;
  overflow: hidden;
  cursor: pointer;
}

.document-preview img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  transition: transform 0.2s ease;
}

.document-preview img:hover {
  transform: scale(1.05);
}

.document-info {
  padding: 0.75rem;
}

.document-name {
  margin: 0 0 0.5rem;
  font-weight: 500;
  color: #4E2A1E;
  word-break: break-all;
}

.document-details {
  margin: 0;
  font-size: 0.875rem;
  color: #666;
}

.loading-state,
.error-state,
.empty-state {
  text-align: center;
  padding: 2rem;
  color: #666;
}

.error-state {
  color: #dc3545;
}
</style>