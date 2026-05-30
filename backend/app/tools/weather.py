from __future__ import annotations

import httpx


async def fetch_weather_signal(api_base: str, latitude: float | None = None, longitude: float | None = None) -> dict:
    if latitude is None or longitude is None:
        return {"temperature": 30, "precipitation_probability": 0, "demand_factor": 1.0}
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": "temperature_2m,precipitation_probability",
    }
    async with httpx.AsyncClient(timeout=10.0) as client:
        response = await client.get(api_base, params=params)
        response.raise_for_status()
    current = response.json().get("current", {})
    precipitation = float(current.get("precipitation_probability", 0) or 0)
    demand_factor = 0.9 if precipitation > 60 else 1.05 if precipitation < 20 else 1.0
    return {"temperature": current.get("temperature_2m", 30), "precipitation_probability": precipitation, "demand_factor": demand_factor}
