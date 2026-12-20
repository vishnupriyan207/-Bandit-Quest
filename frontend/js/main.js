// ==================================
// APPLICATION INITIALIZATION
// ==================================

document.addEventListener("DOMContentLoaded", function () {
  console.log("Bandit Quest Initializing...");

  initializeApp();
});

// ==================================
// INITIALIZE APPLICATION
// ==================================

async function initializeApp() {
  try {
    // Check backend connection
    await initializeBackend();

    // Load available algorithms
    await initializeAlgorithms();

    // Initialize game events
    initializeGame();

    // Load dashboard
    await refreshDashboard();

    console.log("Bandit Quest Ready!");
  } catch (error) {
    console.error("Application Initialization Error:", error);

    showMessage("Unable to connect to backend. Please start FastAPI.");
  }
}

// ==================================
// CHECK BACKEND CONNECTION
// ==================================

async function initializeBackend() {
  const result = await checkBackend();

  console.log("Backend Status:", result.message);
}

// ==================================
// INITIALIZE ALGORITHMS
// ==================================

async function initializeAlgorithms() {
  const result = await getAlgorithms();

  const algorithmSelect = document.getElementById("algorithm-select");

  algorithmSelect.innerHTML = "";

  result.algorithms.forEach((algorithm) => {
    const option = document.createElement("option");

    option.value = algorithm;

    option.textContent = algorithm;

    algorithmSelect.appendChild(option);
  });

  // Set currently selected algorithm
  algorithmSelect.value = result.selected_algorithm;

  // Listen for algorithm changes
  algorithmSelect.addEventListener("change", async function () {
    try {
      const selectedAlgorithm = this.value;

      await selectAlgorithm(selectedAlgorithm);

      // Refresh dashboard for selected algorithm
      await refreshDashboard();

      showMessage(selectedAlgorithm + " selected successfully!");
    } catch (error) {
      showMessage("Algorithm Error: " + error.message);
    }
  });
}

// ==================================
// APPLICATION STATUS
// ==================================

window.addEventListener("online", function () {
  console.log("Internet connection restored.");
});

window.addEventListener("offline", function () {
  showMessage("Network connection lost.");
});
