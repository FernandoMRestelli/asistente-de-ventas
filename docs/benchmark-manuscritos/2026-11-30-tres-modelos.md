# Registro de la corrida 2026-11-30-tres-modelos

Huella del prompt: 268e151f. Modelos: `huggingface:Qwen/Qwen3-VL-2B-Instruct`, `openai:gpt-6-luna`, `openai:gpt-6.1-terra`.

## Por modelo

| Modelo | Grupo | Fotos | S (a) | S (b) | Errores graves (b) | Segundos p50 | Tokens entrada / salida | USD |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| huggingface:Qwen/Qwen3-VL-2B-Instruct | desarrollo | 3 | 0.337 | 0.550 | 31.7 % | 125.28 | 11470 / 5564 | 0.0000 |
| openai:gpt-6-luna | desarrollo | 3 | 0.622 | 0.749 | 19.5 % | 26.59 | 11283 / 11853 | 0.0071 |
| openai:gpt-6.1-terra | desarrollo | 3 | 0.855 | 0.942 | 2.4 % | 36.32 | 11283 / 5849 | 0.0405 |

## p01-A

Lista L13, grupo desarrollo, luz natural, papel hoja lisa, 15 renglones esperados.

<img src="../../tests/fixtures/benchmark_manuscritos/fotos/p01-A.jpg" alt="Foto p01-A" width="360">

| Modelo | S (a) | S (b) | Omitidos | Errores graves | Sobrantes | Dudas | Segundos | Tokens entrada / salida | USD |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| huggingface:Qwen/Qwen3-VL-2B-Instruct | 0.77 | 0.81 | 1 | 1 | 2 | 8 | 153 | 3990 / 2077 | 0.0000 |
| openai:gpt-6-luna | 0.68 | 0.89 | 1 | 1 | 1 | 2 | 27 | 3981 / 4021 | 0.0024 |
| openai:gpt-6.1-terra | 1.00 | 0.99 | 0 | 0 | 0 | 1 | 20 | 3981 / 1365 | 0.0108 |

Lo que leyó cada modelo, en el nivel (b):

| # | Esperado | huggingface:Qwen/Qwen3-VL-2B-Instruct | openai:gpt-6-luna | openai:gpt-6.1-terra |
| --- | --- | --- | --- | --- |
| 1 | 2 sh keratina Nordika x900 | duda: 2 sh Keratina Nordika x900 | bien: 2 sh keratina Nordika x900 | bien: 2 sh keratina Nordika x900 |
| 2 | Kapris oxidante 20 vol x900 — (1) | bien: Kapris oxidante 20 vol x900 - (1) | bien: Kapris oxidante 20 vol x900 - (1) | bien: Kapris oxidante 20 vol x900 - (1) |
| 3 | Kapris tintura 7.1 x3 | omitido | omitido | duda: tintura 7.1 x3 |
| 4 | media docena masc argan Lumine 250 | duda: Media docena masc. argan Lumine 250 | duda: Media docena masc. agen Lumine 250 | bien: Media docena masc. argan Lumine 250 |
| 5 | Silkara protector térmico (7) | duda: Silkara protector termico (7) | bien: Silkara protecto térmico (7) | bien: Silkara protector térmico (7) |
| 6 | media docena acond argan Orkidea 300 | duda: Media docena acond. argan Orkidea 300 | bien: media docena acond. argan Orkidea 300 | bien: media docena acond. argan Orkidea 300 |
| 7 | 1 baño de crema coco Trevia 1k | bien: 1 baño de crema de coco Trevia 1k | bien: 1 baño de crema de coco Trevia 1k | bien: 1 baño de crema de coco Trevia 1k |
| 8 | Fiorela ox 30 vol 900 (2) | bien: Fiorela ox 30 vol 900 (2) | bien: Fiorela ox 30 vol 900 (2) | bien: Fiorela ox 30 vol 900 (2) |
| 9 | Orkidea ampolla reparadora 20 u | duda: Orkidea ampolla reparadora 20 u | bien: Orkidea ampolla reparadora 20 u | bien: Orkidea ampolla reparadora 20 u |
| 10 | Lumine crema de peinar rulos x300 — 4 | duda: Lumine cremer de peinar rulos x300 -4 | bien: Lumine crema de peinar rulos x300 -4 | bien: Lumine crema de peinar rulos x300 - 4 |
| 11 | Argania tintura 4.0 — 3 | duda: Argenia tintura 4.0 -3 | duda: Argania tintura 4.0 -3 | bien: tintura 4.0 x3 |
| 12 | Lumine sh nutrición 300 — 6 | bien: Lumine sh nutricion 300 -6 | bien: Lumine sh nutricion 300 -6 | bien: Lumine sh nutricion 300 - 6 |
| 13 | Kapris sh matizador 300 x 2 | bien: Kapris sh matizador 300 x2 | bien: Kapris sh matizador 300 x2 | bien: Kapris sh matizador 300 x2 |
| 14 | 4 Belkor sh nutrición 300 | bien: 4 Belkar sh nutricion 300 | bien: 4 Belkor sh nutricion 300 | bien: 4 Belkor sh nutrición 300 |
| 15 | diez gel fijador Kapris 500 | duda: diez gel fijador kapris 500 | bien: diez gel fijador Kapris 500 | bien: diez gel fijador Kapris 500 |
|  | **sobra** | PEDIDO PARA NORMA; Kapris tinture 7.1 x3 | Kapris tinture 7.1 x3 | - |

<details><summary>JSON de <code>huggingface:Qwen/Qwen3-VL-2B-Instruct</code></summary>

