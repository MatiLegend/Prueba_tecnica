from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field
from servicios import FabricaNotificaciones, RepositorioHistorial

# Inicio de la aplicación FastAPI
app = FastAPI(
    title="API de Notificaciones",
    description="Prueba Técnica - Entry Level (Trainee) para envío e historial de notificaciones.",
    version="1.0.0"
)

# Historial compartido durante toda la ejecución del servidor
repositorio_historial = RepositorioHistorial()


# Modelo de datos: define los campos obligatorios del cuerpo del POST
# Si falta algún campo, FastAPI responde automáticamente con error 422
class PeticionNotificacion(BaseModel):
    userId: str = Field(..., description="ID del usuario destinatario", min_length=1)
    message: str = Field(..., description="Contenido de la notificación", min_length=1)
    channel: str = Field(..., description="Canal de envío: 'email' o 'sms'", min_length=1)


# POST /notifications: recibe los datos, selecciona el proveedor y guarda en historial
@app.post("/notifications", status_code=status.HTTP_200_OK, summary="Enviar una notificación")
def enviar_notificacion(peticion: PeticionNotificacion):
    try:
        # La fábrica decide si usar ProveedorEmail o ProveedorSMS según el canal
        proveedor = FabricaNotificaciones.obtener_proveedor(peticion.channel)
        envio_exitoso = proveedor.enviar(peticion.userId, peticion.message)

        if not envio_exitoso:
            raise HTTPException(status_code=500, detail="Error al enviar la notificación.")

        # Guardamos el registro en memoria
        return repositorio_historial.guardar(peticion.userId, peticion.message, peticion.channel)

    except ValueError as error:
        # Canal no soportado: retorna error 400
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(error))


# GET /notifications: retorna la lista de todas las notificaciones enviadas
@app.get("/notifications", status_code=status.HTTP_200_OK, summary="Obtener historial de notificaciones")
def obtener_historial():
    return {"data": repositorio_historial.obtener_todos()}
