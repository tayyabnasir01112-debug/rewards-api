from fastapi import FastAPI
from service import calculate_rewards

app = FastAPI(title="Rewards API")

@app.get("/rewards")
def get_rewards():
    return calculate_rewards()