import json
import os

from algorithms.epsilon_greedy import EpsilonGreedy
from algorithms.ucb import UCB
from algorithms.thompson_sampling import ThompsonSampling


MODEL_DIR = os.path.join(
    os.path.dirname(__file__),
    "trained_models"
)


def load_json(filename):

    filepath = os.path.join(MODEL_DIR, filename)

    if not os.path.exists(filepath):
        raise FileNotFoundError(
            f"Model file not found: {filepath}"
        )

    with open(filepath, "r") as file:
        return json.load(file)


def load_models():

    agents = {}

    # -------------------------
    # Load Epsilon-Greedy
    # -------------------------

    data = load_json("epsilon_greedy.json")

    epsilon_agent = EpsilonGreedy(
        data["boxes"],
        epsilon=data["epsilon"]
    )

    epsilon_agent.counts = {
        box: int(value)
        for box, value in data["counts"].items()
    }

    epsilon_agent.values = {
        box: float(value)
        for box, value in data["values"].items()
    }

    epsilon_agent.total_rounds = int(data["total_rounds"])

    agents["Epsilon-Greedy"] = epsilon_agent


    # -------------------------
    # Load UCB1
    # -------------------------

    data = load_json("ucb.json")

    ucb_agent = UCB(data["boxes"])

    ucb_agent.counts = {
        box: int(value)
        for box, value in data["counts"].items()
    }

    ucb_agent.values = {
        box: float(value)
        for box, value in data["values"].items()
    }

    ucb_agent.total_rounds = int(data["total_rounds"])

    agents["UCB1"] = ucb_agent


    # -------------------------
    # Load Thompson Sampling
    # -------------------------

    data = load_json("thompson_sampling.json")

    thompson_agent = ThompsonSampling(
        data["boxes"],
        max_reward=data["max_reward"]
    )

    thompson_agent.counts = {
        box: int(value)
        for box, value in data["counts"].items()
    }

    thompson_agent.values = {
        box: float(value)
        for box, value in data["values"].items()
    }

    thompson_agent.means = {
        box: float(value)
        for box, value in data["means"].items()
    }

    thompson_agent.variances = {
        box: float(value)
        for box, value in data["variances"].items()
    }

    thompson_agent.total_rounds = int(data["total_rounds"])

    thompson_agent.noise_variance = float(
        data["noise_variance"]
    )

    agents["Thompson Sampling"] = thompson_agent

    return agents