"""Registro de aportes mensuales de una asociación de empleados."""

import math

MESES = ["Ene", "Feb", "Mar", "Abr", "May", "Jun",
         "Jul", "Ago", "Sep", "Oct", "Nov", "Dic"]


class Aporte:
    """Registro de datos de un integrante para un mes."""

    def __init__(self, cedula, nombres, cargo, mes, valor, estado):
        if len(cedula) != 10 or not cedula.isascii() or not cedula.isdigit():
            raise ValueError("La cédula debe contener 10 dígitos.")
        if not nombres.strip() or not cargo.strip():
            raise ValueError("Nombres y cargo son obligatorios.")
        if type(mes) is not int or not 1 <= mes <= 12:
            raise ValueError("El mes debe estar entre 1 y 12.")
        if not math.isfinite(valor) or valor <= 0 or round(valor, 2) <= 0:
            raise ValueError("El valor debe ser un número positivo de al menos 0.01.")
        if estado not in ("A", "P"):
            raise ValueError("El estado debe ser A (al día) o P (pendiente).")
        self.__cedula = cedula
        self.__nombres = nombres.strip()
        self.__cargo = cargo.strip()
        self.__mes = mes
        self.__valor = round(valor, 2)
        self.__estado = estado
        self.__pagado = estado == "A"

    @property
    def cedula(self):
        return self.__cedula

    @property
    def nombres(self):
        return self.__nombres

    @property
    def cargo(self):
        return self.__cargo

    @property
    def mes(self):
        return self.__mes

    @property
    def valor(self):
        return self.__valor

    @property
    def estado(self):
        return self.__estado

    @property
    def pagado(self):
        return self.__pagado

    def mostrar(self):
        estado = "Al día" if self.__pagado else "Pendiente"
        print(f"{self.__cedula} | {self.__nombres} | {self.__cargo} | "
              f"{MESES[self.__mes - 1]} | USD {self.__valor:.2f} | {estado}")


class Asociacion:
    """Administra el vector de registros y genera matrices mensuales."""

    def __init__(self):
        self.__aportes = []  # Vector unidimensional de objetos Aporte.

    def registrar(self, aporte):
        for anterior in self.__aportes:
            if anterior.cedula == aporte.cedula:
                if anterior.mes == aporte.mes:
                    raise ValueError("Ya existe un aporte para esa cédula y mes.")
                if (anterior.nombres.casefold() != aporte.nombres.casefold()
                        or anterior.cargo.casefold() != aporte.cargo.casefold()):
                    raise ValueError("Los nombres y cargo no coinciden con el registro previo.")
        self.__aportes.append(aporte)

    def visualizar(self):
        if not self.__aportes:
            print("No hay aportes registrados.")
        for aporte in self.__aportes:
            aporte.mostrar()

    def consultar(self, cedula):
        encontrados = []
        for aporte in self.__aportes:
            if aporte.cedula == cedula:
                encontrados.append(aporte)
        return encontrados

    def construir_matriz(self):
        # Vector de integrantes únicos, y matriz: filas = integrantes,
        # columnas = 12 meses. None = sin registro; 0.0 = pendiente.
        integrantes = []
        matriz = []
        for aporte in self.__aportes:
            fila = -1
            for i, integrante in enumerate(integrantes):
                if integrante.cedula == aporte.cedula:
                    fila = i
                    break
            if fila == -1:
                integrantes.append(aporte)
                matriz.append([None] * 12)
                fila = len(integrantes) - 1
            matriz[fila][aporte.mes - 1] = aporte.valor if aporte.pagado else 0.0
        return integrantes, matriz

    def reporte(self):
        integrantes, matriz = self.construir_matriz()
        if not integrantes:
            print("No hay aportes registrados.")
            return
        print("\nREPORTE DE APORTES PAGADOS (USD)")
        print("— = sin registro | 0.00 = pendiente")
        print(f"{'Cédula':<12}" + "".join(f"{mes:>8}" for mes in MESES)
              + f"{'Total':>10}{'Prom.':>10}")
        totales_mes = [0.0] * 12
        total_general = 0.0
        registrados = 0
        for i, fila in enumerate(matriz):
            total = sum(valor for valor in fila if valor is not None)
            cantidad = sum(valor is not None for valor in fila)
            promedio = total / cantidad if cantidad else 0.0
            valores = "".join(f"{valor:>8.2f}" if valor is not None
                              else f"{'—':>8}" for valor in fila)
            print(f"{integrantes[i].cedula:<12}{valores}{total:>10.2f}{promedio:>10.2f}")
            for j, valor in enumerate(fila):
                if valor is not None:
                    totales_mes[j] += valor
            total_general += total
            registrados += cantidad
        print(f"{'TOTAL':<12}" + "".join(f"{valor:>8.2f}" for valor in totales_mes)
              + f"{total_general:>10.2f}{total_general / registrados:>10.2f}")
        pendiente = sum(a.valor for a in self.__aportes if not a.pagado)
        print(f"Total pendiente de cobro: USD {pendiente:.2f}")
        print("Promedio = total pagado / número de meses registrados (incluye pendientes).")


def leer_aporte():
    cedula = input("Cédula (10 dígitos): ").strip()
    nombres = input("Nombres y apellidos: ").strip()
    cargo = input("Cargo: ").strip()
    mes = int(input("Mes (1-12): "))  # Conversión de texto a entero.
    valor = float(input("Valor (USD): ").replace(",", "."))  # Conversión a real.
    estado = input("Estado (A = al día, P = pendiente): ").strip().upper()
    return Aporte(cedula, nombres, cargo, mes, valor, estado)


def main():
    asociacion = Asociacion()
    while True:
        print("\n=== ASOCIACIÓN DE EMPLEADOS ===")
        print("1. Registrar aporte")
        print("2. Visualizar aportes")
        print("3. Consultar por cédula")
        print("4. Mostrar reporte de resumen")
        print("5. Salir")
        try:
            opcion = input("Seleccione una opción: ").strip()
            if opcion == "1":
                asociacion.registrar(leer_aporte())
                print("Aporte registrado correctamente.")
            elif opcion == "2":
                asociacion.visualizar()
            elif opcion == "3":
                cedula = input("Cédula a consultar: ").strip()
                if len(cedula) != 10 or not cedula.isascii() or not cedula.isdigit():
                    raise ValueError("La cédula debe contener 10 dígitos.")
                resultados = asociacion.consultar(cedula)
                if not resultados:
                    print("No se encontraron aportes.")
                for aporte in resultados:
                    aporte.mostrar()
            elif opcion == "4":
                asociacion.reporte()
            elif opcion == "5":
                print("Programa finalizado.")
                break
            else:
                print("Opción no válida. Elija un número del 1 al 5.")
        except ValueError as error:
            print(f"Error: {error}")
        except (EOFError, KeyboardInterrupt):
            print("\nPrograma finalizado.")
            break


if __name__ == "__main__":
    main()
