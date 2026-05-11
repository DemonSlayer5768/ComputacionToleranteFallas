/* ============================================================================
   MonitorDeamon - Dashboard JavaScript
   Real-time data updates and interactivity
   ============================================================================ */

// Configuration
const CONFIG = {
  API_BASE: "/api",
  UPDATE_INTERVAL: 2000, // 2 seconds
  CHART_MAX_POINTS: 20,
  LOGS_MAX_ENTRIES: 50,
};

// Global state
const state = {
  isMonitorRunning: true,
  statusHistory: [],
  chart: null,
  logsCount: 0,
};

// ============================================================================
// Initialization
// ============================================================================

document.addEventListener("DOMContentLoaded", function () {
  console.log("Dashboard loaded");
  initializeChart();
  updateStatus();
  setInterval(updateStatus, CONFIG.UPDATE_INTERVAL);
  setInterval(updateServerTime, 1000);
  addLog("Dashboard iniciado", "info");
});

// ============================================================================
// API Calls
// ============================================================================

async function fetchStatus() {
  try {
    const response = await fetch(`${CONFIG.API_BASE}/status`);
    if (!response.ok) throw new Error("Failed to fetch status");
    return await response.json();
  } catch (error) {
    console.error("Error fetching status:", error);
    addLog("Error al obtener estado: " + error.message, "error");
    return null;
  }
}

async function fetchHistory() {
  try {
    const response = await fetch(`${CONFIG.API_BASE}/history`);
    if (!response.ok) throw new Error("Failed to fetch history");
    return await response.json();
  } catch (error) {
    console.error("Error fetching history:", error);
    return [];
  }
}

async function callAPI(endpoint, method = "GET", data = null) {
  try {
    const options = {
      method: method,
      headers: {
        "Content-Type": "application/json",
      },
    };

    if (data) {
      options.body = JSON.stringify(data);
    }

    const response = await fetch(`${CONFIG.API_BASE}${endpoint}`, options);
    const result = await response.json();

    if (!response.ok) {
      throw new Error(result.message || "API error");
    }

    return result;
  } catch (error) {
    console.error("API Error:", error);
    addLog("Error en API: " + error.message, "error");
    throw error;
  }
}

// ============================================================================
// Status Updates
// ============================================================================

async function updateStatus() {
  const status = await fetchStatus();

  if (!status) return;

  // Update status indicator and text
  const indicator = document.getElementById("status-indicator");
  const statusText = document.getElementById("status-text");
  const statusPid = document.getElementById("status-pid");

  if (status.process_alive) {
    indicator.textContent = "●";
    indicator.className = "status-indicator online";
    statusText.textContent = "🟢 Online";
    statusText.style.color = "#22c55e";
  } else {
    indicator.textContent = "●";
    indicator.className = "status-indicator offline";
    statusText.textContent = "🔴 Offline";
    statusText.style.color = "#ef4444";
  }

  statusPid.textContent = status.process_pid || "N/A";

  // Update metrics
  document.getElementById("restart-count").textContent = status.restart_count;
  document.getElementById("cpu-percent").textContent =
    status.cpu_percent.toFixed(1) + "%";
  document.getElementById("memory-mb").textContent =
    status.memory_mb.toFixed(1) + " MB";
  document.getElementById("threads-count").textContent = status.num_threads;
  document.getElementById("check-interval").textContent =
    status.check_interval + "s";

  // Update progress bars
  const cpuProgress = Math.min(status.cpu_percent, 100);
  document.getElementById("cpu-progress").style.width = cpuProgress + "%";

  // Memory progress (assuming max 500MB for visualization)
  const memoryProgress = Math.min((status.memory_mb / 500) * 100, 100);
  document.getElementById("memory-progress").style.width = memoryProgress + "%";

  // Update uptime
  updateUptime(status.uptime_seconds);

  // Update chart
  if (state.chart) {
    updateChart(status);
  }

  // Update monitor status buttons
  updateMonitorButtons(status.monitor_running);
}

function updateUptime(seconds) {
  const hours = Math.floor(seconds / 3600);
  const minutes = Math.floor((seconds % 3600) / 60);
  const secs = Math.floor(seconds % 60);

  const uptime = `${String(hours).padStart(2, "0")}:${String(minutes).padStart(2, "0")}:${String(secs).padStart(2, "0")}`;
  document.getElementById("uptime").textContent = uptime;
}

function updateMonitorButtons(isRunning) {
  const pauseBtn = document.getElementById("btn-pause");
  const resumeBtn = document.getElementById("btn-resume");

  state.isMonitorRunning = isRunning;

  if (isRunning) {
    pauseBtn.style.display = "block";
    resumeBtn.style.display = "none";
  } else {
    pauseBtn.style.display = "none";
    resumeBtn.style.display = "block";
  }
}

function updateServerTime() {
  const now = new Date();
  const time = now.toLocaleTimeString("es-ES");
  document.getElementById("server-time").textContent = time;
}

// ============================================================================
// Control Functions
// ============================================================================

async function pauseMonitor() {
  try {
    const result = await callAPI("/pause", "POST");
    addLog("Monitor pausado exitosamente", "success");
    updateMonitorButtons(false);
  } catch (error) {
    addLog("Error al pausar monitor", "error");
  }
}

async function resumeMonitor() {
  try {
    const result = await callAPI("/resume", "POST");
    addLog("Monitor reanudado exitosamente", "success");
    updateMonitorButtons(true);
  } catch (error) {
    addLog("Error al reanudar monitor", "error");
  }
}

