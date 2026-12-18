def rps(p1: str, p2: str) -> str:
    if p1 == p2:
        return "Draw!"

    winning_moves = {
        "rock": "scissors",
        "scissors": "paper",
        "paper": "rock",
    }

    if winning_moves[p1] == p2:
        return "Player 1 won!"
    return "Player 2 won!"

    print(rps("scissors", "paper"))  # "Player 1 won!"
print(rps("scissors", "rock"))   # "Player 2 won!"
print(rps("paper", "paper"))     # "Draw!"