orbitals = [
    ("1s", 2), ("2s", 2), ("2p", 6), ("3s", 2), ("3p", 6),
    ("4s", 2), ("3d", 10), ("4p", 6), ("5s", 2), ("4d", 10),
    ("5p", 6), ("6s", 2), ("4f", 14), ("5d", 10), ("6p", 6),
    ("7s", 2), ("5f", 14), ("6d", 10), ("7p", 6)
]

symbols = [
    "H", "He", "Li", "Be", "B", "C", "N", "O", "F", "Ne",
    "Na", "Mg", "Al", "Si", "P", "S", "Cl", "Ar", "K", "Ca"
]

def get_config(z):
    rem = z
    cfg = []
    for orb, cap in orbitals:
        if rem <= 0:
            break
        e = min(rem, cap)
        cfg.append((orb, e))
        rem -= e
    return cfg

z = int(input("Enter atomic number (1-118): "))
cfg = get_config(z)
period = max(int(orb[0]) for orb, e in cfg)
block = cfg[-1][0][1]
valence = sum(e for orb, e in cfg if int(orb[0]) == period)

if block in ("s", "p"):
    elem_class = "Representative Element"
elif block == "d":
    elem_class = "Transition Element"
else:
    elem_class = "Inner-Transition Element"

print("Electronic Configuration:", " ".join(orb + str(e) for orb, e in cfg))
print("Period:", period)
print("Block:", block)
print("Valence Electrons:", valence)
print("Classification:", elem_class)

print("\nFirst 20 Elements:")
for i in range(1, 21):
    c = get_config(i)
    p = max(int(orb[0]) for orb, e in c)
    v = sum(e for orb, e in c if int(orb[0]) == p)
    print(i, symbols[i - 1], "| Valence:", v, "| Config:", " ".join(orb + str(e) for orb, e in c))
