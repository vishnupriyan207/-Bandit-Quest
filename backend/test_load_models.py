from load_models import load_models


agents = load_models()

print("\n========== LOADED MODELS ==========")

for name, agent in agents.items():

    print(f"\n{name}")

    print("Selection Counts:", agent.get_counts())
    print("Estimated Rewards:", agent.get_estimates())
    print("Recommended Box:", agent.best_box())

print("\nAll models loaded successfully!")