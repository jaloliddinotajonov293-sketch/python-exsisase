def nb_year_batafsil(p0, percent, aug, p):
    years = 0
    print(f"Boshlanish: {p0} kishi (Maqsad: {p})")
    
    while p0 < p:
        p0 = int(p0 + p0 * (percent / 100) + aug)
        years += 1
        print(f"{years}-yil oxirida: {p0} kishi")
        
    return years

natija = nb_year_batafsil(1000, 10, 50, 1400)
print("Jami yillar:", natija)