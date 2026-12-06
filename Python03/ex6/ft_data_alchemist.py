import random

if __name__ == "__main__":
    print("=== Game Data Alchemist ===\n")
    players = ["Alice", "bob", "Charlie", "dylan", "Emma",
               "Gregory", "john", "kevin", "Liam"]
    players_uppercase = [player.capitalize() for player in players]
    players_only_uppercase = [player for player in players
                              if player == player.capitalize()]
    print(f"Initial list of players: {players}")
    print(f"New list with all names capitalized: {players_uppercase}")
    print(f"New list of capitalized names only: {players_only_uppercase}\n")

    players_scores = {player: random.randint(1, 999)
                      for player in players_uppercase}
    average = sum(players_scores.values()) / len(players_scores)
    high_scores = {name: players_scores[name] for name in players_scores
                   if players_scores[name] > average}
    print(f"Score dict: {players_scores}")
    print(f"Score average is {round(average, 2)}")
    print(f"High scores: {high_scores}")
