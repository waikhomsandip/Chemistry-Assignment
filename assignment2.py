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
