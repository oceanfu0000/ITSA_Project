import { reactive } from 'vue'

export const notificationBus = reactive({
  message: ''
})
// import { notificationBus } from '@/eventbus.js'


// steps to put toast everywhere:
// 1. just import the postMessage function in the page where you want to use it
export function postMessage(msg){
  notificationBus.message = ""; // Clear the message first
setTimeout(() => {
  notificationBus.message = msg;
}, 10); // Small delay ensures Vue detects the change
}

// 2. Change the button to include this
// @click="postMessage('custom_message_here')"