```json
{
  "legible": true,
  "tipo": "lista_pedido",
  "texto": "PEDIDO PARA NORMA\n2 sh Keratina Nordika x900\nKapris oxidante 20 vol x900 - (1)\nKapris tinture 7.1 x3\nMedia docena masc. argan Lumine 250\nSilkara protector termico (7)\nMedia docena acond. argan Orkidea 300\n1 baño de crema de coco Trevia 1k\nFiorela ox 30 vol 900 (2)\nOrkidea ampolla reparadora 20 u\nLumine cremer de peinar rulos x300 -4\nArgenia tintura 4.0 -3\nLumine sh nutricion 300 -6\nKapris sh matizador 300 x2\n4 Belkar sh nutricion 300\ndiez gel fijador kapris 500",
  "encabezado": null,
  "renglones": [
    {
      "texto": "PEDIDO PARA NORMA",
      "cantidad": null,
      "producto": null,
      "marca": null,
      "presentacion": null,
      "cantidad_escrita": null,
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "2 sh Keratina Nordika x900",
      "cantidad": 2.0,
      "producto": "Keratina Nordika",
      "marca": "Nordika",
      "presentacion": "x900",
      "cantidad_escrita": "x900",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Kapris oxidante 20 vol x900 - (1)",
      "cantidad": 1.0,
      "producto": "Kapris oxidante",
      "marca": "Kapris",
      "presentacion": "20 vol x900",
      "cantidad_escrita": "x900",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Kapris tinture 7.1 x3",
      "cantidad": 3.0,
      "producto": "Kapris tinture",
      "marca": "Kapris",
      "presentacion": "7.1",
      "cantidad_escrita": "x3",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Media docena masc. argan Lumine 250",
      "cantidad": 6.0,
      "producto": "Media docena masc.",
      "marca": "argan",
      "presentacion": "Lumine 250",
      "cantidad_escrita": "250",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Silkara protector termico (7)",
      "cantidad": 7.0,
      "producto": "Silkara protector termico",
      "marca": "Silkara",
      "presentacion": "(7)",
      "cantidad_escrita": "(7)",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Media docena acond. argan Orkidea 300",
      "cantidad": 6.0,
      "producto": "Media docena acond.",
      "marca": "argan",
      "presentacion": "Orkidea 300",
      "cantidad_escrita": "300",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "1 baño de crema de coco Trevia 1k",
      "cantidad": 1.0,
      "producto": "1 baño de crema de coco",
      "marca": "Trevia",
      "presentacion": "1k",
      "cantidad_escrita": "1k",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Fiorela ox 30 vol 900 (2)",
      "cantidad": 2.0,
      "producto": "Fiorela ox",
      "marca": "Fiorela",
      "presentacion": "30 vol 900",
      "cantidad_escrita": "900",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Orkidea ampolla reparadora 20 u",
      "cantidad": 20.0,
      "producto": "Orkidea ampolla reparadora",
      "marca": "Orkidea",
      "presentacion": "20 u",
      "cantidad_escrita": "20 u",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Lumine cremer de peinar rulos x300 -4",
      "cantidad": 4.0,
      "producto": "Lumine cremer de peinar rulos",
      "marca": "Lumine",
      "presentacion": "x300",
      "cantidad_escrita": "x300",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Argenia tintura 4.0 -3",
      "cantidad": 3.0,
      "producto": "Argenia tintura",
      "marca": "Argenia",
      "presentacion": "4.0",
      "cantidad_escrita": "4.0",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Lumine sh nutricion 300 -6",
      "cantidad": 6.0,
      "producto": "Lumine sh nutricion",
      "marca": "Lumine",
      "presentacion": "300",
      "cantidad_escrita": "300",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Kapris sh matizador 300 x2",
      "cantidad": 2.0,
      "producto": "Kapris sh matizador",
      "marca": "Kapris",
      "presentacion": "300",
      "cantidad_escrita": "300",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "4 Belkar sh nutricion 300",
      "cantidad": 4.0,
      "producto": "4 Belkar sh nutricion",
      "marca": "Belkar",
      "presentacion": "300",
      "cantidad_escrita": "300",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "diez gel fijador kapris 500",
      "cantidad": 500.0,
      "producto": "diez gel fijador kapris",
      "marca": "Kapris",
      "presentacion": "500",
      "cantidad_escrita": "500",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    }
  ],
  "tachados": [
    "",
    "2 sh Keratina Nordika x900",
    "Kapris oxidante 20 vol x900 - (1)",
    "Kapris tinture 7.1 x3",
    "Media docena masc. argan Lumine 250",
    "Silkara protector termico (7)",
    "Media docena acond. argan Orkidea 300",
    "1 baño de crema de coco Trevia 1k",
    "Fiorela ox 30 vol 900 (2)",
    "Orkidea ampolla reparadora 20 u",
    "Lumine cremer de peinar rulos x300 -4",
    "Argenia tintura 4.0 -3",
    "Lumine sh nutricion 300 -6",
    "Kapris sh matizador 300 x2",
    "4 Belkar sh nutricion 300",
    "diez gel fijador kapris 500"
  ],
  "dudas": [
    "el 7 puede ser un 1"
  ]
}
```

</details>

<details><summary>JSON de <code>openai:gpt-6-luna</code></summary>

```json
{
  "legible": true,
  "tipo": "lista_pedido",
  "texto": "PEDIDO PARA NORMA\n2 sh keratina Nordika x900\nKapris oxidante 20 vol x900 - (1)\nKapris tinture 7.1 x3\nMedia docena masc. agen Lumine 250\nSilkara protecto térmico (7)\nmedia docena acond. argan Orkidea 300\n1 baño de crema de coco Trevia 1k\nFiorela ox 30 vol 900 (2)\nOrkidea ampolla reparadora 20 u\nLumine crema de peinar rulos x300 -4\nArgania tintura 4.0 -3\nLumine sh nutricion 300 -6\nKapris sh matizador 300 x2\n4 Belkor sh nutricion 300\ndiez gel fijador Kapris 500",
  "encabezado": {
    "cliente": "Norma",
    "fecha": null,
    "otros": []
  },
  "renglones": [
    {
      "texto": "2 sh keratina Nordika x900",
      "cantidad": 2.0,
      "producto": "sh keratina",
      "marca": "Nordika",
      "presentacion": "x900",
      "cantidad_escrita": "2",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Kapris oxidante 20 vol x900 - (1)",
      "cantidad": 1.0,
      "producto": "oxidante 20 vol",
      "marca": "Kapris",
      "presentacion": "x900",
      "cantidad_escrita": "(1)",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Kapris tinture 7.1 x3",
      "cantidad": 3.0,
      "producto": "tinture 7.1",
      "marca": "Kapris",
      "presentacion": null,
      "cantidad_escrita": "x3",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Media docena masc. agen Lumine 250",
      "cantidad": 6.0,
      "producto": "masc. agen",
      "marca": "Lumine",
      "presentacion": "250",
      "cantidad_escrita": "Media docena",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": "«agen» puede ser «argan»"
    },
    {
      "texto": "Silkara protecto térmico (7)",
      "cantidad": 7.0,
      "producto": "protecto térmico",
      "marca": "Silkara",
      "presentacion": null,
      "cantidad_escrita": "(7)",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "media docena acond. argan Orkidea 300",
      "cantidad": 6.0,
      "producto": "acond. argan",
      "marca": "Orkidea",
      "presentacion": "300",
      "cantidad_escrita": "media docena",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "1 baño de crema de coco Trevia 1k",
      "cantidad": 1.0,
      "producto": "baño de crema de coco",
      "marca": "Trevia",
      "presentacion": "1k",
      "cantidad_escrita": "1",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Fiorela ox 30 vol 900 (2)",
      "cantidad": 2.0,
      "producto": "ox 30 vol",
      "marca": "Fiorela",
      "presentacion": "900",
      "cantidad_escrita": "(2)",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Orkidea ampolla reparadora 20 u",
      "cantidad": 20.0,
      "producto": "ampolla reparadora",
      "marca": "Orkidea",
      "presentacion": null,
      "cantidad_escrita": "20 u",
      "unidad": "unidades",
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Lumine crema de peinar rulos x300 -4",
      "cantidad": 4.0,
      "producto": "crema de peinar rulos",
      "marca": "Lumine",
      "presentacion": "x300",
      "cantidad_escrita": "-4",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Argania tintura 4.0 -3",
      "cantidad": 3.0,
      "producto": "tintura 4.0",
      "marca": "Argania",
      "presentacion": null,
      "cantidad_escrita": "-3",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Lumine sh nutricion 300 -6",
      "cantidad": 6.0,
      "producto": "sh nutricion",
      "marca": "Lumine",
      "presentacion": "300",
      "cantidad_escrita": "-6",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Kapris sh matizador 300 x2",
      "cantidad": 2.0,
      "producto": "sh matizador",
      "marca": "Kapris",
      "presentacion": "300",
      "cantidad_escrita": "x2",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "4 Belkor sh nutricion 300",
      "cantidad": 4.0,
      "producto": "sh nutricion",
      "marca": "Belkor",
      "presentacion": "300",
      "cantidad_escrita": "4",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "diez gel fijador Kapris 500",
      "cantidad": 10.0,
      "producto": "gel fijador",
      "marca": "Kapris",
      "presentacion": "500",
      "cantidad_escrita": "diez",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    }
  ],
  "tachados": [],
  "dudas": []
}
```

