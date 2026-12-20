import numpy as np


class BanditEnvironment:

    def __init__(self):

        # Five treasure boxes
        self.boxes = {
            "A": [10, 20, 50, 100],
            "B": [50, 100, 200, 500],
            "C": [0, 100, 300, 1000],
            "D": [20, 50, 100, 200],
            "E": [100, 500, 1000, 5000]
        }

        # Hidden reward probabilities
        self.probabilities = {
            "A": [0.40, 0.30, 0.20, 0.10],
            "B": [0.40, 0.30, 0.20, 0.10],
            "C": [0.50, 0.25, 0.15, 0.10],
            "D": [0.40, 0.30, 0.20, 0.10],
            "E": [0.50, 0.25, 0.15, 0.10]
        }

        self.total_rewards = 0
        self.total_rounds = 0

    # Generate random reward
    def pull_box(self, box):

        if box not in self.boxes:
            raise ValueError("Invalid treasure box")

        rewards = self.boxes[box]

        probabilities = self.probabilities[box]

        reward = np.random.choice(
            rewards,
            p=probabilities
        )

        self.total_rewards += reward
        self.total_rounds += 1

        return reward

    # Get available boxes
    def get_boxes(self):

        return list(self.boxes.keys())

    # Reset game
    def reset(self):

        self.total_rewards = 0
        self.total_rounds = 0

    # Get game statistics
    def get_stats(self):

        return {
            "total_rewards": self.total_rewards,
            "total_rounds": self.total_rounds
        }

    # Calculate expected reward for each box
    def get_expected_rewards(self):

        expected_rewards = {}

        for box in self.boxes:

            expected = np.dot(
                self.boxes[box],
                self.probabilities[box]
            )

            expected_rewards[box] = round(float(expected), 2)

        return expected_rewards