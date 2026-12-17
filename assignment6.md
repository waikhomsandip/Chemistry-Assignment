# Assignment 6: Wavelength to Frequency Conversion

## 1. Problem Statement
Write a Python program to input wavelength in micrometres and calculate frequency (`v = c / lambda`) and wavenumber (`v_bar = 1 / lambda`) used in IR spectroscopy.

## 2. Algorithm
1. Start.
2. Input wavelength `w_um` in micrometres.
3. Convert `w_m = w_um * 1e-6` and `w_cm = w_um * 1e-4`.
4. Calculate `frequency = 3e8 / w_m` (Hz).
5. Calculate `wavenumber = 1 / w_cm` (cm^-1).
6. Display frequency and wavenumber.
7. Stop.

## 3. Flowchart
```mermaid
flowchart TD
    A([Start]) --> B[/Input wavelength in micrometres/]
    B --> C[w_m = w_um * 1e-6<br/>w_cm = w_um * 1e-4]
    C --> D[frequency = 3e8 / w_m<br/>wavenumber = 1 / w_cm]
    D --> E[/Display frequency & wavenumber/]
    E --> F([End])
```

## 4. Python Source Code
```python
c = 3e8
w_um = float(input("Enter wavelength in micrometres: "))

w_m = w_um * 1e-6
w_cm = w_um * 1e-4

frequency = c / w_m
wavenumber = 1 / w_cm

print("Frequency:", frequency, "Hz")
print("Wavenumber:", round(wavenumber, 2), "cm^-1")
```

## 5. Test Cases & Outputs

**Test Case 1:**
Input: `w_um = 5.88`
Output:
```text
Frequency: 51020408163265.305 Hz
Wavenumber: 1700.68 cm^-1
```

**Test Case 2:**
Input: `w_um = 3.0`
Output:
```text
Frequency: 100000000000000.0 Hz
Wavenumber: 3333.33 cm^-1
```

**Test Case 3:**
Input: `w_um = 10.0`
Output:
```text
Frequency: 30000000000000.0 Hz
Wavenumber: 1000.0 cm^-1
```

## 6. Chemistry Concept Explanation
In IR spectroscopy, frequency (`c / lambda`) is directly proportional to photon energy, and wavenumber (`1 / lambda` in cm^-1) is used as a convenient unit to represent molecular vibrational absorptions.

## 7. Conclusion
Wavelength-to-wavenumber conversion is used in FTIR spectrometers and optical sensors for chemical analysis and quality control.
