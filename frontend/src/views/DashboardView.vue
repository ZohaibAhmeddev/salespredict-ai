<script setup>
import { ref, onMounted } from "vue";
import StatCard from "../components/dashboard/StatCard.vue";
// import api from "../services/api";
import { salesApi } from "../services/salesApi";
import { getApiError } from "../services/apiError";

const loading = ref(false);
const error = ref("");
const lastUpdated = ref("");

const statistics = ref([
  {
    title: "Total Revenue",
    value: "$0.00",
    description: "From imported sales",
    icon: "💰",
  },
  {
    title: "Total Sales",
    value: "0",
    description: "Units sold",
    icon: "🛒",
  },
  {
    title: "Total Orders",
    value: "0",
    description: "Recorded orders",
    icon: "📦",
  },
  {
    title: "Average Order",
    value: "$0.00",
    description: "Average order value",
    icon: "📈",
  },
]);

async function loadDashboard() {
  loading.value = true;
  error.value = "";

  try {
    const response = await salesApi.getSummary();
    const data = response.data.data;
    const revenue = Number(data.total_revenue ?? 0);
    const sales = Number(data.total_sales ?? 0);
    const orders = Number(data.total_orders ?? 0);
    statistics.value = [
      {
        title: "Total Revenue",
        value: `$${revenue.toFixed(2)}`,
        description: "From imported sales",
        icon: "💰",
      },
      {
        title: "Total Sales",
        value: sales.toLocaleString(),
        description: "Units sold",
        icon: "🛒",
      },
      {
        title: "Total Orders",
        value: orders.toLocaleString(),
        description: "Recorded orders",
        icon: "📦",
      },
      {
        title: "Average Order",
        value: `$${(orders > 0 ? revenue / orders : 0).toFixed(2)}`,
        description: "Average order value",
        icon: "📈",
      },
    ];
    lastUpdated.value = new Date().toLocaleString();
  } catch (err) {
    error.value = getApiError(err) || "Failed to load dashboard data.";
    console.error("Dashboard API error:", err);
  } finally {
    loading.value = false;
  }
}

onMounted(() => {
  loadDashboard();
});
</script>

<template>
  <div>
    <div class="page-heading">
      <div>
        <h1>Dashboard</h1>
        <p>Overview of your sales performance</p>
      </div>

      <button @click="loadDashboard" :disabled="loading">
        {{ loading ? "loading...." : "Refresh Data" }}
      </button>
    </div>

    <div v-if="error" class="error-box">
      <p>{{ error }}</p>
      <button @click="loadDashboard">Try Again</button>
    </div>

    <div v-if="loading" class="loading">Loading dashboard information....</div>

    <div v-else class="stats-grid">
      <StatCard
        v-for="stat in statistics"
        :key="stat.title"
        :title="stat.title"
        :value="stat.value"
        :description="stat.description"
        :icon="stat.icon"
      />
    </div>

    <div class="welcome-card">
      <h2>SalesPredict AI</h2>
      <p>AI-powered sales analytics and forecasting platform.</p>
      <p v-if="lastUpdated">Last updated: {{ lastUpdated }}</p>
    </div>
  </div>
</template>

<style scoped>
.page-heading {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 25px;
}

.page-heading h1 {
  margin: 0 0 8px;
}

.page-heading p {
     color: #6b7280;
}

button {
    background: #2563eb;
    color: white;
    border: none;
    border-radius: 7px;
    padding: 10px 16px;
    cursor: pointer;
}

button:disabled {
    opacity: 0.6;
    cursor: not-allowed;
}


.error-box {
    background: #fee2e2;
    color: #991b1b;
    padding: 15px;
    border-radius: 8px;
    margin-bottom: 20px;
}

.loading {
    padding: 25px;
    color: #6b7280;
}

.stats-grid {
    display: grid;
    grid-template-columns: repeat(4, minmax(0, 1fr));
    gap: 18px;
}

.welcome-card {
    background: white;
    padding: 25px;
    margin-top: 25px;
    border-radius: 12px;
}

@media (max-width: 1000px) {
    .stats-grid {
        grid-template-columns: repeat(2, 1fr);
    }
}

@media (max-width: 500px) {
    .stats-grid {
        grid-template-columns: 1fr;
    }
}
</style>
