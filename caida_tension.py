# Verificación de caída de tensión en conductores
# Autor: Benjamin García López
import math

print("=== Calculadora de Caída de Tensión ===")
print("Sistema: 1. Monofásico | 2. Trifásico")
sistema = input("Elige sistema (1-2): ").strip()

print("Material: 1. Cobre | 2. Aluminio")
material = input("Elige material (1-2): ").strip()

if sistema not in ("1", "2") or material not in ("1", "2"):
    print("Opción no válida.")
else:
    try:
        rho = 0.0172 if material == "1" else 0.0282  # ohm·mm²/m (aprox. a 20 °C)
        V = float(input("Tensión nominal V (ej. 220 o 380): "))
        I = float(input("Corriente I (A): "))
        L = float(input("Longitud simple del tramo L (m): "))
        S = float(input("Sección del conductor S (mm²): "))
        cos_phi = float(input("Factor de potencia cos(phi) (ej. 0.85): "))

        if V <= 0 or I <= 0 or L <= 0 or S <= 0 or not (0 < cos_phi <= 1):
            print("Verificá que todos los valores sean positivos y 0 < cos(phi) <= 1.")
        else:
            factor = 2 if sistema == "1" else math.sqrt(3)
            dV = factor * rho * (L / S) * I * cos_phi
            dV_pct = (dV / V) * 100

            print("\n--- Resultados ---")
            print(f"Caída de tensión absoluta: {dV:.2f} V")
            print(f"Caída de tensión porcentual: {dV_pct:.2f} %")

            if dV_pct <= 3:
                print("Referencia: cumple límite típico de iluminación (≤ 3%) y fuerza motriz (≤ 5%).")
            elif dV_pct <= 5:
                print("Referencia: supera el 3% típico de iluminación, pero cumple hasta 5% para fuerza motriz.")
            else:
                print("Referencia: excede el 5%. Conviene evaluar una sección mayor.")

    except ValueError:
        print("Error: ingresá solo números válidos (usá punto para decimales).")
