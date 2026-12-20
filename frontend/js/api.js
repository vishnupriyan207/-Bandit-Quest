// ==================================
// API CONNECTION
// ==================================

// Reusable API request function

async function apiRequest(endpoint, method = "GET", data = null) {
  try {
    const options = {
      method: method,
      headers: {
        "Content-Type": "application/json",
      },
    };

    // Add request body for POST requests
    if (data !== null) {
      options.body = JSON.stringify(data);
    }

    const response = await fetch(API_BASE_URL + endpoint, options);

    const result = await response.json();

    // Check API response
    if (!response.ok) {
      throw new Error(result.detail || "Something went wrong");
    }

    return result;
  } catch (error) {
    console.error("API Error:", error.message);

    throw error;
  }
}

// ==================================
// 1. CHECK BACKEND CONNECTION
// ==================================

async function checkBackend() {
  return await apiRequest(API_ENDPOINTS.health);
}

// ==================================
// 2. GET TREASURE BOXES
// ==================================

async function getBoxes() {
  return await apiRequest(API_ENDPOINTS.boxes);
}

// ==================================
// 3. GET AVAILABLE ALGORITHMS
// ==================================

async function getAlgorithms() {
  return await apiRequest(API_ENDPOINTS.algorithms);
}

// ==================================
// 4. SELECT ALGORITHM
// ==================================

async function selectAlgorithm(algorithm) {
  return await apiRequest(API_ENDPOINTS.selectAlgorithm, "POST", {
    algorithm: algorithm,
  });
}

// ==================================
// 5. PLAY GAME
// ==================================

async function playGame(mode, box = null) {
  return await apiRequest(API_ENDPOINTS.playGame, "POST", {
    mode: mode,
    box: box,
  });
}

// ==================================
// 6. GET GAME STATISTICS
// ==================================

async function getGameStats() {
  return await apiRequest(API_ENDPOINTS.gameStats);
}

// ==================================
// 7. RESET GAME
// ==================================

async function resetGame() {
  return await apiRequest(API_ENDPOINTS.resetGame, "POST");
}

// ==================================
// 8. GET DASHBOARD ANALYTICS
// ==================================

async function getDashboardAnalytics() {
  return await apiRequest(API_ENDPOINTS.dashboard);
}

// ==================================
// 9. GET BOX ANALYTICS
// ==================================

async function getBoxAnalytics() {
  return await apiRequest(API_ENDPOINTS.boxAnalytics);
}

// ==================================
// 10. GET ALGORITHM COMPARISON
// ==================================

async function getAlgorithmComparison() {
  return await apiRequest(API_ENDPOINTS.comparison);
}

// ==================================
// 11. GET SELECTION DISTRIBUTION
// ==================================

async function getSelectionDistribution() {
  return await apiRequest(API_ENDPOINTS.distribution);
}

// ==================================
// 12. GET LEARNING SUMMARY
// ==================================

async function getLearningSummary() {
  return await apiRequest(API_ENDPOINTS.learning);
}