</details>

<details><summary>JSON de <code>openai:gpt-6.1-terra</code></summary>

```json
{
  "legible": true,
  "tipo": "lista_pedido",
  "texto": "PEDIDO PARA NORMA\n2 sh keratina Nordika x900\nKapris oxidante 20 vol x900 - (1)\nKapris tintura 7.1 x3\nMedia docena masc. argan Lumine 250\nSilkara protector térmico (7)\nmedia docena acond. argan Orkidea 300\n1 baño de crema de coco Trevia 1k\nFiorela ox 30 vol 900 (2)\nOrkidea ampolla reparadora 20 u\nLumine crema de peinar rulos x300 - 4\nArgania tintura 4.0 -3\nLumine sh nutricion 300 - 6\nKapris sh matizador 300 x2\n4 Belkor sh nutrición 300\ndiez gel fijador Kapris 500",
  "encabezado": {
    "cliente": "Norma",
    "fecha": null,
    "otros": []
  },
  "renglones": [
    {
      "texto": "2 sh keratina Nordika x900",
      "cantidad": 2.0,
      "producto": "sh keratina",
      "marca": "Nordika",
      "presentacion": "x900",
      "cantidad_escrita": "2",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Kapris oxidante 20 vol x900 - (1)",
      "cantidad": 1.0,
      "producto": "oxidante 20 vol",
      "marca": "Kapris",
      "presentacion": "x900",
      "cantidad_escrita": "(1)",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Kapris tintura 7.1 x3",
      "cantidad": null,
      "producto": "tintura",
      "marca": "Kapris",
      "presentacion": null,
      "cantidad_escrita": null,
      "unidad": null,
      "variantes": [
        {
          "detalle": "",
          "tono": "7.1",
          "cantidad": 3.0,
          "duda": null
        }
      ],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Media docena masc. argan Lumine 250",
      "cantidad": 6.0,
      "producto": "masc. argan",
      "marca": "Lumine",
      "presentacion": "250",
      "cantidad_escrita": "Media docena",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Silkara protector térmico (7)",
      "cantidad": 7.0,
      "producto": "protector térmico",
      "marca": "Silkara",
      "presentacion": null,
      "cantidad_escrita": "(7)",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "media docena acond. argan Orkidea 300",
      "cantidad": 6.0,
      "producto": "acond. argan",
      "marca": "Orkidea",
      "presentacion": "300",
      "cantidad_escrita": "media docena",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "1 baño de crema de coco Trevia 1k",
      "cantidad": 1.0,
      "producto": "baño de crema de coco",
      "marca": "Trevia",
      "presentacion": "1k",
      "cantidad_escrita": "1",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Fiorela ox 30 vol 900 (2)",
      "cantidad": 2.0,
      "producto": "ox 30 vol",
      "marca": "Fiorela",
      "presentacion": "900",
      "cantidad_escrita": "(2)",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Orkidea ampolla reparadora 20 u",
      "cantidad": 20.0,
      "producto": "ampolla reparadora",
      "marca": "Orkidea",
      "presentacion": null,
      "cantidad_escrita": "20",
      "unidad": "unidades",
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Lumine crema de peinar rulos x300 - 4",
      "cantidad": 4.0,
      "producto": "crema de peinar rulos",
      "marca": "Lumine",
      "presentacion": "x300",
      "cantidad_escrita": "4",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Argania tintura 4.0 -3",
      "cantidad": null,
      "producto": "tintura",
      "marca": "Argania",
      "presentacion": null,
      "cantidad_escrita": null,
      "unidad": null,
      "variantes": [
        {
          "detalle": "",
          "tono": "4.0",
          "cantidad": 3.0,
          "duda": null
        }
      ],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Lumine sh nutricion 300 - 6",
      "cantidad": 6.0,
      "producto": "sh nutricion",
      "marca": "Lumine",
      "presentacion": "300",
      "cantidad_escrita": "6",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Kapris sh matizador 300 x2",
      "cantidad": 2.0,
      "producto": "sh matizador",
      "marca": "Kapris",
      "presentacion": "300",
      "cantidad_escrita": "x2",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "4 Belkor sh nutrición 300",
      "cantidad": 4.0,
      "producto": "sh nutrición",
      "marca": "Belkor",
      "presentacion": "300",
      "cantidad_escrita": "4",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "diez gel fijador Kapris 500",
      "cantidad": 10.0,
      "producto": "gel fijador",
      "marca": "Kapris",
      "presentacion": "500",
      "cantidad_escrita": "diez",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    }
  ],
  "tachados": [],
  "dudas": []
}
```

</details>

## p02-A

Lista L01, grupo desarrollo, luz natural, papel cuaderno rayado, 11 renglones esperados.

<img src="../../tests/fixtures/benchmark_manuscritos/fotos/p02-A.jpg" alt="Foto p02-A" width="360">

