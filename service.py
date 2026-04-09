from collections import defaultdict
from data import transactions

def calculate_points(amount: float) -> int:
    points = 0

    if amount > 100:
        points += int((amount - 100) * 2)
        amount = 100

    if amount > 50:
        points += int(amount - 50)

    return points


def calculate_rewards():
    result = {}

    for txn in transactions:
        customer_id = txn.customer_id
        month = txn.date.strftime("%B")

        points = calculate_points(txn.amount)

        if customer_id not in result:
            result[customer_id] = {
                "customerId": customer_id,
                "monthlyPoints": defaultdict(int),
                "totalPoints": 0
            }

        result[customer_id]["monthlyPoints"][month] += points
        result[customer_id]["totalPoints"] += points

    final_result = []

    for customer in result.values():
        customer["monthlyPoints"] = dict(customer["monthlyPoints"])
        final_result.append(customer)

    return final_result