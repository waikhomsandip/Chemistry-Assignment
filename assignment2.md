# Assignment 2: Boiler Water Treatment and Softening

**Course:** BT-101 / Engineering Chemistry / Sem-I  
**Topic:** Unit II – Boiler Problems and Softening Methods  
**Title:** Programming-Based Calculation of Water Softening Requirements  

---

## 1. Problem Statement

Write a Python program to calculate the chemicals required for softening water using the **Lime-Soda process**.  
The program should:
1. Accept the volume of water to be treated (in liters).
2. Accept the quantities of calcium and magnesium salts responsible for hardness (in mg/L or ppm).
3. Calculate the theoretical **lime ($\text{Ca(OH)}_2$)** requirement.
4. Calculate the theoretical **soda ($\text{Na}_2\text{CO}_3$)** requirement.
5. Display the total chemical requirement.
6. **Additional Task:** Develop a menu-driven option to explain and compare the **Lime-Soda**, **Zeolite**, and **Ion Exchange** water-softening methods (working principle and major advantages).

---

## 2. Algorithm

1. **Start**
2. Display a menu:
   - Option 1: Calculate Lime and Soda Requirements
   - Option 2: Compare Water Softening Methods (Lime-Soda, Zeolite, Ion Exchange)
3. If Option 1 is selected:
   - Input `volume` of water (L).
   - Input concentrations (in mg/L) of:
     - `Ca(HCO3)2` (MW = 162)
     - `Mg(HCO3)2` (MW = 146)
     - `CaSO4` (MW = 136)
     - `CaCl2` (MW = 111)
     - `MgSO4` (MW = 120)
     - `MgCl2` (MW = 95)
   - Convert each salt to $\text{CaCO}_3$ equivalents using $\text{Eq} = \text{Conc} \times \frac{100}{\text{MW}}$.
   - Compute Lime ($\text{Ca(OH)}_2$, MW = 74) required:
     $$\text{Lime (mg/L)} = \frac{74}{100} \times \left[\text{Ca(HCO}_3)_2 + 2\cdot\text{Mg(HCO}_3)_2 + \text{MgSO}_4 + \text{MgCl}_2\right]_{\text{CaCO}_3\text{ eq}}$$
   - Compute Soda ($\text{Na}_2\text{CO}_3$, MW = 106) required:
     $$\text{Soda (mg/L)} = \frac{106}{100} \times \left[\text{CaSO}_4 + \text{CaCl}_2 + \text{MgSO}_4 + \text{MgCl}_2\right]_{\text{CaCO}_3\text{ eq}}$$
   - Multiply by `volume / 1000` to get total requirements in **grams** (or `volume / 1e6` for **kg**).
   - Display Lime, Soda, and Total chemical requirement.
4. If Option 2 is selected:
   - Display the working principle and major advantages of Lime-Soda, Zeolite, and Ion Exchange processes.
5. **Stop**

---

## 3. Flowchart

```mermaid
flowchart TD
    A([Start]) --> B[/Display Menu: 1. Lime-Soda Calc / 2. Compare Methods/]
    B --> C{Choice == 1?}
    C -- Yes --> D[/Input Water Volume & Salt Concentrations/]
    D --> E[Convert Salts to CaCO3 Equivalents]
    E --> F[Calculate Lime = 74/100 * Lime-consuming Eqs * Vol]
    F --> G[Calculate Soda = 106/100 * Soda-consuming Eqs * Vol]
    G --> H[Total = Lime + Soda]
    H --> I[/Display Lime, Soda & Total Requirement/]
    C -- No --> J[/Display Comparison of Lime-Soda, Zeolite & Ion Exchange/]
    I --> K([End])
    J --> K
```

---

## 4. Python Source Code

