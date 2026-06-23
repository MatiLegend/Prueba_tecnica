import pytest
from fastapi.testclient import TestClient
from main import app, repositorio_historial

# Cliente de pruebas: simula peticiones HTTP sin necesidad de levantar el servidor
cliente = TestClient(app)


# Se ejecuta antes de cada prueba para limpiar el historial
# Esto asegura que cada prueba sea independiente y no se afecten entre sí
@pytest.fixture(autouse=True)
def limpiar_historial():
    repositorio_historial._historial.clear()


# Prueba 1: envío exitoso por email (camino feliz)
def test_envio_email_exitoso():
    cuerpo = {"userId": "usuario_1", "message": "Hola por email", "channel": "email"}
    respuesta = cliente.post("/notifications", json=cuerpo)

    assert respuesta.status_code == 200
    assert respuesta.json()["channel"] == "email"


# Prueba 2: envío exitoso por sms (camino feliz)
def test_envio_sms_exitoso():
    cuerpo = {"userId": "usuario_2", "message": "Hola por sms", "channel": "sms"}
    respuesta = cliente.post("/notifications", json=cuerpo)

    assert respuesta.status_code == 200
    assert respuesta.json()["channel"] == "sms"


# Prueba 3: canal no soportado debe retornar error 400
def test_envio_canal_invalido():
    cuerpo = {"userId": "usuario_3", "message": "Prueba canal inválido", "channel": "whatsapp"}
    respuesta = cliente.post("/notifications", json=cuerpo)

    assert respuesta.status_code == 400
    assert "no está soportado" in respuesta.json()["detail"]


# Prueba 4: envío sin campo obligatorio debe retornar error 422
def test_envio_campos_faltantes():
    cuerpo_incompleto = {"message": "Sin userId", "channel": "email"}
    respuesta = cliente.post("/notifications", json=cuerpo_incompleto)

    assert respuesta.status_code == 422
    assert "userId" in str(respuesta.json()["detail"])


# Prueba 5: verificar que el historial guarda correctamente los envíos
def test_historial_registra_los_envios():
    # El historial empieza vacío
    assert cliente.get("/notifications").json() == {"data": []}

    # Enviamos dos notificaciones
    notificacion_1 = {"userId": "userA", "message": "Msg A", "channel": "email"}
    notificacion_2 = {"userId": "userB", "message": "Msg B", "channel": "sms"}
    cliente.post("/notifications", json=notificacion_1)
    cliente.post("/notifications", json=notificacion_2)

    # El historial debe tener exactamente 2 registros
    historial = cliente.get("/notifications").json()["data"]
    assert len(historial) == 2
    assert historial[0] == notificacion_1
    assert historial[1] == notificacion_2
