# Assignment 7: Beer-Lambert Law Calculator (UV Spectroscopy)

## 1. Problem Statement
Develop a Python program to take absorbance (`A`), molar absorptivity (`epsilon`), and path length (`l`) as input and calculate concentration (`c`) using the Beer-Lambert Law (`A = epsilon * c * l`).

## 2. Algorithm
1. Start.
2. Input `A`, `epsilon`, and `l`.
3. Calculate `c = A / (epsilon * l)`.
4. Display concentration `c`.
5. Stop.

## 3. Flowchart
```mermaid
flowchart TD
    A([Start]) --> B[/Input A, epsilon, l/]
    B --> C[c = A / epsilon * l]
    C --> D[/Display concentration c/]
    D --> E([End])
```

## 4. Python Source Code
```python
A = float(input("Enter absorbance (A): "))
epsilon = float(input("Enter molar absorptivity (epsilon): "))
l = float(input("Enter path length (cm): "))

c = A / (epsilon * l)
print("Concentration (c):", c, "mol/L")
```

## 5. Test Cases & Outputs

**Test Case 1:**
Input: `A = 0.75, epsilon = 15000, l = 1.0`
Output:
```text
Concentration (c): 5e-05 mol/L
```

**Test Case 2:**
Input: `A = 0.42, epsilon = 8400, l = 2.0`
Output:
```text
Concentration (c): 2.5e-05 mol/L
```

**Test Case 3:**
Input: `A = 0.0, epsilon = 12000, l = 1.0`
Output:
```text
Concentration (c): 0.0 mol/L
```

## 6. Chemistry Concept Explanation
The Beer-Lambert Law (`A = epsilon * c * l`) states that the absorbance of a solution is directly proportional to its molar concentration (`c`) and the optical path length (`l`).

## 7. Conclusion
This law is widely used in UV-Vis spectrophotometry for pharmaceutical testing, water pollutant monitoring, and clinical analysis.
