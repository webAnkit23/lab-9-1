tournament = {
    "India": [
        {"name": "Rohit", "Runs": 250, "Wicket": 1},
        {"name": "Virat", "Runs": 300, "Wicket": 3},
        {"name": "Jasprit", "Runs": 40, "Wicket": 10}
    ],
    "Australia": [
        {"name": "Smith", "Runs": 270, "Wicket": 1},
        {"name": "Warner", "Runs": 260, "Wicket": 0},
        {"name": "Starc", "Runs": 30, "Wicket": 10}
    ]
}

player_score = lambda p: p["Runs"] + p["Wicket"] * 20

team_scores = {team: sum(player_score(p) for p in players) for team, players in tournament.items()}

best_team, best_player_data = max(
    ((team, max(players, key=player_score)) for team, players in tournament.items()),
    key=lambda x: player_score(x[1])
)

best_player = best_player_data["name"]
best_score = player_score(best_player_data)

winner = lambda i, a: "India" if i > a else ("Australia" if a > i else "Match Tied")

print("India Total Score:", team_scores["India"])
print("Australia Total Score:", team_scores["Australia"])
print("\nWinner Team:", winner(team_scores["India"], team_scores["Australia"]))
print(f"Player of the Series: {best_player} from {best_team} (Score: {best_score})")
