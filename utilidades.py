# ------------------------------------------------------------
# Archivo: utilidades.py
# Descripción:
#   Implementa una clase estática "Utilidades" con varios métodos
#   de ayuda (primalidad, factorial, palíndromos y suma de dígitos).
#   Todos los métodos son estáticos: NO hace falta crear objetos.
# ------------------------------------------------------------

class Utilidades:
    # --------------------------------------------------------
    # NOTA: @staticmethod indica que el método pertenece a la
    # clase, no a una instancia. Por eso se llama como:
    #   Utilidades.es_primo(7)
    # y no hace falta hacer:
    #   u = Utilidades(); u.es_primo(7)
    # --------------------------------------------------------

    @staticmethod
    def es_primo(n: int) -> bool:
        """
        Devuelve True si n es primo y False en caso contrario.

        Un número primo es mayor que 1 y solo divisible por 1 y por sí mismo.
        Para optimizar, probamos divisores solo hasta la raíz cuadrada de n.
        """
        # Los números <= 1 no son primos
        if n <= 1:
            return False

        # 2 y 3 son primos
        if n <= 3:
            return True

        # Si es par o divisible por 3, no es primo
        if n % 2 == 0 or n % 3 == 0:
            return False

        # Comprobamos posibles divisores de la forma 6k ± 1
        # (esto evita muchos checks innecesarios)
        i = 5
        while i * i <= n:
            if n % i == 0 or n % (i + 2) == 0:
                return False
            i += 6

        return True

    @staticmethod
    def factorial(n: int) -> int:
        """
        Devuelve el factorial de n (n!).
        Definición: n! = 1 * 2 * 3 * ... * n, con 0! = 1.

        Se usa un bucle iterativo (más simple y seguro que recursión).
        Lanza ValueError si n es negativo.
        """
        if n < 0:
            # El factorial no está definido para negativos
            raise ValueError("El factorial no está definido para números negativos")

        resultado = 1  # Empezamos en 1 porque es el neutro multiplicativo
        # Recorremos desde 2 hasta n multiplicando
        for i in range(2, n + 1):
            resultado *= i
        return resultado

    @staticmethod
    def es_palindromo(cadena: str) -> bool:
        """
        Devuelve True si 'cadena' es un palíndromo (se lee igual
        hacia delante y hacia atrás), ignorando espacios y mayúsculas.

        Ejemplos:
          - "Anita lava la tina" -> True
          - "Reconocer" -> True
          - "Hola" -> False
        """
        # Normalizamos: pasamos a minúsculas y quitamos espacios
        normalizada = str(cadena).lower().replace(" ", "")

        # Comparamos con su reverso usando slicing [::-1]
        return normalizada == normalizada[::-1]

    @staticmethod
    def suma_digitos(n: int) -> int:
        """
        Devuelve la suma de los dígitos de n.
        Soporta números negativos (usa valor absoluto).

        Ejemplo: n = 12345 -> 1 + 2 + 3 + 4 + 5 = 15
        """
        # abs(n) para contemplar negativos; str(...) para iterar carácter a carácter
        return sum(int(d) for d in str(abs(n)))


# ------------------------------------------------------------
# BLOQUE DE PRUEBAS BÁSICAS
# ------------------------------------------------------------
# Este bloque solo se ejecuta cuando corremos este archivo directamente:
#   python utilidades.py
# Si importas la clase desde otro archivo, estas pruebas NO se ejecutan.
if __name__ == "__main__":
    print("===== PRUEBAS RÁPIDAS DE UTILIDADES =====")

    # Pruebas es_primo
    print("¿7 es primo?           ->", Utilidades.es_primo(7))   # True
    print("¿10 es primo?          ->", Utilidades.es_primo(10))  # False
    print("¿1 es primo?           ->", Utilidades.es_primo(1))   # False

    # Pruebas factorial
    print("Factorial de 0         ->", Utilidades.factorial(0))  # 1
    print("Factorial de 5         ->", Utilidades.factorial(5))  # 120

    # Pruebas es_palindromo
    print("'Anita lava la tina'   ->", Utilidades.es_palindromo("Anita lava la tina"))  # True
    print("'Reconocer'            ->", Utilidades.es_palindromo("Reconocer"))           # True
    print("'Hola'                  ->", Utilidades.es_palindromo("Hola"))                # False

    # Pruebas suma_digitos
    print("Suma dígitos 12345     ->", Utilidades.suma_digitos(12345)) # 15
    print("Suma dígitos -90210    ->", Utilidades.suma_digitos(-90210))# 12
