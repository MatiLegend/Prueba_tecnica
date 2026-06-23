# API de Notificaciones - Prueba Técnica Entry Level

API REST para el envío y consulta de notificaciones, desarrollada en Python con FastAPI.

---

## Tecnologías utilizadas

- **Python 3**
- **FastAPI** — Framework web para construir la API
- **Uvicorn** — Servidor web para correr la aplicación
- **Pydantic** — Validación automática de datos de entrada
- **pytest** — Framework para pruebas automatizadas

---

## Instalación

### 1. Clonar el repositorio
```bash
git clone <URL_DEL_REPOSITORIO>
cd Prueba_tecnica
```

### 2. Instalar las dependencias
```bash
pip install fastapi uvicorn pytest httpx
```

---

## Cómo ejecutar la API

```bash
uvicorn main:app --reload
```

El servidor quedará disponible en: `http://127.0.0.1:8000`

Para ver la documentación interactiva (Swagger UI), abre en tu navegador:
`http://127.0.0.1:8000/docs`

---

## Endpoints disponibles

### `POST /notifications`
Envía una notificación al usuario indicado.

**Cuerpo del request (JSON):**
```json
{
  "userId": "123",
  "message": "Hola, esto es una notificación",
  "channel": "email"
}
```
> `channel` acepta únicamente los valores: `"email"` o `"sms"`

**Respuesta exitosa (200):**
```json
{
  "userId": "123",
  "message": "Hola, esto es una notificación",
  "channel": "email"
}
```

---

### `GET /notifications`
Retorna el historial de todas las notificaciones enviadas.

**Respuesta exitosa (200):**
```json
{
  "data": [
    {
      "userId": "123",
      "message": "Hola, esto es una notificación",
      "channel": "email"
    }
  ]
}
```

---

## Cómo ejecutar las pruebas automatizadas

```bash
pytest test_main.py -v
```

Se ejecutarán 5 casos de prueba que cubren:
1. Envío exitoso por email
2. Envío exitoso por SMS
3. Canal inválido (error 400)
4. Campos faltantes (error 422)
5. Verificación del historial

---

## Estructura del proyecto

```
Prueba_tecnica/
│
├── main.py           # Endpoints de la API (POST y GET /notifications)
├── servicios.py      # Lógica de negocio, patrones Factory y Repository
├── test_main.py      # Pruebas automatizadas con pytest
├── logica.py         # Parte 1: lógica de ordenamiento sin funciones nativas
└── README.md         # Este archivo
```

---

## Patrones de diseño aplicados

- **Factory Method:** La clase `FabricaNotificaciones` selecciona el proveedor correcto (Email o SMS) según el canal recibido.
- **Strategy:** La clase abstracta `ProveedorNotificacion` define un contrato común que todos los proveedores deben implementar.
- **Repository:** La clase `RepositorioHistorial` centraliza el almacenamiento del historial en memoria.
