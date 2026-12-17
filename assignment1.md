# Assignment 1: Water Analysis and Hardness Calculation

## 1. Problem Statement
Write a Python program to calculate the total hardness of a water sample expressed in ppm (mg/L) as CaCO3 using EDTA titration data, display the water hardness category, and calculate the percentage contribution of temporary and permanent hardness.

## 2. Algorithm
1. Start.
2. Input water sample volume `W` (mL), EDTA volume `E` (mL), and EDTA molarity `M`.
3. Calculate `H = (E * M * 100000) / W`.
4. Classify hardness:
   - `< 75`: Soft
   - `75 to 150`: Moderately Hard
   - `150 to 300`: Hard
   - `> 300`: Very Hard
5. Display total hardness and category.
6. Input temporary hardness `T` and permanent hardness `P`.
7. Calculate `total = T + P`, `T_pct = (T / total) * 100`, and `P_pct = (P / total) * 100`.
8. Display the percentages.
9. Stop.

## 3. Flowchart
```mermaid
flowchart TD
    A([Start]) --> B[/Input W, E, M/]
    B --> C[H = E * M * 100000 / W]
    C --> D{H < 75?}
    D -- Yes --> E[Soft]
    D -- No --> F{H <= 150?}
    F -- Yes --> G[Moderately Hard]
    F -- No --> H{H <= 300?}
    H -- Yes --> I[Hard]
    H -- No --> J[Very Hard]
    E --> K[/Display H & category/]
    G --> K
    I --> K
    J --> K
    K --> L[/Input T and P/]
    L --> M[Calculate T % and P %]
    M --> N[/Display percentages/]
    N --> O([End])
```

## 4. Python Source Code
```python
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
```

## 5. Test Cases & Outputs

**Test Case 1:**
Input: `W = 50, E = 3.0, M = 0.01, T = 40, P = 20`
Output:
```text
Total Hardness: 60.0 ppm as CaCO3
Water Category: Soft
Temporary Hardness %: 66.67 %
Permanent Hardness %: 33.33 %
```

**Test Case 2:**
Input: `W = 50, E = 12.5, M = 0.01, T = 150, P = 100`
Output:
```text
Total Hardness: 250.0 ppm as CaCO3
Water Category: Hard
Temporary Hardness %: 60.0 %
Permanent Hardness %: 40.0 %
```

**Test Case 3:**
Input: `W = 100, E = 35.0, M = 0.01, T = 200, P = 150`
Output:
```text
Total Hardness: 350.0 ppm as CaCO3
Water Category: Very Hard
Temporary Hardness %: 57.14 %
Permanent Hardness %: 42.86 %
```

## 6. Chemistry Concept Explanation
Water hardness is caused by dissolved calcium and magnesium ions. In EDTA titration, EDTA forms a 1:1 complex with Ca2+ and Mg2+ ions at pH 9-10 using EBT indicator. Hardness is expressed in ppm as CaCO3 (molar mass 100 g/mol). Temporary hardness is due to bicarbonates, while permanent hardness is due to chlorides and sulfates.

## 7. Conclusion
This program helps engineers quickly determine water quality for industrial boilers and municipal water supply, preventing scale formation and corrosion.
