# A01796849_A6.2 – Actividad 6.2: Reservation System

**Proyecto:** A01796849_A6.2  
Repositorio para el ejercicio de programación de la Actividad 6.2 (Sistema de reservaciones).

## Descripción

Implementación en Python de un sistema de reservaciones con las siguientes abstracciones:

- **Hotel**: gestión de hoteles (crear, eliminar, mostrar, modificar, reservar habitación, cancelar reservación).
- **Reservation**: crear y cancelar reservaciones (cliente + hotel).
- **Customer**: gestión de clientes (crear, eliminar, mostrar, modificar).

Los datos se persisten en archivos. Incluye tests unitarios (unittest), cobertura ≥ 85%, manejo de datos inválidos, y cumplimiento de PEP8 (Flake8 y PyLint sin warnings).

**Documentación de resultados:** Ver [Documentacion_Resultados.md](Documentacion_Resultados.md) con la verificación de ejecución, pruebas y evidencias.

## Estructura del proyecto

```
Pruebas/
├── data/                # Archivos de datos (generados para pruebas)
│   ├── hotels.json
│   ├── customers.json
│   └── reservations.json
├── scripts/
│   └── generate_test_data.py   # Genera los archivos de data/
├── src/                 # Código fuente (clases y persistencia)
│   ├── hotel.py         # Hotel, HotelManager
│   ├── customer.py      # Customer, CustomerManager
│   ├── reservation.py   # Reservation, ReservationManager
│   └── storage.py       # load_json, save_json (manejo de errores)
├── tests/               # Tests unitarios (unittest)
├── main.py              # Menú consola (Console I/O)
├── README.md
├── .gitignore
└── Actividad 6.2_Ejercicios-1.pdf
```

**Nota:** El enunciado mencionaba "archivos que se incluyen"; los archivos de datos se **generan** con el script anterior (no vienen en la entrega).

## Requisitos

- Python 3.8+
- Solo biblioteca estándar (json, unittest, etc.). Opcional: `coverage`, `flake8`, `pylint` para cobertura y estilo.

## Generar datos de prueba

```bash
python scripts/generate_test_data.py
```

## Ejecutar programa (menú consola)

```bash
python main.py
```

## Ejecutar tests

Desde la raíz del proyecto (Pruebas):

```bash
python -m unittest discover -s tests -v
```

## Cobertura

```bash
pip install coverage
coverage run -m unittest discover -s tests
coverage report
```

## Estilo (PEP8)

```bash
pip install flake8 pylint
flake8 src tests
pylint src
```
