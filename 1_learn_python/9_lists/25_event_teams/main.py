def split_players_into_teams(players):
    even_players = players[0:len(players):2]
    odd_players = players[1:len(players):2]
    return even_players, odd_players
