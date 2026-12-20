// ==================================
// REFRESH COMPLETE DASHBOARD
// ==================================

async function refreshDashboard() {
  try {
    await updateGameStats();

    await updateBoxAnalytics();

    await updateSelectionDistribution();

    await updateLearningSummary();

    await updateAlgorithmComparison();
  } catch (error) {
    console.error("Dashboard Error:", error.message);
  }
}

// ==================================
// 1. UPDATE GAME STATISTICS
// ==================================

async function updateGameStats() {
  const stats = await getDashboardAnalytics();

  document.getElementById("total-rewards").textContent =
    "₹" + stats.total_rewards;

  document.getElementById("total-rounds").textContent = stats.total_rounds;

  document.getElementById("average-reward").textContent =
    "₹" + stats.average_reward;

  document.getElementById("recommended-box").textContent =
    "Box " + stats.recommended_box;
}

// ==================================
// 2. BOX ANALYTICS
// ==================================

async function updateBoxAnalytics() {
  const data = await getBoxAnalytics();

  const selectionContainer = document.getElementById("selection-counts");

  const rewardContainer = document.getElementById("estimated-rewards");

  selectionContainer.innerHTML = "";

  rewardContainer.innerHTML = "";

  for (const box in data) {
    const boxData = data[box];

    // Selection counts
    const selectionItem = document.createElement("p");

    selectionItem.textContent = `Box ${box}: ${boxData.times_selected} selections`;

    selectionContainer.appendChild(selectionItem);

    // Estimated rewards
    const rewardItem = document.createElement("p");

    rewardItem.textContent = `Box ${box}: ₹${Number(boxData.estimated_reward).toFixed(2)}`;

    rewardContainer.appendChild(rewardItem);
  }
}

// ==================================
// 3. SELECTION DISTRIBUTION
// ==================================

async function updateSelectionDistribution() {
  const data = await getSelectionDistribution();

  const container = document.getElementById("selection-distribution");

  container.innerHTML = "";

  for (const box in data) {
    const boxData = data[box];

    const wrapper = document.createElement("div");

    wrapper.style.marginBottom = "15px";

    const label = document.createElement("p");

    label.textContent = `Box ${box} - ${boxData.percentage}% (${boxData.count})`;

    const progress = document.createElement("div");

    progress.style.width = "100%";
    progress.style.height = "10px";
    progress.style.background = "#334155";
    progress.style.borderRadius = "10px";
    progress.style.overflow = "hidden";

    const bar = document.createElement("div");

    bar.style.width = boxData.percentage + "%";
    bar.style.height = "100%";
    bar.style.background = "#f5c542";
    bar.style.borderRadius = "10px";
    bar.style.transition = "width 0.5s";

    progress.appendChild(bar);

    wrapper.appendChild(label);

    wrapper.appendChild(progress);

    container.appendChild(wrapper);
  }
}

// ==================================
// 4. LEARNING SUMMARY
// ==================================

async function updateLearningSummary() {
  const data = await getLearningSummary();

  const container = document.getElementById("learning-summary");

  container.innerHTML = "";

  const algorithm = document.createElement("p");

  algorithm.textContent = "Algorithm: " + data.algorithm;

  const recommendation = document.createElement("p");

  recommendation.textContent = "Recommended Box: " + data.recommended_box;

  const highestReward = document.createElement("p");

  highestReward.textContent =
    "Highest Estimated Reward: ₹" +
    Number(data.highest_estimated_reward).toFixed(2);

  container.appendChild(algorithm);

  container.appendChild(recommendation);

  container.appendChild(highestReward);
}

// ==================================
// 5. ALGORITHM COMPARISON
// ==================================

async function updateAlgorithmComparison() {
  const data = await getAlgorithmComparison();

  const container = document.getElementById("algorithm-comparison");

  container.innerHTML = "";

  for (const algorithm in data) {
    const algorithmData = data[algorithm];

    const card = document.createElement("div");

    card.className = "comparison-card";

    const title = document.createElement("h3");

    title.textContent = algorithm;

    const recommended = document.createElement("p");

    recommended.textContent =
      "Recommended Box: " + algorithmData.recommended_box;

    const selections = document.createElement("p");

    selections.textContent =
      "Total Selections: " + algorithmData.total_selections;

    const average = document.createElement("p");

    average.textContent =
      "Average Estimated Reward: ₹" +
      Number(algorithmData.average_estimated_reward).toFixed(2);

    card.appendChild(title);

    card.appendChild(recommended);

    card.appendChild(selections);

    card.appendChild(average);

    container.appendChild(card);
  }
}
