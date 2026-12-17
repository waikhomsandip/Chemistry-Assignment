polymers = {
    "pvc": ("Thermoplastic", "Vinyl chloride", "Rigid, flame-retardant", "Pipes, cables"),
    "pmma": ("Thermoplastic", "Methyl methacrylate", "Transparent, shatter-resistant", "Lenses, aircraft windows"),
    "teflon": ("Thermoplastic", "Tetrafluoroethylene", "Non-stick, chemically inert", "Cookware, gaskets"),
    "nylon-6": ("Thermoplastic", "Caprolactam", "High tensile strength, elastic", "Ropes, tire cords"),
    "nylon-6,6": ("Thermoplastic", "Hexamethylene diamine + Adipic acid", "Tough, heat-resistant", "Bristles, gears"),
    "polyester": ("Thermoplastic", "Ethylene glycol + Terephthalic acid", "Strong, wrinkle-resistant", "Bottles, textiles"),
    "phenol-formaldehyde resin": ("Thermosetting", "Phenol + Formaldehyde", "Hard, electrical insulator", "Switches, handles"),
    "urea-formaldehyde resin": ("Thermosetting", "Urea + Formaldehyde", "Hard, scratch-resistant", "Adhesives, tableware"),
    "buna-n": ("Elastomer", "1,3-Butadiene + Acrylonitrile", "Oil and solvent resistant", "Fuel hoses, oil seals"),
    "buna-s": ("Elastomer", "1,3-Butadiene + Styrene", "Abrasion-resistant", "Tires, shoe soles")
}

biodegradable = ["PHBV", "PLA", "PGA"]

while True:
    print("\n1. Search Polymer")
    print("2. Show Biodegradable Polymers")
    print("3. Exit")
    choice = input("Enter choice: ")

    if choice == "1":
        name = input("Enter polymer name: ").lower()
        if name in polymers:
            t, m, p, a = polymers[name]
            print("Type:", t)
            print("Monomers:", m)
            print("Properties:", p)
            print("Applications:", a)
        else:
            print("Polymer not found.")
    elif choice == "2":
        print("Biodegradable Polymers:", ", ".join(biodegradable))
    elif choice == "3":
        break
    else:
        print("Invalid choice.")