| Modelo | S (a) | S (b) | Omitidos | Errores graves | Sobrantes | Dudas | Segundos | Tokens entrada / salida | USD |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| huggingface:Qwen/Qwen3-VL-2B-Instruct | 0.28 | 0.63 | 2 | 2 | 4 | 8 | 115 | 3690 / 1678 | 0.0000 |
| openai:gpt-6-luna | 0.64 | 0.82 | 1 | 1 | 2 | 3 | 21 | 3621 / 2919 | 0.0018 |
| openai:gpt-6.1-terra | 0.75 | 0.95 | 0 | 0 | 1 | 2 | 36 | 3621 / 2033 | 0.0138 |

Lo que leyó cada modelo, en el nivel (b):

| # | Esperado | huggingface:Qwen/Qwen3-VL-2B-Instruct | openai:gpt-6-luna | openai:gpt-6.1-terra |
| --- | --- | --- | --- | --- |
| 1 | 2 sh keratina Nordika x900 | duda: 2 sh Keratina Nordika x 900 | bien: 2 sh Keratina Nordika x 900 | bien: 2 sh keratina Nordika x 900 |
| 2 | Kapris oxidante 20 vol x900 — (1) | duda: Kapris oxidante 20 mol x 900-(9) | bien: Kapris oxidante 20 vol x900-(1) | duda: Kapris oxidante 20 vol x 900 - (4) |
| 4 | media docena masc argan Lumine 250 | omitido | omitido | bien: media docena masc argan Lumine 250 |
| 6 | una masc keratina Belkor 1 kg | bien: una mas keratina Belkor 1 kg | bien: una máscara keratina Belkor 1kg | bien: una masc keratina Belkor 1 kg |
| 7 | Silkara sh argan x900 — 2 | omitido | bien: Silkana sh argan x900 - 2 | bien: Silkara sh argan x 900 - 2 |
| 10 | Belkor sh color 5L — 3 | duda: Belkor sh color sh -3 | duda: Belkor sh color sh -3 | duda: Belkor sh color Sh - 3 |
| 11 | Trevia ampolla reparadora x15 — 2 cajas | duda: Trevia Ampollo reparador x15 -> 2 cofos | bien: Trevia ampolla reparadora x15 -> 2 cajas | bien: Trevia Ampolla reparadora x15 - 2 cajas |
| 12 | Argania tintura 4.0 — 3 | duda: Arganiva tintura 4.0 -3 | duda: Argania tintura 4.0 - 3 | bien: tintura 4.0 x3 |
| 13 | 2 Belkor crema de peinar rulos | duda: 2 Belkor crema de plinas rulos | bien: 2 Belkor crema de peinar rulos | bien: 2 Belkor crema de peinar rulos |
| 14 | Kapris coloración 6.1 con oxidante — 1 | duda: Kapris oloracion 6.7 con oxidante -7 | duda: Kapris coloración 6.1 con oxidante -1 | bien: coloración con oxidante 6.1 x1 |
| 15 | 3 cajas ampolla reparadora Kapris | duda: 3 cofos reparadon kapris | bien: 3 cajas reparadoras Kapris | bien: 3 cajas reparadora Kapris |
|  | **sobra** | Pedidos para Nemes; medio locoso mare argos fumino 250; silken protector termico; Belkor sh origen x 900 -2 | máscara ... max argan ... 250; Silkera protector térmico | Silkara protector térmico |

<details><summary>JSON de <code>huggingface:Qwen/Qwen3-VL-2B-Instruct</code></summary>

```json
{
  "legible": true,
  "tipo": "lista_pedido",
  "texto": "Pedidos para Nemes\n- 2 sh Keratina Nordika x 900\n- Kapris oxidante 20 mol x 900-(9)\n- medio locoso mare argos fumino 250\n- silken protector termico\n- una mas keratina Belkor 1 kg\n- Belkor sh origen x 900 -2\n- Belkor sh color sh -3\n- Trevia Ampollo reparador x15 -> 2 cofos\n- Arganiva tintura 4.0 -3\n- 2 Belkor crema de plinas rulos\n- Kapris oloracion 6.7 con oxidante -7\n- 3 cofos reparadon kapris",
  "encabezado": null,
  "renglones": [
    {
      "texto": "Pedidos para Nemes",
      "cantidad": null,
      "producto": null,
      "marca": null,
      "presentacion": null,
      "cantidad_escrita": null,
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "2 sh Keratina Nordika x 900",
      "cantidad": 2.0,
      "producto": "Keratina Nordika",
      "marca": "Nordika",
      "presentacion": "x 900",
      "cantidad_escrita": "x 900",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Kapris oxidante 20 mol x 900-(9)",
      "cantidad": 20.0,
      "producto": "Kapris oxidante",
      "marca": "Kapris",
      "presentacion": "20 mol x 900-(9)",
      "cantidad_escrita": "20 mol x 900-(9)",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "medio locoso mare argos fumino 250",
      "cantidad": null,
      "producto": "medio locoso mare argos fumino",
      "marca": null,
      "presentacion": "250",
      "cantidad_escrita": "250",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "silken protector termico",
      "cantidad": null,
      "producto": "silken protector termico",
      "marca": null,
      "presentacion": null,
      "cantidad_escrita": null,
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "una mas keratina Belkor 1 kg",
      "cantidad": 1.0,
      "producto": "keratina Belkor",
      "marca": "Belkor",
      "presentacion": "1 kg",
      "cantidad_escrita": "1 kg",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Belkor sh origen x 900 -2",
      "cantidad": 2.0,
      "producto": "Belkor sh origen",
      "marca": "Belkor",
      "presentacion": "x 900",
      "cantidad_escrita": "x 900",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Belkor sh color sh -3",
      "cantidad": 3.0,
      "producto": "Belkor sh color",
      "marca": "Belkor",
      "presentacion": "sh",
      "cantidad_escrita": "sh",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Trevia Ampollo reparador x15 -> 2 cofos",
      "cantidad": 2.0,
      "producto": "Trevia Ampollo reparador",
      "marca": "Trevia",
      "presentacion": "x15 -> 2 cofos",
      "cantidad_escrita": "x15 -> 2 cofos",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Arganiva tintura 4.0 -3",
      "cantidad": 3.0,
      "producto": "Arganiva tintura",
      "marca": "Arganiva",
      "presentacion": "4.0",
      "cantidad_escrita": "4.0",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "2 Belkor crema de plinas rulos",
      "cantidad": 2.0,
      "producto": "Belkor crema de plinas rulos",
      "marca": "Belkor",
      "presentacion": "crema de plinas rulos",
      "cantidad_escrita": "crema de plinas rulos",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Kapris oloracion 6.7 con oxidante -7",
      "cantidad": 7.0,
      "producto": "Kapris oloracion",
      "marca": "Kapris",
      "presentacion": "6.7 con oxidante",
      "cantidad_escrita": "6.7 con oxidante",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "3 cofos reparadon kapris",
      "cantidad": 3.0,
      "producto": "cofos reparadon kapris",
      "marca": "kapris",
      "presentacion": "reparadon kapris",
      "cantidad_escrita": "reparadon kapris",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    }
  ],
  "tachados": [
    "2 sh Keratina Nordika x 900",
    "Kapris oxidante 20 mol x 900-(9)",
    "medio locoso mare argos fumino 250",
    "silken protector termico",
    "una mas keratina Belkor 1 kg",
    "Belkor sh origen x 900 -2",
    "Belkor sh color sh -3",
    "Trevia Ampollo reparador x15 -> 2 cofos",
    "Arganiva tintura 4.0 -3",
    "2 Belkor crema de plinas rulos",
    "Kapris oloracion 6.7 con oxidante -7",
    "3 cofos reparadon kapris"
  ],
  "dudas": [
    "el 7 puede ser un 1"
  ]
}
```

