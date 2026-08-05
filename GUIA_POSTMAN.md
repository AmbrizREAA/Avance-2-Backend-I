# Guía de Postman para la API de la Biblioteca

Guía paso a paso para probar los endpoints de la API REST del proyecto con Postman.

## 1. Preparación

1. Activa el entorno virtual y levanta el servidor:

   ```bash
   env/Scripts/python manage.py runserver
   ```

2. Abre Postman y crea una nueva colección llamada, por ejemplo, `Biblioteca API`.

3. La URL base de todas las peticiones es:

   ```
   http://127.0.0.1:8000
   ```

> **Importante:** todas las rutas de la API terminan en `/` (por ejemplo `/api/libros/`). Si olvidas la diagonal final, Django puede rechazar la petición.

## 2. Endpoints disponibles

Cada modelo tiene dos rutas: una de **lista** (todos los objetos) y una de **detalle** (un objeto por su `id`).

| Modelo | Lista (GET, POST) | Detalle (GET, PUT, PATCH, DELETE) |
|---|---|---|
| Grupo | `/api/grupos/` | `/api/grupos/<id>/` |
| Estudiante | `/api/estudiantes/` | `/api/estudiantes/<id>/` |
| Profesor | `/api/profesores/` | `/api/profesores/<id>/` |
| Materia | `/api/materias/` | `/api/materias/<id>/` |
| Libro | `/api/libros/` | `/api/libros/<id>/` |

---

## 3. GET — Obtener datos

### 3.1 Obtener la lista completa

1. Crea una nueva petición en Postman.
2. Selecciona el método **GET**.
3. Escribe la URL: `http://127.0.0.1:8000/api/libros/`
4. Presiona **Send**.

Respuesta esperada: código **200 OK** y un arreglo JSON con todos los libros:

```json
[
    {
        "id": 1,
        "nombre": "Los fundamentos de computación",
        "autor": "Carlos Arias",
        "isbn": "9788497592203",
        "disponible": true
    }
]
```

### 3.2 Obtener un solo objeto (detalle)

1. Método **GET**.
2. URL con el `id` al final: `http://127.0.0.1:8000/api/libros/1/`
3. **Send**.

- Si el objeto existe: **200 OK** con el objeto en JSON.
- Si no existe: **404 Not Found** (sin contenido).

---

## 4. POST — Crear un objeto

El POST se hace sobre la ruta de **lista** (sin `id`).

1. Selecciona el método **POST**.
2. URL: `http://127.0.0.1:8000/api/libros/`
3. Ve a la pestaña **Body** → selecciona **raw** → en el menú de la derecha elige **JSON**.
4. Escribe el cuerpo de la petición:

   ```json
   {
       "nombre": "Clean Code",
       "autor": "Robert C. Martin",
       "isbn": "9780132350884",
       "disponible": true
   }
   ```

5. **Send**.

- Si los datos son válidos: **201 Created** con el objeto creado (incluye su nuevo `id`).
- Si hay errores: **400 Bad Request** con el detalle, por ejemplo:

  ```json
  {
      "isbn": ["libro with this isbn already exists."]
  }
  ```

> **Ojo con las llaves foráneas:** para crear un `Estudiante` debes mandar el `id` de un grupo que ya exista (`"grupo": 1`), y para una `Materia` el `id` de un profesor (`"profesor": 1`). Los campos únicos (`matricula`, `codigo`, `isbn`) no pueden repetirse.

---

## 5. PUT y PATCH — Actualizar un objeto

Ambos se hacen sobre la ruta de **detalle** (con `id`).

- **PUT**: reemplaza el objeto completo; debes enviar **todos** los campos.
- **PATCH**: actualización parcial; solo envías los campos que quieres cambiar.

### 5.1 Ejemplo con PATCH (el más común)

1. Método **PATCH**.
2. URL: `http://127.0.0.1:8000/api/libros/1/`
3. **Body** → **raw** → **JSON**:

   ```json
   {
       "disponible": false
   }
   ```

4. **Send** → **200 OK** con el objeto actualizado.

### 5.2 Ejemplo con PUT

Misma URL, pero con todos los campos obligatorios:

```json
{
    "nombre": "Los fundamentos de computación",
    "autor": "Carlos Arias",
    "isbn": "9788497592203",
    "disponible": false
}
```

Si falta algún campo en un PUT, la API responde **400 Bad Request** indicando cuál falta.

---

## 6. DELETE — Eliminar un objeto

1. Selecciona el método **DELETE**.
2. URL con el `id`: `http://127.0.0.1:8000/api/libros/6/`
3. **Send**. No necesitas Body.

- Si se elimina: **204 No Content** (respuesta vacía, es lo correcto).
- Si el `id` no existe: **404 Not Found**.

> **Cuidado:** eliminar un `Grupo` o `Profesor` también elimina en cascada sus estudiantes o materias relacionados.

---

## 7. Códigos de respuesta (resumen)

| Código | Significado | Cuándo aparece |
|---|---|---|
| 200 OK | Éxito | GET, PUT, PATCH correctos |
| 201 Created | Recurso creado | POST correcto |
| 204 No Content | Eliminado | DELETE correcto |
| 400 Bad Request | Datos inválidos | POST/PUT/PATCH con errores de validación |
| 404 Not Found | No existe | El `id` de la URL no está en la base de datos |

## 8. Flujo de práctica sugerido

1. **GET** `/api/grupos/` → verifica que la API responde.
2. **POST** `/api/grupos/` → crea un grupo nuevo.
3. **GET** `/api/grupos/<id>/` → consulta el grupo que creaste.
4. **PATCH** `/api/grupos/<id>/` → cambia su salón.
5. **DELETE** `/api/grupos/<id>/` → elimínalo.
6. Repite el flujo con libros, incluyendo la prueba de **ISBN duplicado** para ver el error 400.
