ESTACIONES = [
    "Portal Norte",
    "Portal Sur",
    "Heroes",
    "Calle 72",
    "Museo Nacional",
    "Potal 80",
]


CONEXIONES = {
    "Portal Norte": [
        {
            "destino": "Portal Sur",
            "tiempo": 8,
            "activa": True
        }
    ],

    "Portal Sur": [
        {
            "destino": "Heroes",
            "tiempo": 8,
            "activa": True
        },
        {
            "destino": "Portal Norte",
            "tiempo": 6,
            "activa": True
        }
    ],

    "Heroes": [
        {
            "destino": "Potal 80",
            "tiempo": 6,
            "activa": True
        },
        {
            "destino": "Calle 72",
            "tiempo": 5,
            "activa": True
        }
    ],

    "Calle 72": [
        {
            "destino": "Heroes",
            "tiempo": 5,
            "activa": True
        },
        {
            "destino": "Museo Nacional",
            "tiempo": 7,
            "activa": True
        }
    ],

    "Museo Nacional": [
        {
            "destino": "Calle 72",
            "tiempo": 7,
            "activa": True
        }
    ]
}