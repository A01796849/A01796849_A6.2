# Subir el proyecto A01796849_A6.2 a tu repositorio personal

El proyecto está listo y con nombre **A01796849_A6.2**. Sigue estos pasos para cargarlo en tu repositorio remoto (GitHub, GitLab, etc.).

## 1. Crear el repositorio remoto

- En **GitHub** (o tu plataforma): **New repository**.
- **Nombre del repositorio:** `A01796849_A6.2`
- No inicialices con README si ya tienes commits locales (ya los tienes).
- Anota la URL del repo (ej. `https://github.com/TU_USUARIO/A01796849_A6.2.git`).

## 2. Conectar y subir desde tu máquina

Abre la terminal en la carpeta del proyecto (Pruebas) y ejecuta:

```bash
cd "/Users/Sol/Desktop/Kipustec/TEC/Trimestre 4/Semana 6/Pruebas"

# Añadir el remoto (sustituye TU_USUARIO y la URL por la de tu repo)
git remote add origin https://github.com/TU_USUARIO/A01796849_A6.2.git

# Subir la rama main
git push -u origin main
```

Si tu repo ya tenía un `origin` y quieres reemplazarlo:

```bash
git remote remove origin
git remote add origin https://github.com/TU_USUARIO/A01796849_A6.2.git
git push -u origin main
```

## 3. Comprobar

- Entra a la URL del repositorio en el navegador.
- Deberías ver: `README.md`, `src/`, `tests/`, `data/`, `scripts/`, `main.py`, `Documentacion_Resultados.md`, etc.

---

**Resumen:** El proyecto ya está nombrado **A01796849_A6.2** en el README y en los commits. Solo falta crear el repo remoto con ese nombre, añadir `origin` con la URL correcta y hacer `git push -u origin main`.
