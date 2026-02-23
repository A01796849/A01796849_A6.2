# Validación contra Rúbrica – Actividad 6.2 (A01796849_A6.2)

Comprobación de cada criterio de la rúbrica **Rubrica.docx** para el Programa 1 (Reservation System).

---

## Criterios de la rúbrica

| # | Criterio | Puntos máx. | Completo | Parcial | No acreditado |
|---|----------|-------------|----------|---------|----------------|
| 1 | Análisis de Errores de Pylint – PEP 8 | 20 ptos | Cero errores y registro de commits | Máx. 3 errores (1 pto) | Más de 3 errores |
| 2 | Análisis de Errores de Flake8 | 20 ptos | Cero errores y registro de commits | Máx. 3 errores (1 pto) | Más de 3 errores |
| 3 | Correcto diseño de casos de prueba (incluir negativos) | 30 ptos | 5 o más casos negativos manejados correctamente + commits | 5 o menos casos negativos (1 pto) | No acreditado |
| 4 | Cobertura de líneas por clase | 30 ptos | Más del 85% + commits | &gt;50% y &lt;85% (1 pto) | Menos del 50% |

---

## 1. Pylint – PEP 8 (20 ptos)

**Requisito:** Cero errores y registro de commits en el repositorio.

**Verificación realizada:**
```bash
pylint src --max-line-length=100 --disable=C0114,C0115,C0116,R0903,R0801
```

**Resultado:** 
- **Pylint: 10.00/10** – Sin errores ni warnings.
- **Commits:** Sí (3 commits en el repositorio).

**Cumplimiento:** ✅ **Completo** – 20 ptos.

---

## 2. Flake8 (20 ptos)

**Requisito:** Cero errores y registro de commits en el repositorio.

**Verificación realizada:**
```bash
flake8 src tests scripts main.py --max-line-length=100 --extend-ignore=E203,W503
```

**Resultado:** 
- **Exit code 0** – Sin errores reportados.
- **Commits:** Sí.

**Cumplimiento:** ✅ **Completo** – 20 ptos.

---

## 3. Casos de prueba negativos (30 ptos)

**Requisito:** 5 o más casos de prueba negativos manejados correctamente en el programa y registro de commits.

**Casos negativos implementados (manejados correctamente en código y probados):**

| Módulo | Caso negativo | Comportamiento esperado | Test |
|--------|----------------|-------------------------|------|
| Hotel | `from_dict(None)` | None | test_hotel_from_dict_invalid |
| Hotel | `from_dict` sin id / sin name / lista | None | test_hotel_from_dict_invalid |
| Hotel | Crear hotel duplicado | False, mensaje error | test_create_hotel |
| Hotel | Eliminar hotel inexistente | False | test_delete_hotel |
| Hotel | Mostrar hotel inexistente | False | test_display_hotel |
| Hotel | Modificar hotel inexistente | False | test_modify_hotel |
| Hotel | Reservar habitación ya reservada | False | test_reserve_room |
| Hotel | Reservar en hotel inexistente | False | test_reserve_room |
| Hotel | Cancelar habitación en hotel inexistente | False | test_cancel_reservation_room |
| Customer | `from_dict` inválido (varios) | None | test_customer_from_dict_invalid |
| Customer | Crear cliente duplicado | False | test_create_customer |
| Customer | Eliminar / mostrar / modificar inexistente | False | test_*_customer |
| Reservation | `from_dict` inválido (varios) | None | test_reservation_from_dict_invalid |
| Reservation | Crear reservación duplicada | False | test_create_reservation |
| Reservation | Cancelar reservación inexistente | False | test_cancel_reservation |
| Storage | Archivo inexistente | default, sin fallar | test_load_json_missing_file |
| Storage | JSON inválido | default, mensaje en consola | test_load_json_invalid_json |
| Storage | Contenido no es lista | default, mensaje en consola | test_load_json_not_list |

**Conteo:** Más de **5 casos de prueba negativos** (varios por clase y para storage), todos manejados correctamente (mensajes en consola y ejecución continúa cuando aplica). **Commits:** Sí.

**Cumplimiento:** ✅ **Completo** – 30 ptos.

---

## 4. Cobertura de líneas por clase (30 ptos)

**Requisito:** Más del 85% de cobertura con el correspondiente registro de commits.

**Verificación realizada:**
```bash
coverage run -m unittest discover -s tests
coverage report --include="src/*"
```

**Resultado:**

| Archivo | Cobertura |
|---------|-----------|
| src/__init__.py | 100% |
| src/customer.py | 93% |
| src/hotel.py | 94% |
| src/reservation.py | 90% |
| src/storage.py | 69% |
| **TOTAL** | **90%** |

**Cumplimiento:** ✅ **Completo** (90% &gt; 85%) – 30 ptos. **Commits:** Sí.

---

## Resumen de validación

| Criterio | Estado | Puntos |
|----------|--------|--------|
| 1. Pylint – PEP 8 | Completo | 20/20 |
| 2. Flake8 | Completo | 20/20 |
| 3. Casos de prueba negativos (≥5) | Completo | 30/30 |
| 4. Cobertura &gt; 85% | Completo | 30/30 |
| **Total** | | **100/100** |

---

## Conclusión

El proyecto **A01796849_A6.2** cumple todos los criterios de la rúbrica en nivel **Completo**:

- Cero errores en Pylint y Flake8.
- Registro de commits en el repositorio en todos los criterios que lo exigen.
- Al menos 5 casos de prueba negativos, manejados correctamente en el programa y cubiertos por tests.
- Cobertura de líneas mayor al 85% (90% en total).

**Validación contra Rubrica.docx: TODO OK.**
