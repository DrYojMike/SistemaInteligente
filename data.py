ESTACIONES = [
    "Portal Norte",
    "Portal Sur",
    "Heroes",
    "Calle 72",
    "Museo Nacional",
    "Portal 80",
    "Calle 100",
    "Calle 85",
    "Avenida Jimenez",
    "Ricaurte",
    "Las Aguas",
    "Universidades"
]


CONEXIONES = {

    "Portal Norte": [
        {
            "destino": "Calle 100",
            "tiempo": 8,
            "activa": True
        },
        {
            "destino": "Portal Sur",
            "tiempo": 18,
            "activa": True
        },
        {
            "destino": "Calle 85",
            "tiempo": 12,
            "activa": False
        }
    ],

    "Portal Sur": [
        {
            "destino": "Portal Norte",
            "tiempo": 18,
            "activa": True
        },
        {
            "destino": "Ricaurte",
            "tiempo": 12,
            "activa": True
        }
    ],

    "Calle 100": [
        {
            "destino": "Portal Norte",
            "tiempo": 8,
            "activa": True
        },
        {
            "destino": "Calle 85",
            "tiempo": 5,
            "activa": True
        },
        {
            "destino": "Heroes",
            "tiempo": 9,
            "activa": True
        }
    ],

    "Calle 85": [
        {
            "destino": "Calle 100",
            "tiempo": 5,
            "activa": True
        },
        {
            "destino": "Calle 72",
            "tiempo": 7,
            "activa": True
        },
        {
            "destino": "Heroes",
            "tiempo": 6,
            "activa": True
        }
    ],

    "Heroes": [
        {
            "destino": "Calle 100",
            "tiempo": 9,
            "activa": True
        },
        {
            "destino": "Calle 85",
            "tiempo": 6,
            "activa": True
        },
        {
            "destino": "Calle 72",
            "tiempo": 5,
            "activa": True
        },
        {
            "destino": "Portal 80",
            "tiempo": 11,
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
        },
        {
            "destino": "Las Aguas",
            "tiempo": 10,
            "activa": True
        }
    ],

    "Museo Nacional": [
        {
            "destino": "Calle 72",
            "tiempo": 7,
            "activa": True
        },
        {
            "destino": "Avenida Jimenez",
            "tiempo": 6,
            "activa": True
        },
        {
            "destino": "Universidades",
            "tiempo": 8,
            "activa": True
        }
    ],

    "Portal 80": [
        {
            "destino": "Heroes",
            "tiempo": 11,
            "activa": True
        },
        {
            "destino": "Avenida Jimenez",
            "tiempo": 15,
            "activa": True
        }
    ],

    "Avenida Jimenez": [
        {
            "destino": "Museo Nacional",
            "tiempo": 6,
            "activa": True
        },
        {
            "destino": "Portal 80",
            "tiempo": 15,
            "activa": True
        },
        {
            "destino": "Ricaurte",
            "tiempo": 7,
            "activa": True
        },
        {
            "destino": "Las Aguas",
            "tiempo": 5,
            "activa": False
        }
    ],

    "Ricaurte": [
        {
            "destino": "Avenida Jimenez",
            "tiempo": 7,
            "activa": True
        },
        {
            "destino": "Portal Sur",
            "tiempo": 12,
            "activa": True
        }
    ],

    "Las Aguas": [
        {
            "destino": "Calle 72",
            "tiempo": 10,
            "activa": True
        },
        {
            "destino": "Avenida Jimenez",
            "tiempo": 5,
            "activa": False
        },
        {
            "destino": "Universidades",
            "tiempo": 4,
            "activa": True
        }
    ],

    "Universidades": [
        {
            "destino": "Museo Nacional",
            "tiempo": 8,
            "activa": True
        },
        {
            "destino": "Las Aguas",
            "tiempo": 4,
            "activa": True
        }
    ]
}