import random


class EpsilonGreedy:

    def __init__(self, boxes, epsilon=0.1):

        self.boxes = boxes
        self.epsilon = epsilon

        # Number of times each box is selected
        self.counts = {box: 0 for box in boxes}

        # Estimated average reward of each box
        self.values = {box: 0.0 for box in boxes}

        self.total_rounds = 0

    # Select next box
    def select_box(self):

        # Exploration
        if random.random() < self.epsilon:

            return random.choice(self.boxes)

        # Exploitation
        max_value = max(self.values.values())

        best_boxes = [
            box for box in self.boxes
            if self.values[box] == max_value
        ]

        return random.choice(best_boxes)

    # Update reward and learn
    def update(self, box, reward):

        self.counts[box] += 1

        self.total_rounds += 1

        # Update average reward
        n = self.counts[box]

        old_value = self.values[box]

        new_value = old_value + (reward - old_value) / n

        self.values[box] = new_value

    # Get learned values
    def get_estimates(self):

        return self.values

    # Get selection counts
    def get_counts(self):

        return self.counts

    # Recommend best box based on current estimates
    def best_box(self):

        max_value = max(self.values.values())

        best_boxes = [
            box for box in self.boxes
            if self.values[box] == max_value
        ]

        return random.choice(best_boxes)

    # Reset algorithm
    def reset(self):

        self.counts = {box: 0 for box in self.boxes}

        self.values = {box: 0.0 for box in self.boxes}

        self.total_rounds = 0