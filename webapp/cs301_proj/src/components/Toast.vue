<template>
    <div class="toast-container position-fixed top-0 end-0 p-3" v-show="toasts.length > 0">
        <!-- Loop through stacked toasts -->
        <div v-for="(toast, index) in toasts" :key="index"
            :class="['toast show align-items-center text-white border-0', `toast-${toast.type}`]" role="alert" aria-live="assertive"
            aria-atomic="true">
            <div class="d-flex">
                <div class="toast-body">
                    <strong>{{ toast.title }}</strong>
                    <br />
                    {{ toast.message }}
                </div>
                <button type="button" class="btn-close btn-close-white me-2 m-auto" data-bs-dismiss="toast"
                    aria-label="Close" @click="removeToast(index)"></button>
            </div>
        </div>
    </div>
</template>

<script setup>
import { ref, defineProps, watch } from 'vue';

const props = defineProps({
    type: {
        type: String,
        default: 'success'
    },
    title: String,
    message: String,
});

const toasts = ref([]);

// Watch for new messages and stack them
watch(
    () => props.message,
    (newMessage) => {
        if (newMessage) {
            toasts.value.push({ title: props.title || 'Notification', message: newMessage, type: props.type });

            // Remove the oldest toast after 5 seconds
            setTimeout(() => removeToast(0), 5000);
        }
    }
);

function removeToast(index){
    toasts.value.splice(index, 1);
};
</script>

<style scoped>
.toast-container {
    z-index: 1050;
    position: fixed;
    bottom: 20px;
    right: 20px;
    padding: 15px 25px;
    border-radius: 8px;
    box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
    z-index: 9999;
    min-width: 300px;
    max-width: 400px;
    animation: slide-in 0.3s ease-out;
    pointer-events: none; /* Add this to prevent empty container from blocking clicks */
}

.toast {
    pointer-events: auto; /* Re-enable pointer events for actual toasts */
}

.toast-success {
    background-color: #4CAF50;
    color: white;
    border-left: 5px solid #45a049;
}

.toast-error {
    background-color: #f44336;
    color: white;
    border-left: 5px solid #da3c31;
}

.toast-warn {
    background-color: #ffc107;
    color: #000;
    border-left: 5px solid #e0a800;
}
</style>