```python
def calculate_lime_soda() -> None:
    """Calculate theoretical lime and soda requirements for water softening."""
    try:
        volume_l = float(input("Enter volume of water to be treated (Liters): "))
        if volume_l <= 0:
            print("Error: Volume must be positive.")
            return

        print("\nEnter salt concentrations in mg/L (ppm) [enter 0 if absent]:")
        ca_hco3 = float(input("  Ca(HCO3)2 (MW=162): "))
        mg_hco3 = float(input("  Mg(HCO3)2 (MW=146): "))
        ca_so4 = float(input("  CaSO4     (MW=136): "))
        ca_cl2 = float(input("  CaCl2     (MW=111): "))
        mg_so4 = float(input("  MgSO4     (MW=120): "))
        mg_cl2 = float(input("  MgCl2     (MW=95) : "))

        # Convert to CaCO3 equivalents (mg/L)
        eq_ca_hco3 = ca_hco3 * (100 / 162)
        eq_mg_hco3 = mg_hco3 * (100 / 146)
        eq_ca_so4 = ca_so4 * (100 / 136)
        eq_ca_cl2 = ca_cl2 * (100 / 111)
        eq_mg_so4 = mg_so4 * (100 / 120)
        eq_mg_cl2 = mg_cl2 * (100 / 95)

        # Theoretical Lime and Soda in mg/L
        lime_mg_l = (74 / 100) * (eq_ca_hco3 + 2 * eq_mg_hco3 + eq_mg_so4 + eq_mg_cl2)
        soda_mg_l = (106 / 100) * (eq_ca_so4 + eq_ca_cl2 + eq_mg_so4 + eq_mg_cl2)

        # Total for given volume in grams
        lime_g = (lime_mg_l * volume_l) / 1000
        soda_g = (soda_mg_l * volume_l) / 1000
        total_g = lime_g + soda_g

        print(f"\n--- Results for {volume_l:.2f} L of Water ---")
        print(f"Theoretical Lime (Ca(OH)2) Required : {lime_g:.2f} g ({lime_mg_l:.2f} mg/L)")
        print(f"Theoretical Soda (Na2CO3) Required  : {soda_g:.2f} g ({soda_mg_l:.2f} mg/L)")
        print(f"Total Chemical Requirement          : {total_g:.2f} g")
    except ValueError:
        print("Invalid input. Please enter numeric values.")


def compare_softening_methods() -> None:
    """Display working principle and advantages of water softening methods."""
    methods = {
        "1. Lime-Soda Process": {
            "Principle": "Adds calculated amounts of Lime Ca(OH)2 and Soda Na2CO3 to precipitate Ca2+ as CaCO3 and Mg2+ as Mg(OH)2.",
            "Advantages": "Economical for large volumes; removes temporary and permanent hardness; reduces dissolved solids and iron/manganese."
        },
        "2. Zeolite (Permutit) Process": {
            "Principle": "Passes hard water through a bed of sodium alumino-silicate (Na2Ze), exchanging Na+ ions for Ca2+ and Mg2+ ions.",
            "Advantages": "Produces very soft water (~10 ppm); compact equipment; no sludge formation; easy regeneration with brine (NaCl)."
        },
        "3. Ion Exchange Process": {
            "Principle": "Uses cation-exchange (R-H) and anion-exchange (R-OH) resins to remove all cations and anions, yielding demineralized water.",
            "Advantages": "Produces ultra-pure (deionized) water (<2 ppm hardness); suitable for high-pressure boilers; resins can be regenerated."
        }
    }

    print("\n=== Comparison of Water Softening Methods ===")
    for name, info in methods.items():
        print(f"\n{name}")
        print(f"  Working Principle : {info['Principle']}")
        print(f"  Major Advantages  : {info['Advantages']}")


def main() -> None:
    print("=== Boiler Water Treatment and Softening ===")
    print("1. Calculate Lime-Soda Requirement")
    print("2. Compare Water Softening Methods")
    choice = input("Enter your choice (1 or 2): ").strip()

    if choice == "1":
        calculate_lime_soda()
    elif choice == "2":
        compare_softening_methods()
    else:
        print("Invalid choice. Please select 1 or 2.")


if __name__ == "__main__":
    main()
```