</details>

<details><summary>JSON de <code>openai:gpt-6-luna</code></summary>

```json
{
  "legible": true,
  "tipo": "lista_pedido",
  "texto": "Pedido para Norma\n- 2 sh Keratina Nordika x 900\n- Kapris oxidante 20 vol x900-(1)\n- máscara ... max argan ... 250\n- Silkera protector térmico\n- una máscara [tachada] keratina Belkor 1kg\n- Silkana sh argan x900 - 2\n- Belkor sh color sh -3\n- Trevia ampolla reparadora x15 -> 2 cajas\n- Argania tintura 4.0 - 3\n- 2 Belkor crema de peinar rulos\n- Kapris coloración 6.1 con oxidante -1\n- 3 cajas reparadoras Kapris",
  "encabezado": {
    "cliente": "Norma",
    "fecha": null,
    "otros": []
  },
  "renglones": [
    {
      "texto": "2 sh Keratina Nordika x 900",
      "cantidad": 2.0,
      "producto": "sh Keratina",
      "marca": "Nordika",
      "presentacion": "x 900",
      "cantidad_escrita": "2",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Kapris oxidante 20 vol x900-(1)",
      "cantidad": 1.0,
      "producto": "oxidante 20 vol",
      "marca": "Kapris",
      "presentacion": "x900",
      "cantidad_escrita": "(1)",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "máscara ... max argan ... 250",
      "cantidad": null,
      "producto": "máscara ... max argan",
      "marca": null,
      "presentacion": "250",
      "cantidad_escrita": null,
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": "La palabra después de «máscara» no se distingue con seguridad."
    },
    {
      "texto": "Silkera protector térmico",
      "cantidad": null,
      "producto": "protector térmico",
      "marca": "Silkera",
      "presentacion": null,
      "cantidad_escrita": null,
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "una máscara [tachada] keratina Belkor 1kg",
      "cantidad": 1.0,
      "producto": "keratina",
      "marca": "Belkor",
      "presentacion": "1kg",
      "cantidad_escrita": "una",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Silkana sh argan x900 - 2",
      "cantidad": 2.0,
      "producto": "sh argan",
      "marca": "Silkana",
      "presentacion": "x900",
      "cantidad_escrita": "2",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Belkor sh color sh -3",
      "cantidad": 3.0,
      "producto": "sh color sh",
      "marca": "Belkor",
      "presentacion": null,
      "cantidad_escrita": "3",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Trevia ampolla reparadora x15 -> 2 cajas",
      "cantidad": 2.0,
      "producto": "ampolla reparadora",
      "marca": "Trevia",
      "presentacion": "x15",
      "cantidad_escrita": "2",
      "unidad": "cajas",
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Argania tintura 4.0 - 3",
      "cantidad": 3.0,
      "producto": "tintura 4.0",
      "marca": "Argania",
      "presentacion": null,
      "cantidad_escrita": "3",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "2 Belkor crema de peinar rulos",
      "cantidad": 2.0,
      "producto": "crema de peinar rulos",
      "marca": "Belkor",
      "presentacion": null,
      "cantidad_escrita": "2",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Kapris coloración 6.1 con oxidante -1",
      "cantidad": 1.0,
      "producto": "coloración 6.1 con oxidante",
      "marca": "Kapris",
      "presentacion": null,
      "cantidad_escrita": "1",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "3 cajas reparadoras Kapris",
      "cantidad": 3.0,
      "producto": "reparadoras",
      "marca": "Kapris",
      "presentacion": null,
      "cantidad_escrita": "3",
      "unidad": "cajas",
      "variantes": [],
      "sigue_a": null,
      "duda": null
    }
  ],
  "tachados": [],
  "dudas": []
}
```

</details>

<details><summary>JSON de <code>openai:gpt-6.1-terra</code></summary>

```json
{
  "legible": true,
  "tipo": "lista_pedido",
  "texto": "Pedido para Norma\n- 2 sh keratina Nordika x 900\n- Kapris oxidante 20 vol x 900 - (4)\n- media docena masc argan Lumine 250\n- Silkara protector térmico\n- una masc keratina Belkor 1 kg\n- Silkara sh argan x 900 - 2\n- Belkor sh color Sh - 3\n- Trevia Ampolla reparadora x15 - 2 cajas\n- Argania tintura 4.0 - 3\n- 2 Belkor crema de peinar rulos\n- Kapris coloración 6.1 con oxidante - 1\n- 3 cajas reparadora Kapris",
  "encabezado": {
    "cliente": "Norma",
    "fecha": null,
    "otros": []
  },
  "renglones": [
    {
      "texto": "2 sh keratina Nordika x 900",
      "cantidad": 2.0,
      "producto": "sh keratina",
      "marca": "Nordika",
      "presentacion": "x 900",
      "cantidad_escrita": "2",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Kapris oxidante 20 vol x 900 - (4)",
      "cantidad": 4.0,
      "producto": "oxidante 20 vol",
      "marca": "Kapris",
      "presentacion": "x 900",
      "cantidad_escrita": "(4)",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": "El 4 puede ser un 1."
    },
    {
      "texto": "media docena masc argan Lumine 250",
      "cantidad": 6.0,
      "producto": "masc argan",
      "marca": "Lumine",
      "presentacion": "250",
      "cantidad_escrita": "media docena",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Silkara protector térmico",
      "cantidad": null,
      "producto": "protector térmico",
      "marca": "Silkara",
      "presentacion": null,
      "cantidad_escrita": null,
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "una masc keratina Belkor 1 kg",
      "cantidad": 1.0,
      "producto": "masc keratina",
      "marca": "Belkor",
      "presentacion": "1 kg",
      "cantidad_escrita": "una",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Silkara sh argan x 900 - 2",
      "cantidad": 2.0,
      "producto": "sh argan",
      "marca": "Silkara",
      "presentacion": "x 900",
      "cantidad_escrita": "2",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Belkor sh color Sh - 3",
      "cantidad": 3.0,
      "producto": "sh color Sh",
      "marca": "Belkor",
      "presentacion": null,
      "cantidad_escrita": "3",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Trevia Ampolla reparadora x15 - 2 cajas",
      "cantidad": 2.0,
      "producto": "Ampolla reparadora",
      "marca": "Trevia",
      "presentacion": "x15",
      "cantidad_escrita": "2",
      "unidad": "cajas",
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Argania tintura 4.0 - 3",
      "cantidad": null,
      "producto": "tintura",
      "marca": "Argania",
      "presentacion": null,
      "cantidad_escrita": "3",
      "unidad": null,
      "variantes": [
        {
          "detalle": "",
          "tono": "4.0",
          "cantidad": 3.0,
          "duda": null
        }
      ],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "2 Belkor crema de peinar rulos",
      "cantidad": 2.0,
      "producto": "crema de peinar rulos",
      "marca": "Belkor",
      "presentacion": null,
      "cantidad_escrita": "2",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Kapris coloración 6.1 con oxidante - 1",
      "cantidad": null,
      "producto": "coloración con oxidante",
      "marca": "Kapris",
      "presentacion": null,
      "cantidad_escrita": "1",
      "unidad": null,
      "variantes": [
        {
          "detalle": "",
          "tono": "6.1",
          "cantidad": 1.0,
          "duda": null
        }
      ],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "3 cajas reparadora Kapris",
      "cantidad": 3.0,
      "producto": "reparadora",
      "marca": "Kapris",
      "presentacion": null,
      "cantidad_escrita": "3",
      "unidad": "cajas",
      "variantes": [],
      "sigue_a": null,
      "duda": null
    }
  ],
  "tachados": [],
  "dudas": []
}
```

