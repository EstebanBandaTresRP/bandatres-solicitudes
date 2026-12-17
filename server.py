import os
from aiohttp import web, ClientSession

CHANNEL_NAME = "BandaTres #solicitudes"

async def home(request):
    return web.FileResponse("index.html")

async def solicitud(request):
    webhook = os.getenv("DISCORD_WEBHOOK_URL")
    if not webhook:
        return web.json_response({"error": "Falta configurar DISCORD_WEBHOOK_URL en el hosting."}, status=500)
    try:
        data = await request.json()
    except Exception:
        return web.json_response({"error": "Solicitud inválida."}, status=400)

    fields = [
        ("Usuario de Discord", "discord"), ("Edad", "age"), ("Puesto", "role"),
        ("Tiempo en el servidor", "time"), ("Disponibilidad diaria", "availability"),
        ("Experiencia", "experience"), ("Motivación", "motivation"),
        ("Cualidades", "strength"), ("Resolver discusiones", "conflict"),
        ("Amigo rompe reglas", "rule"), ("Reporte importante", "report"),
        ("Trabajo en equipo", "team"), ("Mejoras", "improve"),
        ("Compromiso", "promise"), ("Información adicional", "extra")
    ]
    embed_fields = []
    for label, key in fields:
        value = str(data.get(key, "—")).strip() or "—"
        if len(value) > 1000:
            value = value[:997] + "..."
        embed_fields.append({"name": label, "value": value, "inline": False})

    payload = {
        "username": "BandaTres | Solicitudes",
        "embeds": [{
            "title": "📩 Nueva solicitud de Staff",
            "description": "Se recibió una nueva solicitud desde la página web.",
            "color": 15158332,
            "fields": embed_fields
        }]
    }
    try:
        async with ClientSession() as session:
            async with session.post(webhook, json=payload) as response:
                if response.status not in (200, 204):
                    return web.json_response({"error": "Discord rechazó el envío. Revisa el webhook."}, status=502)
        return web.json_response({"ok": True})
    except Exception:
        return web.json_response({"error": "No se pudo conectar con Discord."}, status=502)

app = web.Application(client_max_size=64 * 1024)
app.router.add_get("/", home)
app.router.add_post("/solicitud", solicitud)

if __name__ == "__main__":
    port = int(os.getenv("PORT", "8080"))
    web.run_app(app, host="0.0.0.0", port=port)
