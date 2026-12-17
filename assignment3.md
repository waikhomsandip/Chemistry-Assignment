# Assignment 3: Lubricants and Their Properties

## 1. Problem Statement
Write a Python program to calculate viscosity ratio and viscosity index (VI), validate flash point and fire point, display cloud point and pour point, and compare two lubricants based on their viscosity index.

## 2. Algorithm
1. Start.
2. Input kinematic viscosity at 40 C (`v40`) and 100 C (`v100`).
3. Calculate `ratio = v40 / v100` and `VI = ((L - v40) / (L - H)) * 100`.
4. Input flash point, fire point, cloud point, and pour point.
5. Check if `fire_point > flash_point`.
6. Display all properties.
7. Input `v40` and `v100` for a second lubricant, calculate its VI, and compare which lubricant has a higher VI.
8. Stop.

## 3. Flowchart
```mermaid
flowchart TD
    A([Start]) --> B[/Input v40, v100, Flash, Fire, Cloud, Pour/]
    B --> C[Calculate Viscosity Ratio and VI]
    C --> D{Fire Point > Flash Point?}
    D -- Yes --> E[Valid]
    D -- No --> F[Invalid]
    E --> G[/Display Properties/]
    F --> G
    G --> H[/Input v40, v100 for Lubricant 2/]
    H --> I[Calculate VI2 and Compare with VI1]
    I --> J[/Display Higher VI Lubricant/]
    J --> K([End])
```

## 4. Python Source Code
```python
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
```

## 5. Test Cases & Outputs

**Test Case 1:**
Input: `v40 = 65, v100 = 10, flash = 210, fire = 235, cloud = -5, pour = -12, v40_2 = 95, v100_2 = 10`
Output:
```text
Viscosity Ratio: 6.5
Viscosity Index (VI): 103.09
Fire point is higher than Flash point (Valid)
Cloud Point: -5.0 C
Pour Point: -12.0 C
Lubricant 1 VI: 103.09
Lubricant 2 VI: 41.24
Lubricant 1 has higher Viscosity Index.
```

**Test Case 2:**
Input: `v40 = 80, v100 = 10, flash = 190, fire = 185, cloud = 0, pour = -8, v40_2 = 68, v100_2 = 10`
Output:
```text
Viscosity Ratio: 8.0
Viscosity Index (VI): 72.16
Warning: Fire point is not higher than Flash point
Cloud Point: 0.0 C
Pour Point: -8.0 C
Lubricant 1 VI: 72.16
Lubricant 2 VI: 96.91
Lubricant 2 has higher Viscosity Index.
```

**Test Case 3:**
Input: `v40 = 70, v100 = 10, flash = 200, fire = 220, cloud = -2, pour = -10, v40_2 = 70, v100_2 = 10`
Output:
```text
Viscosity Ratio: 7.0
Viscosity Index (VI): 92.78
Fire point is higher than Flash point (Valid)
Cloud Point: -2.0 C
Pour Point: -10.0 C
Lubricant 1 VI: 92.78
Lubricant 2 VI: 92.78
Both have equal Viscosity Index.
```

## 6. Chemistry Concept Explanation
Viscosity Index (VI) measures how little an oil's viscosity changes with temperature. Flash point is the lowest temperature at which oil vapor ignites momentarily, while fire point is the higher temperature for continuous burning. Cloud and pour points indicate low-temperature flow limits.

## 7. Conclusion
Evaluating lubricant properties helps mechanical and automotive engineers select oils that maintain lubrication at high temperatures and flow smoothly during cold starts.
