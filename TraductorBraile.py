#Este es un código que funciona como traductor de braille

# --- 1. Mapeo del Alfabeto Braille (Solo Minúsculas, ESPAÑOL ESTÁNDAR) ---

MAPA_ALFABETO_MINUSCULAS = {
    # El diccionario utiliza el ORDEN ESTÁNDAR (P1, P2, P3, P4, P5, P6)

    # Letras A-J
    "100000": "a", "110000": "b", "100100": "c",
    "100110": "d",  # d: Puntos 1, 4, 5
    "100010": "e",
    "110100": "f", "111100": "g", "101100": "h", "010100": "i", "011100": "j",

    # Letras K-T
    "101000": "k", "111000": "l", "101100": "m",
    "101110": "n", "101010": "o", "111100": "p", "111110": "q",
    "111010": "r", "011100": "s", "011110": "t",

    # Letras U-Z, Ñ
    "101011": "u",
    "111011": "v", "011101": "w",
    "101111": "x",
    "101010": "y",
    "100110": "z",

    # Carácter especial del español
    "110111": "ñ",

    # Signos funcionales
    "011000": " ", "001011": ".", "001000": ",",
}


# --- 2. Función Principal de Interfaz y Concatenación (Interactiva) ---

def ejecutar_traductor_interactivo():
    """
    Función principal que solicita la entrada Braille dígito por dígito,
    asumiendo el orden tradicional (P1, P2, P3, P4, P5, P6) y esperando ENTER.
    """
    print("\n---------------------------------------------------------")
    print("      Traductor Braille Interactivo (Estándar Español) 🇪🇸")
    print("---------------------------------------------------------")
    print("## 📚 Instrucciones de Uso Detalladas")
    print("* Ingrese **6 dígitos binarios** (0s o 1s) para cada carácter, seguido de **ENTER**.")
    print("* **0** significa que el punto está **desactivado**.")
    print("* **1** significa que el punto está **activado**.")
    print("---")
    print("## 🔢 Orden de Entrada (P1, P2, P3, P4, P5, P6)")
    print("La secuencia de 6 dígitos corresponde a la celda Braille en este orden:")
    print("  1. **Dígito 1:** Punto 1 (Superior Izquierda)")
    print("  2. **Dígito 2:** Punto 2 (Medio Izquierda)")
    print("  3. **Dígito 3:** Punto 3 (Inferior Izquierda)")
    print("  4. **Dígito 4:** Punto 4 (Superior Derecha)")
    print("  5. **Dígito 5:** Punto 5 (Medio Derecha)")
    print("  6. **Dígito 6:** Punto 6 (Inferior Derecha)")
    print("> **Ejemplo para la 'a' (Punto 1):** Ingrese **100000**")
    print("> **Ejemplo para la 'd' (Puntos 1, 4, 5):** Ingrese **100110**")
    print("---")
    print("## ⌨️ Comandos Especiales")
    print("* Ingrese **'ESPACIO'** o **'-'** para agregar un espacio.")
    print("* Ingrese **'BORRAR'** o **'RETROCESO'** para eliminar el último carácter.")
    print("* Escriba **'FIN'** o **'SALIR'** para terminar la traducción.")
    print("---------------------------------------------------------")

    texto_espanol = ""

    while True:
        try:
            # Contamos solo los caracteres de letras/puntuación (no espacios)
            caracteres_contados = len("".join(c for c in texto_espanol if c != ' '))
            prompt = f"\nCarácter #{caracteres_contados + 1} (6 dígitos, Comando o 'FIN'): "
            # Usamos input() y esperamos Enter
            braille_input = input(prompt).strip().upper()

            # --- Manejo de Palabras Clave ---
            if braille_input in ["FIN", "SALIR"]:
                print("\n---------------------------------------------------------")
                print(f"✅ Traducción Finalizada. Resultado completo:")
                print(f"   -> {texto_espanol.strip()}")
                print("---------------------------------------------------------")
                break

            if braille_input in ["BORRAR", "RETROCESO", "DELETE"]:
                if texto_espanol:
                    texto_espanol = texto_espanol[:-1]
                    print(f"   🗑️ Último carácter eliminado.")
                    print(f"   -> Cadena actual: **{texto_espanol}**")
                else:
                    print("⚠️ La cadena está vacía. No hay nada que borrar.")
                continue

            if braille_input in ["ESPACIO", "-"]:
                texto_espanol += " "
                print(f"   -> Carácter traducido: **' ' (Espacio)**")
                print(f"   -> Cadena actual: **{texto_espanol}**")
                continue

            # --- Manejo de Entrada Braille (6 dígitos) ---
            if len(braille_input) != 6 or not all(c in '01' for c in braille_input):
                print("⚠️ Entrada inválida. Debe ser 6 dígitos binarios o un comando. Intente de nuevo.")
                continue

            # La entrada del usuario es el patrón estándar
            celda_braille_estandar = braille_input

            if celda_braille_estandar in MAPA_ALFABETO_MINUSCULAS:
                caracter_traducido = MAPA_ALFABETO_MINUSCULAS[celda_braille_estandar]
                texto_espanol += caracter_traducido

                print(f"   -> Carácter traducido: **'{caracter_traducido}'**")
                print(f"   -> Cadena actual: **{texto_espanol}**")

            else:
                print(f"❌ Patrón '{braille_input}' no reconocido. Asegúrese de que el patrón Braille sea correcto.")

        except Exception as e:
            print(f"Ocurrió un error inesperado: {e}")
            break


# --- Ejecutar el Programa ---
if __name__ == "__main__":
    ejecutar_traductor_interactivo()