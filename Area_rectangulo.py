"""
Programa: Cálculo del área de un rectángulo
Descripción: Este programa solicita al usuario el ancho y el alto de un rectángulo,
calcula su área y muestra el resultado en pantalla.
"""

# Función para calcular el área del rectángulo
def calcular_area_rectangulo(ancho, alto):
    area = ancho * alto
    return area

# Entrada de datos
nombre_usuario = input("Ingrese su nombre: ")          # Tipo string
ancho_rectangulo = float(input("Ingrese el ancho: "))  # Tipo float
alto_rectangulo = float(input("Ingrese el alto: "))    # Tipo float

# Proceso
area_rectangulo = calcular_area_rectangulo(ancho_rectangulo, alto_rectangulo)

# Uso de variable booleana
area_valida = area_rectangulo > 0

# Salida de resultados
print(f"\nHola {nombre_usuario}")
print(f"El área del rectángulo es: {area_rectangulo}")

if area_valida:
    print("El área calculada es válida.")
else:
    print("El área no es válida.")
