// ==================================
// GAME VARIABLES
// ==================================

let selectedBox = null;

// ==================================
// SELECT TREASURE BOX
// ==================================

function initializeTreasureBoxes() {
  const treasureBoxes = document.querySelectorAll(".treasure-box");

  treasureBoxes.forEach((box) => {
    box.addEventListener("click", function () {
      const gameMode = document.getElementById("game-mode").value;

      // Box selection is allowed only in manual mode
      if (gameMode === "ai") {
        showMessage("AI Mode: The AI selects the treasure box!");
        return;
      }

      // Remove previous selection
      treasureBoxes.forEach((item) => {
        item.classList.remove("selected");
      });

      // Select clicked box
      this.classList.add("selected");

      selectedBox = this.dataset.box;

      showMessage("You selected Box " + selectedBox);
    });
  });
}

// ==================================
// CHANGE GAME MODE
// ==================================

function initializeGameMode() {
  const gameMode = document.getElementById("game-mode");

  gameMode.addEventListener("change", function () {
    selectedBox = null;

    // Remove previous selection
    document.querySelectorAll(".treasure-box").forEach((box) => {
      box.classList.remove("selected");
    });

    if (this.value === "ai") {
      showMessage("AI Mode activated. AI will choose a box.");
    } else {
      showMessage("Manual Mode activated. Choose your box.");
    }
  });
}

// ==================================
// PLAY GAME
// ==================================

async function handlePlayGame() {
  const playButton = document.getElementById("play-button");

  const mode = document.getElementById("game-mode").value;

  // Manual mode requires box selection
  if (mode === "manual" && selectedBox === null) {
    showMessage("Please select a treasure box first!");

    return;
  }

  try {
    playButton.disabled = true;
    playButton.textContent = "Playing...";

    // Send request to backend
    const result = await playGame(mode, mode === "manual" ? selectedBox : null);

    // Display result
    displayGameResult(result);

    // Refresh dashboard
    await refreshDashboard();

    // Clear previous box selection
    selectedBox = null;

    document.querySelectorAll(".treasure-box").forEach((box) => {
      box.classList.remove("selected");
    });

    showMessage("Round completed successfully!");
  } catch (error) {
    showMessage("Error: " + error.message);
  } finally {
    playButton.disabled = false;
    playButton.textContent = "🎮 Play Game";
  }
}

// ==================================
// DISPLAY GAME RESULT
// ==================================

function displayGameResult(result) {
  document.getElementById("result-box").textContent =
    "Box " + result.selected_box;

  document.getElementById("result-reward").textContent = "₹" + result.reward;

  document.getElementById("result-recommendation").textContent =
    "Box " + result.recommended_box;

  // Update AI recommendation
  document.getElementById("ai-recommendation").textContent =
    "Box " + result.recommended_box;

  document.getElementById("ai-explanation").textContent =
    "The AI has updated its learning using the latest reward.";
}

// ==================================
// DISPLAY MESSAGE
// ==================================

function showMessage(message) {
  let messageElement = document.getElementById("game-message");

  if (!messageElement) {
    messageElement = document.createElement("p");

    messageElement.id = "game-message";

    messageElement.style.textAlign = "center";
    messageElement.style.marginTop = "15px";
    messageElement.style.color = "#f5c542";

    document.querySelector(".game-actions").after(messageElement);
  }

  messageElement.textContent = message;
}

// ==================================
// RESET GAME
// ==================================

async function handleResetGame() {
  const resetButton = document.getElementById("reset-button");

  try {
    resetButton.disabled = true;

    await resetGame();

    selectedBox = null;

    // Clear selected treasure box
    document.querySelectorAll(".treasure-box").forEach((box) => {
      box.classList.remove("selected");
    });

    // Clear previous result
    document.getElementById("result-box").textContent = "-";

    document.getElementById("result-reward").textContent = "₹0";

    document.getElementById("result-recommendation").textContent = "-";

    document.getElementById("ai-recommendation").textContent = "-";

    document.getElementById("ai-explanation").textContent =
      "Play the game to see the AI recommendation.";

    // Refresh dashboard
    await refreshDashboard();

    showMessage("Game session reset successfully!");
  } catch (error) {
    showMessage("Reset Error: " + error.message);
  } finally {
    resetButton.disabled = false;
  }
}

// ==================================
// INITIALIZE GAME EVENTS
// ==================================

function initializeGame() {
  initializeTreasureBoxes();

  initializeGameMode();

  document
    .getElementById("play-button")
    .addEventListener("click", handlePlayGame);

  document
    .getElementById("reset-button")
    .addEventListener("click", handleResetGame);
}
