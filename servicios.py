from abc import ABC, abstractmethod
from typing import List, Dict, Any


# Clase base: define el contrato que todos los proveedores deben cumplir
# Cualquier proveedor nuevo (ej: WhatsApp) debe tener el método enviar()
class ProveedorNotificacion(ABC):
    @abstractmethod
    def enviar(self, usuario_id: str, mensaje: str) -> bool:
        pass


# Proveedor de Email: simula el envío de un correo electrónico
class ProveedorEmail(ProveedorNotificacion):
    def enviar(self, usuario_id: str, mensaje: str) -> bool:
        print(f"[EMAIL] Usuario: {usuario_id} - Mensaje: '{mensaje}'")
        return True


# Proveedor de SMS: simula el envío de un mensaje de texto
class ProveedorSMS(ProveedorNotificacion):
    def enviar(self, usuario_id: str, mensaje: str) -> bool:
        print(f"[SMS] Usuario: {usuario_id} - Mensaje: '{mensaje}'")
        return True


# Patrón Factory: decide qué proveedor usar según el canal recibido
# Si se quiere agregar un canal nuevo, solo se modifica esta clase
class FabricaNotificaciones:
    @staticmethod
    def obtener_proveedor(canal: str) -> ProveedorNotificacion:
        canal = canal.strip().lower()
        if canal == "email":
            return ProveedorEmail()
        elif canal == "sms":
            return ProveedorSMS()
        else:
            raise ValueError(f"El canal '{canal}' no está soportado. Canales válidos: 'email', 'sms'.")


# Historial en memoria: guarda y retorna las notificaciones enviadas
# Si el servidor se apaga, el historial se pierde (está en RAM)
class RepositorioHistorial:
    def __init__(self):
        self._historial: List[Dict[str, Any]] = []

    def guardar(self, usuario_id: str, mensaje: str, canal: str) -> Dict[str, Any]:
        registro = {
            "userId": usuario_id,
            "message": mensaje,
            "channel": canal
        }
        self._historial.append(registro)
        return registro

    def obtener_todos(self) -> List[Dict[str, Any]]:
        return self._historial
