A = float(input("Enter absorbance (A): "))
epsilon = float(input("Enter molar absorptivity (epsilon): "))
l = float(input("Enter path length (cm): "))

c = A / (epsilon * l)
print("Concentration (c):", c, "mol/L")
