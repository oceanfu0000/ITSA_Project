import { createApp } from 'vue';
import App from './App.vue';
import router from './router';
import './style.css';
import 'bootstrap/dist/css/bootstrap.min.css';


const app = createApp(App);
app.use(router);
app.mount('#app');

// In a utility file or at app initialization, override localStorage.setItem
(function () {
    const originalSetItem = localStorage.setItem;
    localStorage.setItem = function(key, value) {
      // Call the original setItem to actually update localStorage
      originalSetItem.apply(this, arguments);
      // Dispatch a custom event with details about the changed key and new value
      const event = new CustomEvent('localStorageChanged', {
        detail: { key, newValue: value }
      });
      window.dispatchEvent(event);
    };
  })();