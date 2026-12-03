def are_you_playing_banjo(name):
    if name[0] in "Rr":
        return name + " plays banjo"
    return name + " does not play banjo"


print(are_you_playing_banjo("Martin"))   
print(are_you_playing_banjo("Rikke"))    
print(are_you_playing_banjo("bravo"))    
print(are_you_playing_banjo("rolf"))     