BANDATRES - FORMULARIO WEB SEPARADO (NO MODIFICA app.py)

1) En Discord abre el canal #solicitudes.
2) Editar canal > Integraciones > Webhooks > Nuevo webhook.
3) Copia la URL del webhook. No la publiques ni la pongas en index.html.
4) Sube esta carpeta a un hosting Python (por ejemplo, un servicio web).
5) Instala dependencias: pip install -r requirements.txt
6) Configura la variable secreta DISCORD_WEBHOOK_URL con la URL del webhook.
7) Comando de inicio: python server.py
8) Abre la URL pública que te dé el hosting.

Tu bot app.py no se modifica ni necesita estar en el mismo hosting.
El webhook debe pertenecer al canal #solicitudes.
No compartas la URL del webhook: cualquiera que la tenga puede publicar en ese canal.
