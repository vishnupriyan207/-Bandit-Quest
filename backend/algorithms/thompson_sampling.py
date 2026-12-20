import numpy as np


class ThompsonSampling:

    def __init__(self, boxes, max_reward=5000):

        self.boxes = boxes

        self.max_reward = max_reward

        # Number of selections for each box
        self.counts = {box: 0 for box in boxes}

        # Estimated mean reward
        self.values = {box: 0.0 for box in boxes}

        # Prior mean for each box
        self.means = {box: 0.5 for box in boxes}

        # Prior variance for each box
        self.variances = {box: 1.0 for box in boxes}

        self.total_rounds = 0

        # Observation variance
        self.noise_variance = 1.0

    # Select next box
    def select_box(self):

        sampled_values = {}

        for box in self.boxes:

            # Sample from Gaussian distribution
            sampled_values[box] = np.random.normal(
                self.means[box],
                np.sqrt(self.variances[box])
            )

        # Select box with highest sampled value
        best_box = max(
            sampled_values,
            key=sampled_values.get
        )

        return best_box

    # Update learning
    def update(self, box, reward):

        if box not in self.boxes:
            raise ValueError("Invalid treasure box")

        # Normalize reward between 0 and 1
        normalized_reward = reward / self.max_reward

        self.counts[box] += 1

        self.total_rounds += 1

        n = self.counts[box]

        # Update observed average reward
        old_value = self.values[box]

        self.values[box] = old_value + (
            normalized_reward - old_value
        ) / n

        # Bayesian Gaussian update
        old_variance = self.variances[box]

        new_variance = 1 / (
            (1 / old_variance) +
            (1 / self.noise_variance)
        )

        new_mean = new_variance * (
            (self.means[box] / old_variance) +
            (normalized_reward / self.noise_variance)
        )

        self.means[box] = new_mean

        self.variances[box] = new_variance

    # Get estimated rewards in rupees
    def get_estimates(self):

        return {
            box: round(
                self.values[box] * self.max_reward,
                2
            )
            for box in self.boxes
        }

    # Get selection counts
    def get_counts(self):

        return self.counts

    # Get learned distribution parameters
    def get_distribution(self):

        return {
            box: {
                "mean": self.means[box],
                "variance": self.variances[box]
            }
            for box in self.boxes
        }

    # Recommend box with highest estimated average reward
    def best_box(self):

        return max(
            self.values,
            key=self.values.get
        )

    # Reset algorithm
    def reset(self):

        self.counts = {box: 0 for box in self.boxes}

        self.values = {box: 0.0 for box in self.boxes}

        self.means = {box: 0.5 for box in self.boxes}

        self.variances = {box: 1.0 for box in self.boxes}

        self.total_rounds = 0