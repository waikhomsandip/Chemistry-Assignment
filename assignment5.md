# Assignment 5: Periodic Properties and Electronic Configuration

## 1. Problem Statement
Write a Python program to accept an atomic number, display its electronic configuration using the Aufbau principle, identify its period, block, valence electrons, and classification (representative, transition, or inner-transition), and display a database of the first 20 elements.

## 2. Algorithm
1. Start.
2. Define Aufbau orbital filling order and capacities.
3. Input atomic number `z` (1 to 118).
4. Fill orbitals sequentially until `z` electrons are placed.
5. Find period (highest shell number `n`), block (last orbital type), valence electrons, and element classification.
6. Display results for `z`.
7. Display the first 20 elements with atomic number, symbol, electronic configuration, and valence electrons.
8. Stop.

## 3. Flowchart
```mermaid
flowchart TD
    A([Start]) --> B[/Input Atomic Number z/]
    B --> C[Fill Orbitals using Aufbau Principle]
    C --> D[Find Period, Block, Valence Electrons, Class]
    D --> E[/Display Element Details/]
    E --> F[/Display First 20 Elements Database/]
    F --> G([End])
```

## 4. Python Source Code
```python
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
```

## 5. Test Cases & Outputs

**Test Case 1:**
Input: `z = 11`
Output:
```text
Electronic Configuration: 1s2 2s2 2p6 3s1
Period: 3
Block: s
Valence Electrons: 1
Classification: Representative Element
```

**Test Case 2:**
Input: `z = 26`
Output:
```text
Electronic Configuration: 1s2 2s2 2p6 3s2 3p6 4s2 3d6
Period: 4
Block: d
Valence Electrons: 2
Classification: Transition Element
```

**Test Case 3:**
Input: `z = 58`
Output:
```text
Electronic Configuration: 1s2 2s2 2p6 3s2 3p6 4s2 3d10 4p6 5s2 4d10 5p6 6s2 4f2
Period: 6
Block: f
Valence Electrons: 2
Classification: Inner-Transition Element
```

## 6. Chemistry Concept Explanation
The Aufbau principle states that electrons fill lower-energy orbitals before higher-energy ones. The highest principal quantum number gives the period, and the last subshell filled gives the block (s, p, d, or f).

## 7. Conclusion
Understanding electronic configuration helps engineers predict chemical reactivity, conductivity, and magnetic properties in semiconductors, alloys, and catalysts.
