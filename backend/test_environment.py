from environment.bandit_environment import BanditEnvironment

game = BanditEnvironment()

print("Available Boxes:", game.get_boxes())

for i in range(10):

    box = "A"

    reward = game.pull_box(box)

    print(f"Round {i+1}: Box {box} → ₹{reward}")

print("\nGame Statistics:")
print(game.get_stats())

print("\nExpected Rewards:")
print(game.get_expected_rewards())