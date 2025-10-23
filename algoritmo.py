def decimal_a_binario(numero):
    """
    Convierte un número decimal a binario mediante divisiones sucesivas entre 2

    Args:
        numero (int): Número decimal no negativo

    Returns:
        str: Representación binaria del número

    Raises:
        ValueError: Si el número es negativo
    """
    # Validar que el número no sea negativo
    if numero < 0:
        raise ValueError("El número debe ser no negativo")

    # Caso especial: el binario de 0 es 0
    if numero == 0:
        return "0"

    # Lista para almacenar los residuos (bits)
    binario = []

    # Dividir sucesivamente entre 2 y guardar residuos
    while numero > 0:
        residuo = numero % 2  # Obtener el bit (0 o 1)
        binario.append(str(residuo))  # Agregar a la lista
        numero = numero // 2  # División entera

    # Invertir la lista para obtener el orden correcto
    binario.reverse()

    # Unir los bits en una cadena
    return ''.join(binario)

def main():
    entrada = input("Ingrese un número decimal entero no negativo: ")
    numero = int(entrada)

    resultado = decimal_a_binario(numero)

    # Mostrar el resultado
    print(f"\nEl número decimal {numero} en binario es: {resultado}")


if __name__ == "__main__":
        main()