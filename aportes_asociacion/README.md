# Sistema de aportes de una asociación de empleados

Práctico experimental 01 — Estructura de Datos, UEA.
Autor: Jesús Horacio Zambrano García.

## Requisitos y ejecución

Python 3, sin dependencias externas. Abrir esta carpeta en Visual Studio Code,
abrir una terminal y ejecutar:

```bash
python aportes.py
```

En Windows también puede usarse `py aportes.py`.

## Funciones

1. Registrar el aporte de un empleado por mes.
2. Visualizar todos los registros.
3. Consultar por cédula.
4. Generar matriz de aportes pagados: filas por integrante y columnas por mes.
5. Salir.

El reporte presenta totales, promedios y saldo pendiente; un guion indica que no
existe registro y 0.00 que el aporte registrado está pendiente. El promedio se
calcula sobre los meses registrados, incluyendo pendientes. Los datos se guardan
en memoria durante la sesión; no hay persistencia entre ejecuciones.

## Estructuras y tipos

* Vector: lista de registros de tipo Aporte y lista de integrantes únicos.
* Matriz: lista de listas de 12 columnas para los meses.
* Registro: clase Aporte que reúne los datos de un aporte.
* POO: clases Aporte y Asociacion, con atributos privados y propiedades de lectura.
* Tipos: str (cédula, nombres, cargo), int (mes), float (valor),
  str de longitud 1 (estado A/P, equivalente a carácter) y bool (pagado).
* Conversión: int y float convierten el texto introducido por teclado.
* Validaciones: formato de cédula de 10 dígitos (no verificación oficial),
  nombre y cargo, mes, valor positivo finito, estado y duplicados por mes.

## Pruebas

Ejecutar `python -m unittest -v` para las pruebas automatizadas.
Para una prueba manual, utilizar cédulas y nombres ficticios:




