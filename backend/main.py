import os
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional

from services.game_service import GameService
from services.analytics_service import AnalyticsService


# ---------------------------------------
# Initialize FastAPI
# ---------------------------------------

app = FastAPI(
    title="Bandit Quest API",
    description="Multi-Armed Bandit Reinforcement Learning Game",
    version="1.0.0"
)


# ---------------------------------------
# CORS Configuration
# ---------------------------------------

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5500",
        "http://localhost:5500",

        # Vercel frontend
        "https://bandit-quest-frontend-rf8v-vishnupriyan-gs-projects.vercel.app"
    ],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ---------------------------------------
# Initialize Services
# ---------------------------------------

game_service = GameService()

analytics_service = AnalyticsService(game_service)


# ---------------------------------------
# Request Models
# ---------------------------------------

class AlgorithmRequest(BaseModel):

    algorithm: str


class PlayRequest(BaseModel):

    mode: str = "manual"

    box: Optional[str] = None


# ---------------------------------------
# Root Endpoint
# ---------------------------------------

@app.get("/")
def home():

    return {
        "message": "Welcome to Bandit Quest API",
        "status": "running"
    }


# ---------------------------------------
# Health Check
# ---------------------------------------

@app.get("/api/health")
def health_check():

    return {
        "status": "healthy",
        "message": "Bandit Quest backend is running"
    }


# ---------------------------------------
# Get Available Boxes
# ---------------------------------------

@app.get("/api/boxes")
def get_boxes():

    return {
        "boxes": game_service.game.get_boxes()
    }


# ---------------------------------------
# Get Available Algorithms
# ---------------------------------------

@app.get("/api/algorithms")
def get_algorithms():

    return {
        "algorithms": list(game_service.agents.keys()),
        "selected_algorithm": game_service.current_algorithm
    }


# ---------------------------------------
# Select Algorithm
# ---------------------------------------

@app.post("/api/algorithm/select")
def select_algorithm(request: AlgorithmRequest):

    try:

        return game_service.select_algorithm(
            request.algorithm
        )

    except ValueError as error:

        raise HTTPException(
            status_code=400,
            detail=str(error)
        )


# ---------------------------------------
# Play Game
# ---------------------------------------

@app.post("/api/game/play")
def play_game(request: PlayRequest):

    try:

        return game_service.play_round(
            box=request.box,
            mode=request.mode
        )

    except ValueError as error:

        raise HTTPException(
            status_code=400,
            detail=str(error)
        )


# ---------------------------------------
# Get Game Statistics
# ---------------------------------------

@app.get("/api/game/stats")
def get_game_stats():

    return game_service.get_stats()


# ---------------------------------------
# Reset Game
# ---------------------------------------

@app.post("/api/game/reset")
def reset_game():

    return game_service.reset_game()


# ---------------------------------------
# Dashboard Analytics
# ---------------------------------------

@app.get("/api/analytics/dashboard")
def dashboard_analytics():

    return analytics_service.get_dashboard_analytics()


# ---------------------------------------
# Box Analytics
# ---------------------------------------

@app.get("/api/analytics/boxes")
def box_analytics():

    return analytics_service.get_box_analytics()


# ---------------------------------------
# Algorithm Comparison
# ---------------------------------------

@app.get("/api/analytics/comparison")
def algorithm_comparison():

    return analytics_service.get_algorithm_comparison()


# ---------------------------------------
# Selection Distribution
# ---------------------------------------

@app.get("/api/analytics/distribution")
def selection_distribution():

    return analytics_service.get_selection_distribution()


# ---------------------------------------
# Learning Summary
# ---------------------------------------

@app.get("/api/analytics/learning")
def learning_summary():

    return analytics_service.get_learning_summary()