# Documentación de resultados – Actividad 6.2  
## Verificación de la correcta ejecución de los programas

**Ejercicio:** Reservation System (Sistema de reservaciones)  
**Recursos utilizados:** unittest, coverage, flake8, pylint, script de generación de datos.

---

## 1. Recursos indicados utilizados

| Recurso | Uso |
|--------|-----|
| **unittest** (Python) | Tests unitarios para clases y managers (Req 3). |
| **Archivos de datos** | Generados por el proyecto con `scripts/generate_test_data.py` (no incluidos en la entrega; se generan localmente). |
| **PEP8 / Flake8** | Verificación de estilo (Req 6). |
| **Pylint** | Verificación de calidad de código sin warnings (Req 7). |
| **Coverage** | Cobertura de líneas ≥ 85% (Req 4). |

---

## 2. Pruebas unitarias (unittest)

Se ejecutaron todas las pruebas desde la raíz del proyecto:

```bash
python -m unittest discover -s tests -v
```

### Resultado: **36 tests OK**

| Módulo | Tests | Descripción |
|--------|-------|-------------|
| **test_hotel** | 12 | Creación de Hotel, serialización, HotelManager: create, delete, display, modify, reserve_room, cancel_reservation_room. |
| **test_customer** | 12 | Creación de Customer, serialización, CustomerManager: create, delete, display, modify. |
| **test_reservation** | 10 | Creación de Reservation, serialización, ReservationManager: create_reservation, cancel_reservation. |
| **test_storage** | 6 | load_json (archivo inexistente, JSON inválido, tipo no lista), save_json (éxito, creación de directorio). |

### Salida resumida de la ejecución

```
test_customer_creation ... ok
test_customer_email ... ok
test_customer_from_dict ... ok
test_customer_from_dict_invalid ... ok
test_customer_repr ... ok
test_customer_to_dict ... ok
test_create_customer ... ok
test_delete_customer ... ok
test_display_customer ... ok
test_modify_customer ... ok
test_hotel_creation ... ok
test_hotel_from_dict ... ok
test_hotel_from_dict_invalid ... ok
test_hotel_repr ... ok
test_hotel_rooms ... ok
test_hotel_to_dict ... ok
test_cancel_reservation_room ... ok
test_create_hotel ... ok
test_delete_hotel ... ok
test_display_hotel ... ok
test_modify_hotel ... ok
test_reserve_room ... ok
test_reservation_creation ... ok
test_reservation_from_dict ... ok
test_reservation_from_dict_invalid ... ok
test_reservation_repr ... ok
test_reservation_to_dict ... ok
test_reservation_with_room ... ok
test_cancel_reservation ... ok
test_create_reservation ... ok
test_load_json_invalid_json ... ok
test_load_json_missing_file ... ok
test_load_json_not_list ... ok
test_load_json_valid ... ok
test_save_json_creates_dir ... ok
test_save_json_success ... ok

----------------------------------------------------------------------
Ran 36 tests in 0.017s
OK
```

Los mensajes `[Error] ...` que aparecen durante los tests son **esperados**: corresponden al manejo de datos inválidos (Req 5). Los errores se muestran en consola y la ejecución continúa.

---

## 3. Cobertura de código (Req 4: ≥ 85%)

Comando:

```bash
coverage run -m unittest discover -s tests
coverage report --include="src/*" -m
```

### Resultado: **90% de cobertura total (requisito cumplido)**

| Archivo | Stmts | Miss | Cobertura |
|---------|-------|------|-----------|
| src/__init__.py | 0 | 0 | 100% |
| src/customer.py | 75 | 5 | 93% |
| src/hotel.py | 97 | 6 | 94% |
| src/reservation.py | 63 | 6 | 90% |
| src/storage.py | 32 | 10 | 69% |
| **TOTAL** | **267** | **27** | **90%** |

La cobertura acumulada supera el 85% requerido.

---

## 4. Cumplimiento PEP8 – Flake8 (Req 6)

Comando:

```bash
flake8 src tests scripts main.py --max-line-length=100 --extend-ignore=E203,W503
```

### Resultado: **Sin errores (exit code 0)**

El código cumple con el estándar PEP8 según la configuración indicada.

---

## 5. Pylint – Sin warnings (Req 7)

Comando:

```bash
pylint src --max-line-length=100 --disable=C0114,C0115,C0116,R0903,R0801
```

### Resultado: **10.00/10**

```
Your code has been rated at 10.00/10
```

No se reportan warnings en el código fuente de `src/`.

---

## 6. Generación de archivos de datos para pruebas

Los archivos de datos **no vienen incluidos** en la entrega; se generan con el script del proyecto:

```bash
python scripts/generate_test_data.py
```

### Resultado de la ejecución

```
Written: .../Pruebas/data/hotels.json
Written: .../Pruebas/data/customers.json
Written: .../Pruebas/data/reservations.json
Test data generation complete.
```

### Contenido generado (ejemplo)

- **data/hotels.json:** Hoteles con id, name y rooms (habitaciones con estado reservado/libre).
- **data/customers.json:** Clientes con id, name y email.
- **data/reservations.json:** Reservaciones con id, customer_id, hotel_id, room_id y status.

Estos archivos se utilizan para ejecutar el programa con menú (`main.py`) y, si se desea, para pruebas de integración o manuales.

---

## 7. Programa principal (menú consola)

El programa `main.py` ofrece un menú de consola que utiliza los managers y los archivos en `data/`:

```bash
python main.py
```

Opciones del menú: crear/eliminar/mostrar/modificar hotel; reservar/cancelar habitación; crear/eliminar/mostrar/modificar cliente; crear/cancelar reservación; salir. La ejecución se considera correcta si el menú aparece y las opciones leen/escriben en los archivos sin excepciones no controladas.

---

## 8. Resumen de verificación

| Requisito | Recurso / Verificación | Resultado |
|-----------|------------------------|-----------|
| Req 3 – Tests unitarios | unittest (36 tests) | 36 OK |
| Req 4 – Cobertura ≥ 85% | coverage | 90% |
| Req 5 – Datos inválidos | Tests en test_storage + mensajes en consola | Cumplido |
| Req 6 – PEP8 | flake8 | Sin errores |
| Req 7 – Sin warnings | pylint | 10.00/10 |
| Archivos de datos | scripts/generate_test_data.py | Generados correctamente |
| Ejecución del programa | main.py | Menú funcional con persistencia en data/ |

**Conclusión:** Los programas se ejecutan correctamente. Las pruebas unitarias pasan, la cobertura supera el 85%, el código cumple PEP8 y Pylint no reporta warnings. Los archivos de datos para las pruebas se generan con el script indicado y los resultados quedan documentados en este archivo.
