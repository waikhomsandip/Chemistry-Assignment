# Assignment 8: IR Functional Group Identification

## 1. Problem Statement
Create a simple menu-driven Python program to identify probable functional groups from an IR absorption peak (wavenumber in cm^-1) using a dictionary for multiple ranges.

## 2. Algorithm
1. Start.
2. Store wavenumber ranges and functional groups in a dictionary.
3. Display menu: 1. Identify Functional Group, 2. Exit.
4. If Choice 1: input IR peak value, check matching range(s) in the dictionary, and display probable functional group(s).
5. Repeat until Exit.
6. Stop.

## 3. Flowchart
```mermaid
flowchart TD
    A([Start]) --> B[/Display Menu: 1. Identify Peak / 2. Exit/]
    B --> C{Choice == 1?}
    C -- Yes --> D[/Input IR Peak in cm^-1/]
    D --> E[Check Ranges in Dictionary]
    E --> F[/Display Matching Functional Group/]
    F --> B
    C -- No --> G([End])
```

## 4. Python Source Code
```python
ir_groups = {
    (3200, 3600): "O-H",
    (2850, 3000): "C-H",
    (1680, 1750): "C=O",
    (1600, 1680): "C=C",
    (1000, 1300): "C-O"
}

while True:
    print("\n1. Identify Functional Group")
    print("2. Exit")
    choice = input("Enter choice: ")

    if choice == "1":
        peak = float(input("Enter IR peak (cm^-1): "))
        found = False
        for (low, high), group in ir_groups.items():
            if low <= peak <= high:
                print("Probable Functional Group:", group)
                found = True
        if not found:
            print("No matching functional group found.")
    elif choice == "2":
        break
    else:
        print("Invalid choice.")
```

## 5. Test Cases & Outputs

**Test Case 1:**
Input: `choice = 1, peak = 1700`
Output:
```text
Probable Functional Group: C=O
```

**Test Case 2:**
Input: `choice = 1, peak = 3400`
Output:
```text
Probable Functional Group: O-H
```

**Test Case 3:**
Input: `choice = 1, peak = 2900`
Output:
```text
Probable Functional Group: C-H
```

## 6. Chemistry Concept Explanation
In IR spectroscopy, different covalent bonds absorb infrared radiation at characteristic wavenumbers depending on bond strength and atomic masses (e.g., O-H at 3200-3600 cm^-1, C-H at 2850-3000 cm^-1, C=O near 1700 cm^-1).

## 7. Conclusion
IR functional group identification is used in chemical engineering, pharmaceuticals, and polymer testing to verify molecular structures.