---

## 5. Test Cases & Outputs

### Test Case 1: Temporary Hardness Only (1000 L)
**Input:**
```text
Choice: 1
Volume (L): 1000
Ca(HCO3)2: 162, Mg(HCO3)2: 73, CaSO4: 0, CaCl2: 0, MgSO4: 0, MgCl2: 0
```
**Output:**
```text
--- Results for 1000.00 L of Water ---
Theoretical Lime (Ca(OH)2) Required : 148.00 g (148.00 mg/L)
Theoretical Soda (Na2CO3) Required  : 0.00 g (0.00 mg/L)
Total Chemical Requirement          : 148.00 g
```

### Test Case 2: Mixed Temporary and Permanent Hardness (5000 L)
**Input:**
```text
Choice: 1
Volume (L): 5000
Ca(HCO3)2: 81, Mg(HCO3)2: 0, CaSO4: 136, CaCl2: 0, MgSO4: 120, MgCl2: 0
```
**Output:**
```text
--- Results for 5000.00 L of Water ---
Theoretical Lime (Ca(OH)2) Required : 555.00 g (111.00 mg/L)
Theoretical Soda (Na2CO3) Required  : 1060.00 g (212.00 mg/L)
Total Chemical Requirement          : 1615.00 g
```

### Test Case 3: Compare Water Softening Methods
**Input:**
```text
Choice: 2
```
**Output:**
```text
=== Comparison of Water Softening Methods ===

1. Lime-Soda Process
  Working Principle : Adds calculated amounts of Lime Ca(OH)2 and Soda Na2CO3 to precipitate Ca2+ as CaCO3 and Mg2+ as Mg(OH)2.
  Major Advantages  : Economical for large volumes; removes temporary and permanent hardness; reduces dissolved solids and iron/manganese.

2. Zeolite (Permutit) Process
  Working Principle : Passes hard water through a bed of sodium alumino-silicate (Na2Ze), exchanging Na+ ions for Ca2+ and Mg2+ ions.
  Major Advantages  : Produces very soft water (~10 ppm); compact equipment; no sludge formation; easy regeneration with brine (NaCl).

3. Ion Exchange Process
  Working Principle : Uses cation-exchange (R-H) and anion-exchange (R-OH) resins to remove all cations and anions, yielding demineralized water.
  Major Advantages  : Produces ultra-pure (deionized) water (<2 ppm hardness); suitable for high-pressure boilers; resins can be regenerated.
```

---

## 6. Chemistry Concept Explanation

- **Lime-Soda Softening:** Soluble calcium and magnesium salts are converted into insoluble precipitates ($\text{CaCO}_3$ and $\text{Mg(OH)}_2$):
  - **Lime ($\text{Ca(OH)}_2$)** removes temporary hardness ($\text{Ca(HCO}_3)_2$, $\text{Mg(HCO}_3)_2$) and magnesium permanent hardness ($\text{MgSO}_4$, $\text{MgCl}_2$). Note that $\text{Mg(HCO}_3)_2$ consumes **2 equivalents** of lime because $\text{Mg(OH)}_2$ precipitates instead of $\text{MgCO}_3$.
  - **Soda ($\text{Na}_2\text{CO}_3$)** removes non-carbonate (permanent) calcium hardness and replaces $\text{Ca}^{2+}$ generated when lime reacts with $\text{Mg}^{2+}$ salts.
- **Stoichiometric Factors:** $\frac{74}{100}$ for $\text{Ca(OH)}_2$ and $\frac{106}{100}$ for $\text{Na}_2\text{CO}_3$ convert $\text{CaCO}_3$ equivalents into actual chemical weights.

---

## 7. Conclusion (Engineering Application)

Accurate dosing of lime and soda is critical in **thermal power plants, textile mills, and chemical process industries**. Over-dosing wastes chemicals and increases water alkalinity (causing caustic embrittlement in boilers), while under-dosing leaves residual hardness that causes **boiler scale, overheating, and tube failure**.