</details>

## p06-A

Lista L03, grupo desarrollo, luz artificial, papel cuaderno rayado, 15 renglones esperados.

<img src="../../tests/fixtures/benchmark_manuscritos/fotos/p06-A.jpg" alt="Foto p06-A" width="360">

| Modelo | S (a) | S (b) | Omitidos | Errores graves | Sobrantes | Dudas | Segundos | Tokens entrada / salida | USD |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| huggingface:Qwen/Qwen3-VL-2B-Instruct | 0.08 | 0.26 | 9 | 10 | 9 | 5 | 125 | 3790 / 1809 | 0.0000 |
| openai:gpt-6-luna | 0.55 | 0.55 | 4 | 6 | 3 | 6 | 36 | 3681 / 4913 | 0.0028 |
| openai:gpt-6.1-terra | 0.80 | 0.89 | 1 | 1 | 0 | 3 | 40 | 3681 / 2451 | 0.0159 |

Lo que leyó cada modelo, en el nivel (b):

| # | Esperado | huggingface:Qwen/Qwen3-VL-2B-Instruct | openai:gpt-6-luna | openai:gpt-6.1-terra |
| --- | --- | --- | --- | --- |
| 1 | 2 sh keratina Nordika x900 | omitido | omitido | omitido |
| 2 | Kapris oxidante 20 vol x900 — (1) | duda: Kapri's oxidato 20 vol x 900 (1) | bien: Kapris oxidante 20 vol x 900 (1) | bien: Kapris oxidante 20 vol x 900 (1) |
| 3 | Kapris tintura 7.1 x3 | duda: Kapri tintura 7.1+3 | duda: Tintura 7.1 x3 | duda: tintura 7.1 x3 |
| 4 | media docena masc argan Lumine 250 | omitido | duda: Media crema ... argan Lumine 250 | bien: Media Docena masc argan Lumine 250 |
| 5 | Silkara protector térmico (7) | duda: Silkara Protector Termico (2) | mal (cantidad 3): Silkara protector termico (3) | duda: Silkara protector Termico (3) |
| 6 | 3 Lumine acond keratina 300 | omitido | omitido | bien: 3 Lumine acond Keratina 300 |
| 7 | Belkor ampolla reparadora 12 u | omitido | bien: Belkor ampolla reparador 12 c/u | bien: Belkor ampolla reparadora 12 U |
| 8 | Kapris ox 10 vol x90 — doce | mal (cantidad 1): Kapris 10 vol x 90 - doce. | bien: Kapris ox 10 Vol 90 - doce. | bien: Kapris ox 10 vol x 90 - doce |
| 9 | Silkara acond keratina 900 (2) | omitido | omitido | bien: Silka acond Keratina 900 - (2) |
| 10 | 2 acond keratina Nordika 900 | omitido | duda: 1 litro acond Keratina 900 - (2) | bien: 2 acond Keratina Nordika 900 |
| 11 | Nordika masc argan 250 (6) | duda: Nordika more organ 250b) | duda: Nordika ... argan 250 (6) | bien: Nordika masc argan 250 (6) |
| 12 | media docena acond argan Orkidea 300 | omitido | duda: Media crema acond... argan (Orkidea) 300 | bien: Media docena acond argan Orkidea 300 |
| 13 | Fiorela coloración 8.1 x 4 | duda: Fiorella colonizion 8.1 x 4 | duda: Coloración 8.1 x4 | duda: coloracion 8.1 x4 |
| 14 | Orkidea ampolla reparadora 20 u | omitido | mal (cantidad 2): Orkidea ampolla reparador 2 c/u | bien: Orkidea ampolla reparadora 20 U |
| 15 | Belkor decol sachet — 10 | omitido | omitido | bien: Belkor decol sachet - 10 |
|  | **sobra** | Podio para Abra.; Meda Domo cross argan Junina 250; 3 Lumine second Karatino 300; Belkor ampolla repodoro 120; Silka second Karatino 900 - (2); Zandor Karatino Nordika 900; Medidocin secondo organ Orkidea 300; Orkidea ampolla repodoro 20 U; Belkor decol Rochet - 70 | 3 Lumbre acond Keratina 700; Acond Keratina Nordika 700; Belkor decal sachet - 70 | - |

<details><summary>JSON de <code>huggingface:Qwen/Qwen3-VL-2B-Instruct</code></summary>

