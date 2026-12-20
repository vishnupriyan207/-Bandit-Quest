from environment.bandit_environment import BanditEnvironment

from algorithms.epsilon_greedy import EpsilonGreedy
from algorithms.ucb import UCB
from algorithms.thompson_sampling import ThompsonSampling
from save_models import save_models


# Training configuration
TOTAL_ROUNDS = 1000

# Create environment
game = BanditEnvironment()

boxes = game.get_boxes()


# Create three agents
agents = {
    "Epsilon-Greedy": EpsilonGreedy(boxes, epsilon=0.1),
    "UCB1": UCB(boxes),
    "Thompson Sampling": ThompsonSampling(boxes)
}


# Train each algorithm independently
for name, agent in agents.items():

    print(f"\nTraining {name}...")

    game.reset()

    for episode in range(TOTAL_ROUNDS):

        # Select box
        box = agent.select_box()

        # Generate reward
        reward = game.pull_box(box)

        # Update learning
        agent.update(box, reward)

    print(f"{name} training completed!")


# Display final results
print("\n========== FINAL TRAINING RESULTS ==========")

for name, agent in agents.items():

    print(f"\n{name}")

    print("Selection Counts:", agent.get_counts())

    print("Estimated Rewards:", agent.get_estimates())

    print("Recommended Box:", agent.best_box())
# Save trained models
print("\n========== SAVING TRAINED MODELS ==========")

save_models(agents)

print("\nAll models saved successfully!")
