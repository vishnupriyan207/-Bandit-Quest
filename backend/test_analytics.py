from services.game_service import GameService

from services.analytics_service import AnalyticsService


# Initialize Game Service
game = GameService()

# Initialize Analytics Service
analytics = AnalyticsService(game)


# Play some rounds
print("\n========== PLAYING GAME ==========")

game.play_round(box="A", mode="manual")
game.play_round(box="B", mode="manual")
game.play_round(box="E", mode="manual")
game.play_round(mode="ai")


# Dashboard Analytics
print("\n========== DASHBOARD ANALYTICS ==========")

print(analytics.get_dashboard_analytics())


# Box Analytics
print("\n========== BOX ANALYTICS ==========")

print(analytics.get_box_analytics())


# Algorithm Comparison
print("\n========== ALGORITHM COMPARISON ==========")

print(analytics.get_algorithm_comparison())


# Selection Distribution
print("\n========== SELECTION DISTRIBUTION ==========")

print(analytics.get_selection_distribution())


# Learning Summary
print("\n========== LEARNING SUMMARY ==========")

print(analytics.get_learning_summary())