async function restartProcess() {
  if (!confirm("¿Estás seguro de que deseas reiniciar el proceso?")) {
    return;
  }

  try {
    const result = await callAPI("/restart", "POST");
    addLog("Proceso reiniciado exitosamente", "success");
  } catch (error) {
    addLog("Error al reiniciar proceso", "error");
  }
}

function openIntervalModal() {
  document.getElementById("intervalModal").classList.add("show");
  document.getElementById("intervalInput").focus();
}

function closeIntervalModal() {
  document.getElementById("intervalModal").classList.remove("show");
}

async function saveInterval() {
  const interval = parseInt(document.getElementById("intervalInput").value);

  if (isNaN(interval) || interval < 1 || interval > 60) {
    addLog("Intervalo inválido (1-60 segundos)", "error");
    return;
  }

  try {
    const result = await callAPI("/config/interval", "PUT", { interval });
    addLog(`Intervalo actualizado a ${interval}s`, "success");
    closeIntervalModal();
  } catch (error) {
    addLog("Error al actualizar intervalo", "error");
  }
}

// ============================================================================
// Chart Management
// ============================================================================

function initializeChart() {
  const ctx = document.getElementById("metricsChart").getContext("2d");

  state.chart = new Chart(ctx, {
    type: "line",
    data: {
      labels: [],
      datasets: [
        {
          label: "CPU (%)",
          data: [],
          borderColor: "#2563eb",
          backgroundColor: "rgba(37, 99, 235, 0.1)",
          tension: 0.4,
          yAxisID: "y",
          borderWidth: 2,
          pointRadius: 4,
          pointBackgroundColor: "#2563eb",
        },
        {
          label: "Memoria (MB)",
          data: [],
          borderColor: "#0ea5e9",
          backgroundColor: "rgba(14, 165, 233, 0.1)",
          tension: 0.4,
          yAxisID: "y1",
          borderWidth: 2,
          pointRadius: 4,
          pointBackgroundColor: "#0ea5e9",
        },
      ],
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      interaction: {
        mode: "index",
        intersect: false,
      },
      plugins: {
        legend: {
          labels: {
            color: "#e2e8f0",
            font: {
              size: 12,
            },
          },
        },
      },
      scales: {
        y: {
          type: "linear",
          display: true,
          position: "left",
          title: {
            display: true,
            text: "CPU (%)",
            color: "#e2e8f0",
          },
          min: 0,
          max: 100,
          ticks: {
            color: "#cbd5e1",
          },
          grid: {
            color: "rgba(71, 85, 105, 0.2)",
          },
        },
        y1: {
          type: "linear",
          display: true,
          position: "right",
          title: {
            display: true,
            text: "Memoria (MB)",
            color: "#e2e8f0",
          },
          grid: {
            drawOnChartArea: false,
          },
          ticks: {
            color: "#cbd5e1",
          },
        },
        x: {
          ticks: {
            color: "#cbd5e1",
          },
          grid: {
            color: "rgba(71, 85, 105, 0.2)",
          },
        },
      },
    },
  });
}

function updateChart(status) {
  if (!state.chart) return;

  const timestamp = new Date(status.timestamp).toLocaleTimeString("es-ES");

  // Add new data point
  state.chart.data.labels.push(timestamp);
  state.chart.data.datasets[0].data.push(status.cpu_percent.toFixed(1));
  state.chart.data.datasets[1].data.push(status.memory_mb.toFixed(1));

  // Keep only the last CONFIG.CHART_MAX_POINTS points
  if (state.chart.data.labels.length > CONFIG.CHART_MAX_POINTS) {
    state.chart.data.labels.shift();
    state.chart.data.datasets[0].data.shift();
    state.chart.data.datasets[1].data.shift();
  }

  state.chart.update("none");
}

// ============================================================================
// Logs Management
// ============================================================================

function addLog(message, type = "info") {
  const logsContainer = document.getElementById("logs-container");

  const logEntry = document.createElement("div");
  logEntry.className = `log-entry ${type}`;

  const timestamp = new Date().toLocaleTimeString("es-ES");
  const prefix =
    {
      success: "✅",
      error: "❌",
      warning: "⚠️",
      info: "ℹ️",
    }[type] || "ℹ️";

  logEntry.textContent = `[${timestamp}] ${prefix} ${message}`;
  logsContainer.insertBefore(logEntry, logsContainer.firstChild);

  state.logsCount++;

  // Remove old entries if too many
  const entries = logsContainer.querySelectorAll(".log-entry");
  if (entries.length > CONFIG.LOGS_MAX_ENTRIES) {
    entries[entries.length - 1].remove();
  }
}

function clearLogs() {
  const logsContainer = document.getElementById("logs-container");
  logsContainer.innerHTML = "";
  addLog("Logs limpiados", "info");
}

// ============================================================================
// Modal Management
// ============================================================================

window.onclick = function (event) {
  const modal = document.getElementById("intervalModal");
  if (event.target === modal) {
    closeIntervalModal();
  }
};

// Permite presionar Enter en el modal para guardar
document.addEventListener("keydown", function (event) {
  const modal = document.getElementById("intervalModal");
  if (modal.classList.contains("show") && event.key === "Enter") {
    saveInterval();
  }
  if (event.key === "Escape") {
    closeIntervalModal();
  }
});

// ============================================================================
// Utility Functions
// ============================================================================

console.log("Dashboard JavaScript loaded successfully");
