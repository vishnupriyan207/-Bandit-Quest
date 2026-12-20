import json
import os
import numpy as np

MODEL_DIR = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "trained_models"
)


def convert_numpy(value):

    if isinstance(value, np.generic):
        return value.item()

    raise TypeError(f"Cannot serialize {type(value)}")


def save_models(agents):

    os.makedirs(MODEL_DIR, exist_ok=True)

    for name, agent in agents.items():

        data = {
            "algorithm": name,
            "boxes": agent.boxes,
            "counts": agent.counts,
            "values": {
                box: float(value)
                for box, value in agent.values.items()
            },
            "total_rounds": agent.total_rounds
        }

        if name == "Epsilon-Greedy":

            data["epsilon"] = agent.epsilon
            filename = "epsilon_greedy.json"

        elif name == "UCB1":

            filename = "ucb.json"

        elif name == "Thompson Sampling":

            data["means"] = {
                box: float(value)
                for box, value in agent.means.items()
            }

            data["variances"] = {
                box: float(value)
                for box, value in agent.variances.items()
            }

            data["max_reward"] = agent.max_reward
            data["noise_variance"] = agent.noise_variance

            filename = "thompson_sampling.json"

        else:
            continue

        filepath = os.path.join(MODEL_DIR, filename)

        with open(filepath, "w", encoding="utf-8") as file:

            json.dump(
                data,
                file,
                indent=4,
                default=convert_numpy
            )

        print(f"Saved {name} successfully!")
        print(f"File: {filepath}")
        print(f"Size: {os.path.getsize(filepath)} bytes")