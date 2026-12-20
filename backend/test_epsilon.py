from environment.bandit_environment import BanditEnvironment
from algorithms.epsilon_greedy import EpsilonGreedy


# Create environment
game = BanditEnvironment()

# Get boxes
boxes = game.get_boxes()

# Create algorithm
agent = EpsilonGreedy(boxes, epsilon=0.1)


# Play 100 rounds
for i in range(100):

    # AI selects a box
    box = agent.select_box()

    # Environment generates reward
    reward = game.pull_box(box)

    # AI learns from reward
    agent.update(box, reward)

    print(f"Round {i+1}: Box {box} → ₹{reward}")


# Display results
print("\n========== AI LEARNING RESULTS ==========")

print("Selection Counts:")
print(agent.get_counts())

print("\nEstimated Rewards:")
print(agent.get_estimates())

print("\nAI Recommended Box:")
print(agent.best_box())

print("\nTotal Rewards:")
print(game.total_rewards)