```json
{
  "legible": true,
  "tipo": "lista_pedido",
  "texto": "Soldati\nCONECTA\nFECHA: //\nPodio para Abra.\n- Kapri's oxidato 20 vol x 900 (1)\n- Kapri tintura 7.1+3\n- Meda Domo cross argan Junina 250\n- Silkara Protector Termico (2)\n- 3 Lumine second Karatino 300\n- Belkor ampolla repodoro 120\n- Kapris 10 vol x 90 - doce.\n- Silka second Karatino 900 - (2)\n- Zandor Karatino Nordika 900\n- Nordika more organ 250b)\n- Medidocin secondo organ Orkidea 300\n- Fiorella colonizion 8.1 x 4\n- Orkidea ampolla repodoro 20 U\n- Belkor decol Rochet - 70",
  "encabezado": {
    "cliente": null,
    "fecha": null,
    "otros": [
      "hoja 1"
    ]
  },
  "renglones": [
    {
      "texto": "Podio para Abra.",
      "cantidad": null,
      "producto": null,
      "marca": null,
      "presentacion": null,
      "cantidad_escrita": "(1)",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Kapri's oxidato 20 vol x 900 (1)",
      "cantidad": 1.0,
      "producto": "Kapri's oxidato",
      "marca": "Kapri",
      "presentacion": "vol x 900",
      "cantidad_escrita": "20 vol x 900 (1)",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Kapri tintura 7.1+3",
      "cantidad": 3.0,
      "producto": "Kapri tintura",
      "marca": "Kapri",
      "presentacion": "7.1+3",
      "cantidad_escrita": "7.1+3",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Meda Domo cross argan Junina 250",
      "cantidad": 1.0,
      "producto": "Meda Domo cross argan Junina",
      "marca": "Meda",
      "presentacion": "250",
      "cantidad_escrita": "250",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Silkara Protector Termico (2)",
      "cantidad": 2.0,
      "producto": "Silkara Protector Termico",
      "marca": "Silkara",
      "presentacion": "(2)",
      "cantidad_escrita": "(2)",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "3 Lumine second Karatino 300",
      "cantidad": 3.0,
      "producto": "Lumine second Karatino",
      "marca": "Lumine",
      "presentacion": "300",
      "cantidad_escrita": "300",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Belkor ampolla repodoro 120",
      "cantidad": 1.0,
      "producto": "Belkor ampolla repodoro",
      "marca": "Belkor",
      "presentacion": "120",
      "cantidad_escrita": "120",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Kapris 10 vol x 90 - doce.",
      "cantidad": 1.0,
      "producto": "Kapris",
      "marca": "Kapris",
      "presentacion": "10 vol x 90",
      "cantidad_escrita": "10 vol x 90 - doce.",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Silka second Karatino 900 - (2)",
      "cantidad": 2.0,
      "producto": "Silka second Karatino",
      "marca": "Silka",
      "presentacion": "900",
      "cantidad_escrita": "900 - (2)",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Zandor Karatino Nordika 900",
      "cantidad": 1.0,
      "producto": "Zandor Karatino Nordika",
      "marca": "Zandor",
      "presentacion": "900",
      "cantidad_escrita": "900",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Nordika more organ 250b)",
      "cantidad": 1.0,
      "producto": "Nordika more organ",
      "marca": "Nordika",
      "presentacion": "250b)",
      "cantidad_escrita": "250b)",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Medidocin secondo organ Orkidea 300",
      "cantidad": 1.0,
      "producto": "Medidocin secondo organ Orkidea",
      "marca": "Medidocin",
      "presentacion": "300",
      "cantidad_escrita": "300",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Fiorella colonizion 8.1 x 4",
      "cantidad": 1.0,
      "producto": "Fiorella colonizion",
      "marca": "Fiorella",
      "presentacion": "8.1 x 4",
      "cantidad_escrita": "8.1 x 4",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Orkidea ampolla repodoro 20 U",
      "cantidad": 1.0,
      "producto": "Orkidea ampolla repodoro",
      "marca": "Orkidea",
      "presentacion": "20 U",
      "cantidad_escrita": "20 U",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Belkor decol Rochet - 70",
      "cantidad": 1.0,
      "producto": "Belkor decol Rochet",
      "marca": "Belkor",
      "presentacion": "- 70",
      "cantidad_escrita": "- 70",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    }
  ],
  "tachados": [
    "Podio para Abra."
  ],
  "dudas": [
    "el 7 puede ser un 1"
  ]
}
```

</details>

<details><summary>JSON de <code>openai:gpt-6-luna</code></summary>

```json
{
  "legible": true,
  "tipo": "lista_pedido",
  "texto": "SOLDATI\nCONECTA\nFECHA: / /\nPedido para Norma.\n- Kapris oxidante 20 vol x 900 (1)\n- Kapris Tintura 7.1 x3\n- Media crema ... argan Lumine 250\n- Silk... protector termico (3)\n- 3 Lumbre acond Keratina 700\n- Belkor ampolla [tachado] reparador 12 c/u\n- Kapris ox 10 Vol 90 - doce.\n- 1 litro acond Keratina 900 - (2)\n- Acond Keratina Nordika 700\n- Nordika ... argan 250 (6)\n- Media crema acond... argan (Orkidea) 300\n- Fiorela Coloración 8.1 x4\n- Orkidea ampolla reparador 2 c/u\n- Belkor decal sachet - 70",
  "encabezado": {
    "cliente": "Norma",
    "fecha": null,
    "otros": []
  },
  "renglones": [
    {
      "texto": "Kapris oxidante 20 vol x 900 (1)",
      "cantidad": 1.0,
      "producto": "oxidante",
      "marca": "Kapris",
      "presentacion": "20 vol x 900",
      "cantidad_escrita": "(1)",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Kapris Tintura 7.1 x3",
      "cantidad": null,
      "producto": "Tintura",
      "marca": "Kapris",
      "presentacion": null,
      "cantidad_escrita": null,
      "unidad": null,
      "variantes": [
        {
          "detalle": "",
          "tono": "7.1",
          "cantidad": 3.0,
          "duda": null
        }
      ],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Media crema ... argan Lumine 250",
      "cantidad": null,
      "producto": "Media crema ... argan",
      "marca": "Lumine",
      "presentacion": "250",
      "cantidad_escrita": null,
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": "La palabra después de «crema» no se distingue; podría cambiar el producto."
    },
    {
      "texto": "Silkara protector termico (3)",
      "cantidad": 3.0,
      "producto": "protector termico",
      "marca": "Silkara",
      "presentacion": null,
      "cantidad_escrita": "(3)",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "3 Lumbre acond Keratina 700",
      "cantidad": 3.0,
      "producto": "Lumbre acond Keratina",
      "marca": null,
      "presentacion": "700",
      "cantidad_escrita": "3",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": "La palabra después de «3» podría leerse «Lumbre»; no se distingue con seguridad."
    },
    {
      "texto": "Belkor ampolla [tachado] reparador 12 c/u",
      "cantidad": 12.0,
      "producto": "ampolla reparador",
      "marca": "Belkor",
      "presentacion": null,
      "cantidad_escrita": "12",
      "unidad": "cada_uno",
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Kapris ox 10 Vol 90 - doce.",
      "cantidad": 12.0,
      "producto": "ox",
      "marca": "Kapris",
      "presentacion": "10 Vol 90",
      "cantidad_escrita": "doce",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "1 litro acond Keratina 900 - (2)",
      "cantidad": 2.0,
      "producto": "acond Keratina",
      "marca": null,
      "presentacion": "1 litro, 900",
      "cantidad_escrita": "(2)",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Acond Keratina Nordika 700",
      "cantidad": null,
      "producto": "Acond Keratina",
      "marca": "Nordika",
      "presentacion": "700",
      "cantidad_escrita": null,
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Nordika ... argan 250 (6)",
      "cantidad": 6.0,
      "producto": "... argan",
      "marca": "Nordika",
      "presentacion": "250",
      "cantidad_escrita": "(6)",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": "La palabra antes de «argan» no se distingue; podría cambiar el producto."
    },
    {
      "texto": "Media crema acond... argan (Orkidea) 300",
      "cantidad": null,
      "producto": "Media crema acond... argan",
      "marca": "Orkidea",
      "presentacion": "300",
      "cantidad_escrita": null,
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": "La palabra después de «acond» no se distingue; podría cambiar el producto."
    },
    {
      "texto": "Fiorela Coloración 8.1 x4",
      "cantidad": null,
      "producto": "Coloración",
      "marca": "Fiorela",
      "presentacion": null,
      "cantidad_escrita": null,
      "unidad": null,
      "variantes": [
        {
          "detalle": "",
          "tono": "8.1",
          "cantidad": 4.0,
          "duda": null
        }
      ],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Orkidea ampolla reparador 2 c/u",
      "cantidad": 2.0,
      "producto": "ampolla reparador",
      "marca": "Orkidea",
      "presentacion": null,
      "cantidad_escrita": "2",
      "unidad": "cada_uno",
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Belkor decal sachet - 70",
      "cantidad": null,
      "producto": "decal sachet",
      "marca": "Belkor",
      "presentacion": "70",
      "cantidad_escrita": null,
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": "El «70» final podría ser una cantidad o una presentación."
    }
  ],
  "tachados": [],
  "dudas": []
}
```

