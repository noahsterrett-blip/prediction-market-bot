
from decimal import Decimal

team = input("Enter the team name: ")

kalshi_yes = Decimal(input("Kalshi YES price: "))
kalshi_no = Decimal(input("Kalshi NO price: "))

polymarket_yes = Decimal(input("Polymarket YES price: "))
polymarket_no = Decimal(input("Polymarket NO price: "))

quantity = int(input("Number of contracts: "))

def calculate_profit(yes_price, no_price):

    combined_cost = yes_price + no_price

    profit = Decimal("1.00") - combined_cost

    return profit

direction_one = calculate_profit(kalshi_yes, polymarket_no)

direction_two = calculate_profit(kalshi_no, polymarket_yes)

print("\n--- ARBITRAGE ANALYSIS ---")

print("Team:", team)

print("Kalshi YES + Polymarket NO:", direction_one)

print("Kalshi NO + Polymarket YES:", direction_two)

best_profit = max(direction_one, direction_two)

if best_profit > 0:

    total_profit = best_profit * quantity

    print("\nPotential arbitrage opportunity detected!")

    print("Profit per contract:", best_profit)

    print("Total potential profit:", total_profit)

else:

    print("\nNo theoretical arbitrage opportunity detected.")
