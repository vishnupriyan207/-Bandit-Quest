from environment.bandit_environment import BanditEnvironment

from load_models import load_models
from save_models import save_models


class GameService:

    def __init__(self):

        # Create game environment
        self.game = BanditEnvironment()

        # Load previously trained algorithms
        self.agents = load_models()

        # Default algorithm
        self.current_algorithm = "Epsilon-Greedy"

        # Game statistics
        self.game_rounds = 0
        self.game_rewards = 0

        print("Game Service Initialized!")
        print("Trained Models Loaded Successfully!")

    # --------------------------------
    # Select Algorithm
    # --------------------------------

    def select_algorithm(self, algorithm):

        if algorithm not in self.agents:
            raise ValueError("Invalid algorithm")

        self.current_algorithm = algorithm

        return {
            "message": "Algorithm selected successfully",
            "algorithm": self.current_algorithm
        }

    # --------------------------------
    # Play Game
    # --------------------------------

    def play_round(self, box=None, mode="manual"):

        agent = self.agents[self.current_algorithm]

        # AI selects a box
        if mode == "ai":

            selected_box = agent.select_box()

        # Player selects a box
        elif mode == "manual":

            if box is None:
                raise ValueError("Please select a treasure box")

            if box not in self.game.get_boxes():
                raise ValueError("Invalid treasure box")

            selected_box = box

        else:
            raise ValueError("Invalid game mode")

        # Generate random reward
        reward = self.game.pull_box(selected_box)

        # Update algorithm learning
        agent.update(selected_box, reward)

        # Update game statistics
        self.game_rounds += 1
        self.game_rewards += reward

        # Save updated agent states
        save_models(self.agents)

        return {
            "algorithm": self.current_algorithm,
            "mode": mode,
            "selected_box": selected_box,
            "reward": int(reward),
            "total_rewards": int(self.game_rewards),
            "total_rounds": int(self.game_rounds),
            "recommended_box": agent.best_box()
        }

    # --------------------------------
    # Get Game Statistics
    # --------------------------------

    def get_stats(self):

        agent = self.agents[self.current_algorithm]

        return {
            "algorithm": self.current_algorithm,

            "game_rounds": int(self.game_rounds),

            "game_rewards": int(self.game_rewards),

            "average_reward": (
                round(float(self.game_rewards / self.game_rounds), 2)
                if self.game_rounds > 0
                else 0
            ),

            "selection_counts": {
                box: int(value)
                for box, value in agent.get_counts().items()
            },

            "estimated_rewards": {
                box: float(value)
                for box, value in agent.get_estimates().items()
            },

            "recommended_box": agent.best_box()
        }

    # --------------------------------
    # Get All Algorithm Statistics
    # --------------------------------

    def get_all_algorithms(self):

        results = {}

        for name, agent in self.agents.items():

            results[name] = {

                "selection_counts": {
                    box: int(value)
                    for box, value in agent.get_counts().items()
                },

                "estimated_rewards": {
                    box: float(value)
                    for box, value in agent.get_estimates().items()
                },

                "recommended_box": agent.best_box()
            }

        return results

    # --------------------------------
    # Reset Current Game Session
    # --------------------------------

    def reset_game(self):

        # Reset environment statistics
        self.game.reset()

        # Reset current session statistics
        self.game_rounds = 0
        self.game_rewards = 0

        return {
            "message": "Game session reset successfully",
            "game_rounds": int(self.game_rounds),
            "game_rewards": int(self.game_rewards)
        }