</details>

<details><summary>JSON de <code>openai:gpt-6.1-terra</code></summary>

```json
{
  "legible": true,
  "tipo": "lista_pedido",
  "texto": "SOLDATI\nCONECTA\nFECHA: / /\nPedido para Norma.\n- Kapris oxidante 20 vol x 900 (1)\n- Kapris tintura 7.1 x 3\n- Media Docena masc argan Lumine 250\n- Silkara protector Termico (3)\n- 3 Lumine acond Keratina 300\n- Belkor ampolla reparadora 12 U\n- Kapris ox 10 vol x 90 - doce.\n- Silka acond Keratina 900 - (2)\n- 2 acond Keratina Nordika 900\n- Nordika masc argan 250 (6)\n- Media docena acond argan Orkidea 300\n- Fiorela coloracion 8.1 x 4\n- Orkidea ampolla reparadora 20 U\n- Belkor decol sachet - 10",
  "encabezado": {
    "cliente": "Norma",
    "fecha": null,
    "otros": []
  },
  "renglones": [
    {
      "texto": "Kapris oxidante 20 vol x 900 (1)",
      "cantidad": 1.0,
      "producto": "oxidante 20 vol",
      "marca": "Kapris",
      "presentacion": "x 900",
      "cantidad_escrita": "(1)",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Kapris tintura 7.1 x 3",
      "cantidad": null,
      "producto": "tintura",
      "marca": "Kapris",
      "presentacion": null,
      "cantidad_escrita": null,
      "unidad": null,
      "variantes": [
        {
          "detalle": "",
          "tono": "7.1",
          "cantidad": 3.0,
          "duda": null
        }
      ],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Media Docena masc argan Lumine 250",
      "cantidad": 6.0,
      "producto": "masc argan",
      "marca": "Lumine",
      "presentacion": "250",
      "cantidad_escrita": "Media Docena",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Silkara protector Termico (3)",
      "cantidad": 3.0,
      "producto": "protector Termico",
      "marca": "Silkara",
      "presentacion": null,
      "cantidad_escrita": "(3)",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": "El 3 puede ser un 7."
    },
    {
      "texto": "3 Lumine acond Keratina 300",
      "cantidad": 3.0,
      "producto": "acond Keratina",
      "marca": "Lumine",
      "presentacion": "300",
      "cantidad_escrita": "3",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Belkor ampolla reparadora 12 U",
      "cantidad": 12.0,
      "producto": "ampolla reparadora",
      "marca": "Belkor",
      "presentacion": null,
      "cantidad_escrita": "12 U",
      "unidad": "unidades",
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Kapris ox 10 vol x 90 - doce",
      "cantidad": 12.0,
      "producto": "ox 10 vol",
      "marca": "Kapris",
      "presentacion": "x 90",
      "cantidad_escrita": "doce",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Silka acond Keratina 900 - (2)",
      "cantidad": 2.0,
      "producto": "acond Keratina",
      "marca": "Silka",
      "presentacion": "900",
      "cantidad_escrita": "(2)",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "2 acond Keratina Nordika 900",
      "cantidad": 2.0,
      "producto": "acond Keratina",
      "marca": "Nordika",
      "presentacion": "900",
      "cantidad_escrita": "2",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Nordika masc argan 250 (6)",
      "cantidad": 6.0,
      "producto": "masc argan",
      "marca": "Nordika",
      "presentacion": "250",
      "cantidad_escrita": "(6)",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Media docena acond argan Orkidea 300",
      "cantidad": 6.0,
      "producto": "acond argan",
      "marca": "Orkidea",
      "presentacion": "300",
      "cantidad_escrita": "Media docena",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Fiorela coloracion 8.1 x 4",
      "cantidad": null,
      "producto": "coloracion",
      "marca": "Fiorela",
      "presentacion": null,
      "cantidad_escrita": null,
      "unidad": null,
      "variantes": [
        {
          "detalle": "",
          "tono": "8.1",
          "cantidad": 4.0,
          "duda": null
        }
      ],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Orkidea ampolla reparadora 20 U",
      "cantidad": 20.0,
      "producto": "ampolla reparadora",
      "marca": "Orkidea",
      "presentacion": null,
      "cantidad_escrita": "20 U",
      "unidad": "unidades",
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Belkor decol sachet - 10",
      "cantidad": 10.0,
      "producto": "decol sachet",
      "marca": "Belkor",
      "presentacion": null,
      "cantidad_escrita": "10",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    }
  ],
  "tachados": [],
  "dudas": []
}
```

</details>
