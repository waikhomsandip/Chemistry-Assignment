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
