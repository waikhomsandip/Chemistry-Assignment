def calc_vi(v40, v100):
    # Reference L and H values for v100 = 10 cSt (scaled for simplicity)
    L = 11.5 * v100
    H = 6.65 * v100
    return ((L - v40) / (L - H)) * 100

v40 = float(input("Enter viscosity at 40 C (cSt): "))
v100 = float(input("Enter viscosity at 100 C (cSt): "))
ratio = v40 / v100
vi1 = calc_vi(v40, v100)

flash = float(input("Enter Flash Point (C): "))
fire = float(input("Enter Fire Point (C): "))
cloud = float(input("Enter Cloud Point (C): "))
pour = float(input("Enter Pour Point (C): "))

print("Viscosity Ratio:", round(ratio, 2))
print("Viscosity Index (VI):", round(vi1, 2))
if fire > flash:
    print("Fire point is higher than Flash point (Valid)")
else:
    print("Warning: Fire point is not higher than Flash point")
print("Cloud Point:", cloud, "C")
print("Pour Point:", pour, "C")

print("\nCompare with Second Lubricant:")
v40_2 = float(input("Enter Lubricant 2 viscosity at 40 C (cSt): "))
v100_2 = float(input("Enter Lubricant 2 viscosity at 100 C (cSt): "))
vi2 = calc_vi(v40_2, v100_2)

print("Lubricant 1 VI:", round(vi1, 2))
print("Lubricant 2 VI:", round(vi2, 2))
if vi1 > vi2:
    print("Lubricant 1 has higher Viscosity Index.")
elif vi2 > vi1:
    print("Lubricant 2 has higher Viscosity Index.")
else:
    print("Both have equal Viscosity Index.")
