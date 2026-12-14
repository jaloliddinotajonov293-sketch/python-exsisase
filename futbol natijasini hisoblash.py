def points(games):
    total_points = 0
    
    for game in games:
        x, y = game.split(":")
        x = int(x)
        y = int(y)
        
        if x > y:
            total_points += 3
        elif x == y:
            total_points += 1
            
    return total_points


natija = points(["3:1", "2:2", "0:1", "4:0", "1:1", "2:3", "1:0", "0:0", "3:2", "1:2"])
print("Jami ochko:", natija)