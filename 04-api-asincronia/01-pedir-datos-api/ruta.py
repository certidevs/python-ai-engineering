import httpx2

respuesta = httpx2.get(
    "https://archive-api.open-meteo.com/v1/archive",
    params={
        "latitude": 42.65,
        "longitude": -0.03,
        "start_date": "2025-12-20",
        "end_date": "2025-12-22",
        "daily": "temperature_2m_min,snowfall_sum",
        "timezone": "Europe/Madrid",
    },
    timeout=10,
)
print("Estado:", respuesta.status_code, respuesta.headers["content-type"])
print("Dirección:", respuesta.url)
print("Campos:", list(respuesta.json()))
for campo, valores in respuesta.json()["daily"].items():
    print(campo, valores)
