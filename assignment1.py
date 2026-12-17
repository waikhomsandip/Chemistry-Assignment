W = float(input("Enter volume of water sample (mL): "))
E = float(input("Enter volume of EDTA consumed (mL): "))
M = float(input("Enter molarity of EDTA: "))

H = (E * M * 100000) / W

if H < 75:
    C = "Soft"
elif H <= 150:
    C = "Moderately Hard"
elif H <= 300:
    C = "Hard"
else:
    C = "Very Hard"

print("Total Hardness:", round(H, 2), "ppm as CaCO3")
print("Water Category:", C)

T = float(input("\nEnter temporary hardness (ppm): "))
P = float(input("Enter permanent hardness (ppm): "))
total = T + P

if total > 0:
    print("Temporary Hardness %:", round((T / total) * 100, 2), "%")
    print("Permanent Hardness %:", round((P / total) * 100, 2), "%")
else:
    print("Total hardness is 0.")
