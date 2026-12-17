# Assignment 4: Polymer Classification and Identification

## 1. Problem Statement
Write a menu-driven Python program to classify PVC, PMMA, Teflon, Nylon-6, Nylon-6,6, Polyester, Phenol-formaldehyde resin, Urea-formaldehyde resin, Buna-N, and Buna-S, display their type, monomers, properties, and applications, and identify biodegradable polymers separately.

## 2. Algorithm
1. Start.
2. Store polymer details in a dictionary.
3. Display menu: 1. Search Polymer, 2. Show Biodegradable Polymers, 3. Exit.
4. If Choice 1: input polymer name and display its type, monomers, properties, and applications.
5. If Choice 2: display biodegradable polymers.
6. Repeat until Exit.
7. Stop.

## 3. Flowchart
```mermaid
flowchart TD
    A([Start]) --> B[/Display Menu: 1. Search / 2. Biodegradable / 3. Exit/]
    B --> C{Choice?}
    C -- 1 --> D[/Input Polymer Name/]
    D --> E[/Display Type, Monomers, Properties, Applications/]
    E --> B
    C -- 2 --> F[/Display Biodegradable Polymers/]
    F --> B
    C -- 3 --> G([End])
```

## 4. Python Source Code
```python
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
```

## 5. Test Cases & Outputs

**Test Case 1:**
Input: `choice = 1, name = PVC`
Output:
```text
Type: Thermoplastic
Monomers: Vinyl chloride
Properties: Rigid, flame-retardant
Applications: Pipes, cables
```

**Test Case 2:**
Input: `choice = 1, name = Buna-N`
Output:
```text
Type: Elastomer
Monomers: 1,3-Butadiene + Acrylonitrile
Properties: Oil and solvent resistant
Applications: Fuel hoses, oil seals
```

**Test Case 3:**
Input: `choice = 2`
Output:
```text
Biodegradable Polymers: PHBV, PLA, PGA
```

## 6. Chemistry Concept Explanation
Polymers are large molecules made of repeating monomers. Thermoplastics soften on heating, thermosetting polymers form rigid 3D cross-linked networks, and elastomers are elastic rubbers. Biodegradable polymers break down naturally by microorganisms.

## 7. Conclusion
Polymer classification helps engineers select suitable materials for construction, electrical insulation, automotive parts, and eco-friendly packaging.
