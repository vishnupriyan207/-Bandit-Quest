// ==================================
// BANDIT QUEST CONFIGURATION
// ==================================

// Backend API URL
const API_BASE_URL = "https://bandit-quest.onrender.com";

// ==================================
// GAME CONFIGURATION
// ==================================

const GAME_CONFIG = {
  // Available treasure boxes
  boxes: ["A", "B", "C", "D", "E"],

  // Available reinforcement learning algorithms
  algorithms: ["Epsilon-Greedy", "UCB1", "Thompson Sampling"],

  // Default algorithm
  defaultAlgorithm: "Epsilon-Greedy",

  // Default game mode
  defaultMode: "manual",
};

// ==================================
// API ENDPOINTS
// ==================================

const API_ENDPOINTS = {
  health: "/api/health",

  boxes: "/api/boxes",

  algorithms: "/api/algorithms",

  selectAlgorithm: "/api/algorithm/select",

  playGame: "/api/game/play",

  gameStats: "/api/game/stats",

  resetGame: "/api/game/reset",

  dashboard: "/api/analytics/dashboard",

  boxAnalytics: "/api/analytics/boxes",

  comparison: "/api/analytics/comparison",

  distribution: "/api/analytics/distribution",

  learning: "/api/analytics/learning",
};
