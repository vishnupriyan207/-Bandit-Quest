import math
import random


class UCB:

    def __init__(self, boxes, max_reward=5000):

        self.boxes = boxes
        self.max_reward = max_reward

        self.counts = {box: 0 for box in boxes}
        self.values = {box: 0.0 for box in boxes}

        self.total_rounds = 0

    # ==================================
    # SELECT BOX USING UCB1
    # ==================================

    def select_box(self):

        # First explore every box
        for box in self.boxes:

            if self.counts[box] == 0:
                return box

        ucb_values = {}

        for box in self.boxes:

            average_reward = self.values[box]

            exploration_bonus = math.sqrt(
                (2 * math.log(self.total_rounds))
                / self.counts[box]
            )

            ucb_values[box] = (
                average_reward + exploration_bonus
            )

        return max(
            ucb_values,
            key=ucb_values.get
        )

    # ==================================
    # UPDATE REWARD
    # ==================================

    def update(self, box, reward):

        if box not in self.boxes:
            raise ValueError("Invalid treasure box")

        # Normalize reward between 0 and 1
        normalized_reward = reward / self.max_reward

        self.counts[box] += 1
        self.total_rounds += 1

        n = self.counts[box]

        old_value = self.values[box]

        new_value = old_value + (
            normalized_reward - old_value
        ) / n

        self.values[box] = new_value

    # ==================================
    # GET ESTIMATED REWARDS
    # ==================================

    def get_estimates(self):

        return {
            box: round(
                self.values[box] * self.max_reward,
                2
            )
            for box in self.boxes
        }

    # ==================================
    # GET SELECTION COUNTS
    # ==================================

    def get_counts(self):

        return self.counts

    # ==================================
    # GET UCB SCORES
    # ==================================

    def get_ucb_scores(self):

        scores = {}

        for box in self.boxes:

            if self.counts[box] == 0:

                scores[box] = float("inf")

            else:

                exploration_bonus = math.sqrt(
                    (2 * math.log(self.total_rounds))
                    / self.counts[box]
                )

                scores[box] = (
                    self.values[box] + exploration_bonus
                )

        return scores

    # ==================================
    # FIND BEST BOX
    # ==================================

    def best_box(self):

        return max(
            self.values,
            key=self.values.get
        )

    # ==================================
    # RESET
    # ==================================

    def reset(self):

        self.counts = {
            box: 0 for box in self.boxes
        }

        self.values = {
            box: 0.0 for box in self.boxes
        }

        self.total_rounds = 0