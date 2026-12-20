from environment.bandit_environment import BanditEnvironment
from algorithms.thompson_sampling import ThompsonSampling


# Create environment
game = BanditEnvironment()

# Get available boxes
boxes = game.get_boxes()

# Create Thompson Sampling agent
agent = ThompsonSampling(boxes)


# Play 100 rounds
for i in range(100):

    # AI selects box
    box = agent.select_box()

    # Generate reward
    reward = game.pull_box(box)

    # AI learns
    agent.update(box, reward)

    print(f"Round {i+1}: Box {box} → ₹{reward}")


# Display results
print("\n========== THOMPSON SAMPLING RESULTS ==========")

print("\nSelection Counts:")
print(agent.get_counts())

print("\nEstimated Rewards:")
print(agent.get_estimates())

print("\nDistribution Parameters:")
print(agent.get_distribution())

print("\nAI Recommended Box:")
print(agent.best_box())

print("\nTotal Rewards:")
print(game.total_rewards)