c = 3e8
w_um = float(input("Enter wavelength in micrometres: "))

w_m = w_um * 1e-6
w_cm = w_um * 1e-4

frequency = c / w_m
wavenumber = 1 / w_cm

print("Frequency:", frequency, "Hz")
print("Wavenumber:", round(wavenumber, 2), "cm^-1")
