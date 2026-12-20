class AnalyticsService:

    def __init__(self, game_service):

        # Connect GameService
        self.game_service = game_service

        print("Analytics Service Initialized!")

    # --------------------------------
    # Dashboard Analytics
    # --------------------------------

    def get_dashboard_analytics(self):

        stats = self.game_service.get_stats()

        return {
            "algorithm": stats["algorithm"],
            "total_rounds": stats["game_rounds"],
            "total_rewards": stats["game_rewards"],
            "average_reward": stats["average_reward"],
            "recommended_box": stats["recommended_box"],

            "selection_counts": stats["selection_counts"],

            "estimated_rewards": stats["estimated_rewards"]
        }

    # --------------------------------
    # Box Performance Analytics
    # --------------------------------

    def get_box_analytics(self):

        agent = self.game_service.agents[
            self.game_service.current_algorithm
        ]

        counts = agent.get_counts()
        estimates = agent.get_estimates()

        results = {}

        for box in self.game_service.game.get_boxes():

            results[box] = {
                "times_selected": int(counts[box]),
                "estimated_reward": float(estimates[box])
            }

        return results

    # --------------------------------
    # Algorithm Comparison
    # --------------------------------

    def get_algorithm_comparison(self):

        algorithms = self.game_service.get_all_algorithms()

        results = {}

        for name, data in algorithms.items():

            counts = data["selection_counts"]
            estimates = data["estimated_rewards"]

            total_selections = sum(counts.values())

            average_estimated_reward = (
                sum(
                    counts[box] * estimates[box]
                    for box in counts
                ) / total_selections
                if total_selections > 0
                else 0
            )

            results[name] = {

                "recommended_box": data["recommended_box"],

                "total_selections": int(total_selections),

                "average_estimated_reward": round(
                    float(average_estimated_reward), 2
                ),

                "estimated_rewards": estimates,

                "selection_counts": counts
            }

        return results

    # --------------------------------
    # Selection Distribution
    # --------------------------------

    def get_selection_distribution(self):

        agent = self.game_service.agents[
            self.game_service.current_algorithm
        ]

        counts = agent.get_counts()

        total = sum(counts.values())

        distribution = {}

        for box, count in counts.items():

            percentage = (
                (count / total) * 100
                if total > 0
                else 0
            )

            distribution[box] = {
                "count": int(count),
                "percentage": round(percentage, 2)
            }

        return distribution

    # --------------------------------
    # Learning Summary
    # --------------------------------

    def get_learning_summary(self):

        agent = self.game_service.agents[
            self.game_service.current_algorithm
        ]

        estimates = agent.get_estimates()

        recommended_box = agent.best_box()

        highest_estimate = estimates[recommended_box]

        return {
            "algorithm": self.game_service.current_algorithm,

            "recommended_box": recommended_box,

            "highest_estimated_reward": float(highest_estimate),

            "box_estimates": {
                box: float(value)
                for box, value in estimates.items()
            },

            "selection_counts": {
                box: int(value)
                for box, value in agent.get_counts().items()
            }
        }