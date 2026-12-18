def goals(la_liga_goals: int, champions_league_goals: int, copa_del_rey_goals: int) -> int:
    return la_liga_goals + champions_league_goals + copa_del_rey_goals


    print(goals(5, 10, 2))    # 17
print(goals(43, 10, 5))  # 58
print(goals(77, 21, 99))    # 0