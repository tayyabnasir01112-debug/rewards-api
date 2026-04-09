# Rewards API (Python FastAPI)

This project calculates customer reward points based on transactions over a 3-month period.

## Rules
- 2 points for every dollar spent over $100
- 1 point for every dollar spent between $50 and $100

## Example
$120 purchase = 90 points

## Run Locally

```bash
pip install -r requirements.txt
uvicorn main:app --reload