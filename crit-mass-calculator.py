arts = int(input("How many artifacts?\n"))

for i in range(arts):
    print(f"\n--- Артефакт №{i+1} ---")
    crit_dmg = float(input("Crit DMG (%):\n"))
    crit_chance = float(input("Crit Chance (%):\n"))
    
    crit_mass = crit_dmg + crit_chance * 2
    
    print(f"Critical Mass (CV): {round(crit_mass, 1)}")
