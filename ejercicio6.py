import json

equipos_futbol = [
    {
        "Nombre": "Real Madrid",
        "país": "España",
        "nivelAtaque": 95,
        "nivelDefensa": 90
    },
    {
        "Nombre": "Manchester City",
        "país": "Inglaterra",
        "nivelAtaque": 94,
        "nivelDefensa": 88
    },
    {
        "Nombre": "Bayern Múnich",
        "país": "Alemania",
        "nivelAtaque": 92,
        "nivelDefensa": 87
    },
    {
        "Nombre": "Paris Saint-Germain",
        "país": "Francia",
        "nivelAtaque": 91,
        "nivelDefensa": 85
    }
]

json_legible = json.dumps(equipos_futbol, indent=4, ensure_ascii=False)

print(json_legible)