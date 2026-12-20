from services.game_service import GameService


# Initialize game
game = GameService()


# Select algorithm
game.select_algorithm("Epsilon-Greedy")


print("\n========== MANUAL MODE ==========")

# Player selects Box E
result = game.play_round(box="E", mode="manual")

print(result)


print("\n========== AI MODE ==========")

# AI automatically selects a box
result = game.play_round(mode="ai")

print(result)


print("\n========== GAME STATISTICS ==========")

print(game.get_stats())


print("\n========== ALL ALGORITHMS ==========")

print(game.get_all_algorithms())