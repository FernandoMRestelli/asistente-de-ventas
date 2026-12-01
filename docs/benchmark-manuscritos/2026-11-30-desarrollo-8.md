# Registro de la corrida 2026-11-30-desarrollo-8

Huella del prompt: 268e151f. Modelos: `huggingface:Qwen/Qwen3-VL-2B-Instruct`, `huggingface:Qwen/Qwen3.5-4B`, `mlx:mlx-community/Qwen3.5-9B-4bit`, `openai:gpt-6-luna`, `openai:gpt-6.1-terra`.

## Por modelo

| Modelo | Grupo | Fotos | S (a) | S (b) | Errores graves (b) | Segundos p50 | Tokens entrada / salida | USD |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| huggingface:Qwen/Qwen3-VL-2B-Instruct | desarrollo | 8 | 0.352 | 0.557 | 31.0 % | 96.2 | 32120 / 14678 | 0.0000 |
| huggingface:Qwen/Qwen3.5-4B | desarrollo | 8 | 0.305 | 0.476 | 47.4 % | 163.44 | 30984 / 10970 | 0.0000 |
| mlx:mlx-community/Qwen3.5-9B-4bit | desarrollo | 8 | 0.391 | 0.459 | 48.3 % | 97.1 | 30984 / 13285 | 0.0000 |
| openai:gpt-6-luna | desarrollo | 8 | 0.698 | 0.798 | 15.5 % | 23.45 | 31908 / 28311 | 0.0173 |
| openai:gpt-6.1-terra | desarrollo | 8 | 0.915 | 0.957 | 1.7 % | 29.46 | 31908 / 16950 | 0.1167 |

## p01-A

Lista L13, grupo desarrollo, luz natural, papel hoja lisa, 15 renglones esperados.

<img src="../../tests/fixtures/benchmark_manuscritos/fotos/p01-A.jpg" alt="Foto p01-A" width="360">

| Modelo | S (a) | S (b) | Omitidos | Errores graves | Sobrantes | Dudas | Segundos | Tokens entrada / salida | USD |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| huggingface:Qwen/Qwen3-VL-2B-Instruct | 0.77 | 0.81 | 1 | 1 | 2 | 8 | 115 | 3990 / 2077 | 0.0000 |
| huggingface:Qwen/Qwen3.5-4B | 0.00 | 0.00 | 15 | 15 | 0 | 0 | 272 | 3848 / 1589 | 0.0000 |
| mlx:mlx-community/Qwen3.5-9B-4bit | 0.96 | 0.92 | 0 | 1 | 0 | 3 | 178 | 3848 / 1979 | 0.0000 |
| openai:gpt-6-luna | 0.80 | 0.97 | 0 | 0 | 0 | 2 | 27 | 3981 / 4096 | 0.0024 |
| openai:gpt-6.1-terra | 0.88 | 0.99 | 0 | 0 | 0 | 1 | 31 | 3981 / 2259 | 0.0153 |

Lo que leyó cada modelo, en el nivel (b):

| # | Esperado | huggingface:Qwen/Qwen3-VL-2B-Instruct | huggingface:Qwen/Qwen3.5-4B | mlx:mlx-community/Qwen3.5-9B-4bit | openai:gpt-6-luna | openai:gpt-6.1-terra |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 2 sh keratina Nordika x900 | duda: 2 sh Keratina Nordika x900 | omitido | bien: 2 sh Keratina Nordika x900 | bien: 2 sh keratina Nordika x900 | bien: 2 sh keretina Nordika x900 |
| 2 | Kapris oxidante 20 vol x900 — (1) | bien: Kapris oxidante 20 vol x900 - (1) | omitido | bien: Kapris oxidante 20 vol x900 - (1) | bien: Kapris oxidante 20 vol x900 - (1) | bien: Kapris oxidante 20 vol x900 - (1) |
| 3 | Kapris tintura 7.1 x3 | omitido | omitido | duda: tintura 7.1 tintura 7.1 x3 | duda: tintura 7.1 x3 | duda: tintura 7.1 x3 |
| 4 | media docena masc argan Lumine 250 | duda: Media docena masc. argan Lumine 250 | omitido | bien: Media docena masc. argan Lumine 250 | duda: Media docena masc. 7 gen Lumine 250 | bien: Media docena masc. argan Lumine 250 |
| 5 | Silkara protector térmico (7) | duda: Silkara protector termico (7) | omitido | mal (cantidad 1): Silkara protector térmico (7) | bien: Silkara protecto térmico (7) | bien: Silkara protector térmico (7) |
| 6 | media docena acond argan Orkidea 300 | duda: Media docena acond. argan Orkidea 300 | omitido | bien: media docena acond. argan Orkidea 300 | bien: media docena acond. argan Orkidea 300 | bien: media docena acond. argan Orkidea 300 |
| 7 | 1 baño de crema coco Trevia 1k | bien: 1 baño de crema de coco Trevia 1k | omitido | bien: 1 baño de crema de coco Trevia 1k | bien: 1 baño de crema de coco Trevia 1k | bien: 1 baño de crema de coco Trevia 1k |
| 8 | Fiorela ox 30 vol 900 (2) | bien: Fiorela ox 30 vol 900 (2) | omitido | bien: Fiorela ox 30 vol 900 (2) | bien: Fiorela ox 30 vol 900 (2) | bien: Fiorela ox 30 vol 900 (2) |
| 9 | Orkidea ampolla reparadora 20 u | duda: Orkidea ampolla reparadora 20 u | omitido | bien: Orkidea ampolla reparadora 20 u | bien: Orkidea ampolla reparadora 20 u | bien: Orkidea ampolla reparadora 20 u |
| 10 | Lumine crema de peinar rulos x300 — 4 | duda: Lumine cremer de peinar rulos x300 -4 | omitido | bien: Lumine crema de peinar rulos x300 -4 | bien: Lumine crema de peinar rulos x300 -4 | bien: Lumine crema de peinar rulos x300 - 4 |
| 11 | Argania tintura 4.0 — 3 | duda: Argenia tintura 4.0 -3 | omitido | duda: tintura 4.0 tintura 4.0 x3 | bien: tintura 4.0 x3 | bien: tintura 4.0 x3 |
| 12 | Lumine sh nutrición 300 — 6 | bien: Lumine sh nutricion 300 -6 | omitido | bien: Lumine sh nutrición 300 -6 | bien: Lumine sh nutricion 300 -6 | bien: Lumine sh nutricion 300 - 6 |
| 13 | Kapris sh matizador 300 x 2 | bien: Kapris sh matizador 300 x2 | omitido | duda: kapris su matizador 300 x2 | bien: Kapris sh matizador 300 x2 | bien: Kapris sh matizador 300 x2 |
| 14 | 4 Belkor sh nutrición 300 | bien: 4 Belkar sh nutricion 300 | omitido | bien: 4 Belkor sh nutrición 300 | bien: 4 Belkor sh nutrición 300 | bien: 4 Belkor sh nutrición 300 |
| 15 | diez gel fijador Kapris 500 | duda: diez gel fijador kapris 500 | omitido | bien: diez gel fijador Kapris 500 | bien: diez gel fijador Kapris 500 | bien: diez gel fijador Kapris 500 |
|  | **sobra** | PEDIDO PARA NORMA; Kapris tinture 7.1 x3 | - | - | - | - |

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

<details><summary>JSON de <code>huggingface:Qwen/Qwen3.5-4B</code> · JSON inválido: 1 validation error for ImagenLeida</summary>

```text
```json
{
  "legible": true,
  "tipo": "lista_pedido",
  "texto": "PEDIDO PARA NORMA\n2 sh Keratina Nordika x900\nKapris oxidante 20 vol x900 -(1)\nKapris tinture 7.1 x3\nMedia docena masc. argan Lumine 250\nSilkara protector térmico (7)\nmedia docena acond. argan Orkidea 300\n1 baño de crema de coco Trevia 1k\nFiorela ox 30 vol 900 (2)\nOrkidea ampolla reparador 20 u\nLumine cremar de peinar rulos x300 -4\nArgania tintura 4.0 -3\nLumine sh nutrición 300 .6\nkapris sh matizador 300 x2\n4 Belkor sh nutrición 300\ndiez gel fijador Kapris 500",
  "encabezado": {
    "cliente": "NORMA"
  },
  "renglones": [
    {
      "texto": "2 sh Keratina Nordika x900",
      "producto": "sh Keratina Nordika",
      "marca": "Nordika",
      "presentacion": "x900",
      "cantidad": 2,
      "cantidad_escrita": "2",
      "unidad": "unidades"
    },
    {
      "texto": "Kapris oxidante 20 vol x900 -(1)",
      "producto": "oxidante Kapris 20 vol",
      "marca": "Kapris",
      "presentacion": "x900",
      "cantidad": 1,
      "cantidad_escrita": "(1)",
      "unidad": "cada_uno"
    },
    {
      "texto": "Kapris tinture 7.1 x3",
      "producto": "tinture Kapris 7.1",
      "marca": "Kapris",
      "presentacion": "7.1",
      "cantidad": 3,
      "cantidad_escrita": "x3",
      "unidad": "cada_uno"
    },
    {
      "texto": "Media docena masc. argan Lumine 250",
      "producto": "masc. argan Lumine",
      "marca": "Lumine",
      "presentacion": "250",
      "cantidad": 6,
      "cantidad_escrita": "Media docena",
      "unidad": "unidades"
    },
    {
      "texto": "Silkara protector térmico (7)",
      "producto": "protector térmico Silkara",
      "marca": "Silkara",
      "presentacion": "7",
      "cantidad": 1,
      "cantidad_escrita": "(7)",
      "unidad": "cada_uno"
    },
    {
      "texto": "media docena acond. argan Orkidea 300",
      "producto": "acond. argan Orkidea",
      "marca": "Orkidea",
      "presentacion": "300",
      "cantidad": 6,
      "cantidad_escrita": "media docena",
      "unidad": "unidades"
    },
    {
      "texto": "1 baño de crema de coco Trevia 1k",
      "producto": "crema de coco Trevia",
      "marca": "Trevia",
      "presentacion": "1k",
      "cantidad": 1,
      "cantidad_escrita": "1",
      "unidad": "baños"
    },
    {
      "texto": "Fiorela ox 30 vol 900 (2)",
      "producto": "ox Fiorela 30 vol",
      "marca": "Fiorela",
      "presentacion": "900",
      "cantidad": 2,
      "cantidad_escrita": "(2)",
      "unidad": "cada_uno"
    },
    {
      "texto": "Orkidea ampolla reparador 20 u",
      "producto": "ampolla reparador Orkidea",
      "marca": "Orkidea",
      "presentacion": "20",
      "cantidad": 1,
      "cantidad_escrita": "20",
      "unidad": "unidades"
    },
    {
      "texto": "Lumine cremar de peinar rulos x300 -4",
      "producto": "cremar de peinar rulos Lumine",
      "marca": "Lumine",
      "presentacion": "x300",
      "cantidad": 4,
      "cantidad_escrita": "x300",
      "unidad": "cada_uno"
    },
    {
      "texto": "Argania tintura 4.0 -3",
      "producto": "tintura Argania 4.0",
      "marca": "Argania",
      "presentacion": "4.0",
      "cantidad": 3,
      "cantidad_escrita": "-3",
      "unidad": "cada_uno"
    },
    {
      "texto": "Lumine sh nutrición 300 .6",
      "producto": "sh nutrición Lumine",
      "marca": "Lumine",
      "presentacion": "300",
      "cantidad": 6,
      "cantidad_escrita": ".6",
      "unidad": "cada_uno"
    },
    {
      "texto": "kapris sh matizador 300 x2",
      "producto": "sh matizador Kapris",
      "marca": "Kapris",
      "presentacion": "300",
      "cantidad": 2,
      "cantidad_escrita": "x2",
      "unidad": "cada_uno"
    },
    {
      "texto": "4 Belkor sh nutrición 300",
      "producto": "sh nutrición Belkor",
      "marca": "Belkor",
      "presentacion": "300",
      "cantidad": 4,
      "cantidad_escrita": "4",
      "unidad": "cada_uno"
    },
    {
      "texto": "diez gel fijador Kapris 500",
      "producto": "gel fijador Kapris",
      "marca": "Kapris",
      "presentacion": "500",
      "cantidad": 10,
      "cantidad_escrita": "diez",
      "unidad": "cada_uno"
    }
  ],
  "tachados": [],
  "dudas": []
}
```

```

</details>

<details><summary>JSON de <code>mlx:mlx-community/Qwen3.5-9B-4bit</code></summary>

```json
{
  "legible": true,
  "tipo": "lista_pedido",
  "texto": "PEDIDO PARA NORMA\n2 sh Keratina Nordika x900\nKapris oxidante 20 vol x900 - (1)\nkapris tintura 7.1 x3\nMedia docena masc. argan Lumine 250\nSilkara protector térmico (7)\nmedia docena acond. argan Orkidea 300\n1 baño de crema de coco Trevia 1k\nFiorela ox 30 vol 900 (2)\nOrkidea ampolla reparadora 20 u\nLumine crema de peinar rulos x300 -4\nArgania tintura 4.0 -3\nLumine sh nutrición 300 -6\nkapris su matizador 300 x2\n4 Belkor sh nutrición 300\ndiez gel fijador Kapris 500",
  "encabezado": {
    "cliente": "NORMA",
    "fecha": null,
    "otros": [
      "PEDIDO PARA"
    ]
  },
  "renglones": [
    {
      "texto": "2 sh Keratina Nordika x900",
      "cantidad": 2.0,
      "producto": "sh Keratina Nordika",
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
      "texto": "kapris tintura 7.1 x3",
      "cantidad": 3.0,
      "producto": "tintura 7.1",
      "marca": "Kapris",
      "presentacion": null,
      "cantidad_escrita": "x3",
      "unidad": null,
      "variantes": [
        {
          "detalle": "tintura",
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
      "producto": "masc. argan Lumine",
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
      "cantidad": 1.0,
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
      "producto": "acond. argan Orkidea",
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
      "producto": "baño de crema de coco Trevia",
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
      "variantes": [
        {
          "detalle": "tintura",
          "tono": "4.0",
          "cantidad": 3.0,
          "duda": null
        }
      ],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Lumine sh nutrición 300 -6",
      "cantidad": 6.0,
      "producto": "sh nutrición",
      "marca": "Lumine",
      "presentacion": "300",
      "cantidad_escrita": "-6",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "kapris su matizador 300 x2",
      "cantidad": 2.0,
      "producto": "su matizador",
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
      "producto": "gel fijador Kapris",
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

<details><summary>JSON de <code>openai:gpt-6-luna</code></summary>

```json
{
  "legible": true,
  "tipo": "lista_pedido",
  "texto": "Pedido para Norma\n2 sh keratina Nordika x900\nKapris oxidante 20 vol x900 - (1)\nKapris tintura 7.1 x3\nMedia docena masc. 7 gen Lumine 250\nSilkara protecto térmico (7)\nmedia docena acond. argan Orkidea 300\n1 baño de crema de coco Trevia 1k\nFiorela ox 30 vol 900 (2)\nOrkidea ampolla reparadora 20 u\nLumine crema de peinar rulos x300 -4\nArgania tintura 4.0 -3\nLumine sh nutricion 300 -6\nKapris sh matizador 300 x2\n4 Belkor sh nutrición 300\ndiez gel fijador Kapris 500",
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
      "cantidad_escrita": "x3",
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
      "texto": "Media docena masc. 7 gen Lumine 250",
      "cantidad": 6.0,
      "producto": "masc. 7 gen",
      "marca": "Lumine",
      "presentacion": "250",
      "cantidad_escrita": "Media docena",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": "«7 gen» puede ser «7 en 1»"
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
      "cantidad": null,
      "producto": "tintura",
      "marca": "Argania",
      "presentacion": null,
      "cantidad_escrita": "-3",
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

<details><summary>JSON de <code>openai:gpt-6.1-terra</code></summary>

```json
{
  "legible": true,
  "tipo": "lista_pedido",
  "texto": "PEDIDO PARA NORMA\n2 sh keretina Nordika x900\nKapris oxidante 20 vol x900 - (1)\nKapris tintura 7.1 x3\nMedia docena masc. argan Lumine 250\nSilkara protector térmico (7)\nmedia docena acond. argan Orkidea 300\n1 baño de crema de coco Trevia 1k\nFiorela ox 30 vol 900 (2)\nOrkidea ampolla reparadora 20 u\nLumine crema de peinar rulos x300 - 4\nArgania tintura 4.0 -3\nLumine sh nutricion 300 - 6\nKapris sh matizador 300 x2\n4 Belkor sh nutrición 300\ndiez gel fijador Kapris 500",
  "encabezado": {
    "cliente": "NORMA",
    "fecha": null,
    "otros": []
  },
  "renglones": [
    {
      "texto": "2 sh keretina Nordika x900",
      "cantidad": 2.0,
      "producto": "sh keretina",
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
      "cantidad_escrita": "x3",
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
| huggingface:Qwen/Qwen3-VL-2B-Instruct | 0.28 | 0.63 | 2 | 2 | 4 | 8 | 87 | 3690 / 1678 | 0.0000 |
| huggingface:Qwen/Qwen3.5-4B | 0.16 | 0.48 | 3 | 5 | 4 | 4 | 137 | 3548 / 1003 | 0.0000 |
| mlx:mlx-community/Qwen3.5-9B-4bit | 0.37 | 0.56 | 3 | 3 | 4 | 7 | 100 | 3548 / 1126 | 0.0000 |
| openai:gpt-6-luna | 0.67 | 0.84 | 1 | 1 | 2 | 2 | 24 | 3621 / 3478 | 0.0021 |
| openai:gpt-6.1-terra | 0.74 | 0.95 | 0 | 0 | 1 | 2 | 26 | 3621 / 1674 | 0.0120 |

Lo que leyó cada modelo, en el nivel (b):

| # | Esperado | huggingface:Qwen/Qwen3-VL-2B-Instruct | huggingface:Qwen/Qwen3.5-4B | mlx:mlx-community/Qwen3.5-9B-4bit | openai:gpt-6-luna | openai:gpt-6.1-terra |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 2 sh keratina Nordika x900 | duda: 2 sh Keratina Nordika x 900 | duda: - 2 sh Keratina Nordika x 900 | duda: - 2 sh Keratina Nordika x 900 | bien: 2 sh Keratina Nordika x 900 | bien: 2 sh Keratina Nordika x 900 |
| 2 | Kapris oxidante 20 vol x900 — (1) | duda: Kapris oxidante 20 mol x 900-(9) | duda: - Kapris oxidante 20 vol x 900-(9) | duda: oxidante 20 vol x 900 oxidante 20 vol 7 | duda: Kafris oxidante 20 vol x900-(1) | duda: Kapris oxidante 20 vol x 900 - (1) |
| 4 | media docena masc argan Lumine 250 | omitido | omitido | omitido | omitido | bien: media docena masc argan lumine 250 |
| 6 | una masc keratina Belkor 1 kg | bien: una mas keratina Belkor 1 kg | duda: - una more keratin Belkor 1 key | bien: - una mos keratina Belkor 1kg | bien: una mascara keratina Belkor 1kg | bien: una masc keratina Belkor 1 kg |
| 7 | Silkara sh argan x900 — 2 | omitido | bien: - Silkara sh organ x 900 - 2 | duda: - Silkara sh orgen x900 - 2 | bien: Silkara sh argan x900 - 2 | bien: Silkara sh argan x 900 - 2 |
| 10 | Belkor sh color 5L — 3 | duda: Belkor sh color sh -3 | duda: - Belkor sh color sh - 3 | duda: - Belkor sh color sh - 3 | duda: Belkor sh color sh -3 | duda: Belkor sh color 5L - 3 |
| 11 | Trevia ampolla reparadora x15 — 2 cajas | duda: Trevia Ampollo reparador x15 -> 2 cofos | mal (cantidad 2): - Trevia Ampolla reparadora x15 -> 2 cofas | duda: Ampolla reparadora x15 2 colores | bien: Trevia Ampolla reparadora x15 -> 2 cajas | bien: Trevia Ampolla reparadora x15 - 2 cajas |
| 12 | Argania tintura 4.0 — 3 | duda: Arganiva tintura 4.0 -3 | omitido | duda: - Argania tintura 4.0 - 3 | bien: tintura 4.0 x3 | bien: tintura 4.0 x3 |
| 13 | 2 Belkor crema de peinar rulos | duda: 2 Belkor crema de plinas rulos | omitido | omitido | bien: 2 Belkor crema de peinar rulos | bien: 2 Belkor crema de peinar rulos |
| 14 | Kapris coloración 6.1 con oxidante — 1 | duda: Kapris oloracion 6.7 con oxidante -7 | mal (cantidad 7): - Kapris coloracion 6.7 con oxidante - 7 | duda: coloracion con oxidante coloracion con oxidante 6.1 | bien: coloración con oxidante 6.1 x1 | bien: coloración con oxidante 6.1 x1 |
| 15 | 3 cajas ampolla reparadora Kapris | duda: 3 cofos reparadon kapris | bien: - 3 cajas reparador Kapris | omitido | bien: 3 cajas reparador Kapris | bien: 3 cajas reparadoras Kapris |
|  | **sobra** | Pedidos para Nemes; medio locoso mare argos fumino 250; silken protector termico; Belkor sh origen x 900 -2 | - media docena more organa fumire 250; - silicon protector terminos; - Argania titanium 4.0 - 3; - 2 Belkor crema de plios rubles | - media docena msk argosa junior 250; - nilon protector termico; - 2 Belkor crema de pluma rubio; - 3 colores reparadoras Kapris | mascara dream mask argan fumizil 250; silkara protector térmico | silkara protector térmico |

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

<details><summary>JSON de <code>huggingface:Qwen/Qwen3.5-4B</code></summary>

```json
{
  "legible": true,
  "tipo": "lista_pedido",
  "texto": "Pedido para Norma\n- 2 sh Keratina Nordika x 900\n- Kapris oxidante 20 vol x 900-(9)\n- media docena more organa fumire 250\n- silicon protector terminos\n- una more keratin Belkor 1 key\n- Silkara sh organ x 900 - 2\n- Belkor sh color sh - 3\n- Trevia Ampolla reparadora x15 -> 2 cofas\n- Argania titanium 4.0 - 3\n- 2 Belkor crema de plios rubles\n- Kapris coloracion 6.7 con oxidante - 7\n- 3 cajas reparador Kapris",
  "encabezado": {
    "cliente": "Norma",
    "fecha": null,
    "otros": []
  },
  "renglones": [
    {
      "texto": "- 2 sh Keratina Nordika x 900",
      "cantidad": 2.0,
      "producto": "Keratina Nordika",
      "marca": null,
      "presentacion": "sh",
      "cantidad_escrita": "x 900",
      "unidad": "unidades",
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- Kapris oxidante 20 vol x 900-(9)",
      "cantidad": 9.0,
      "producto": "Kapris oxidante",
      "marca": null,
      "presentacion": "20 vol",
      "cantidad_escrita": "x 900-(9)",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- media docena more organa fumire 250",
      "cantidad": 6.0,
      "producto": "more organa fumire",
      "marca": null,
      "presentacion": "250",
      "cantidad_escrita": "media docena",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- silicon protector terminos",
      "cantidad": null,
      "producto": "silicon protector terminos",
      "marca": null,
      "presentacion": null,
      "cantidad_escrita": null,
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- una more keratin Belkor 1 key",
      "cantidad": 1.0,
      "producto": "keratin Belkor",
      "marca": "Belkor",
      "presentacion": "1 key",
      "cantidad_escrita": null,
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- Silkara sh organ x 900 - 2",
      "cantidad": 2.0,
      "producto": "Silkara sh organ",
      "marca": null,
      "presentacion": "x 900",
      "cantidad_escrita": "x 900 - 2",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- Belkor sh color sh - 3",
      "cantidad": 3.0,
      "producto": "Belkor sh color",
      "marca": "Belkor",
      "presentacion": "sh",
      "cantidad_escrita": "sh - 3",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- Trevia Ampolla reparadora x15 -> 2 cofas",
      "cantidad": 2.0,
      "producto": "Trevia Ampolla reparadora",
      "marca": null,
      "presentacion": null,
      "cantidad_escrita": "x15 -> 2 cofas",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- Argania titanium 4.0 - 3",
      "cantidad": 3.0,
      "producto": "Argania titanium",
      "marca": null,
      "presentacion": "4.0",
      "cantidad_escrita": "4.0 - 3",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- 2 Belkor crema de plios rubles",
      "cantidad": 2.0,
      "producto": "crema de plios rubles",
      "marca": "Belkor",
      "presentacion": null,
      "cantidad_escrita": null,
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- Kapris coloracion 6.7 con oxidante - 7",
      "cantidad": 7.0,
      "producto": "coloracion Kapris",
      "marca": null,
      "presentacion": "con oxidante",
      "cantidad_escrita": "6.7 con oxidante - 7",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- 3 cajas reparador Kapris",
      "cantidad": 3.0,
      "producto": "reparador Kapris",
      "marca": "Kapris",
      "presentacion": null,
      "cantidad_escrita": null,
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

<details><summary>JSON de <code>mlx:mlx-community/Qwen3.5-9B-4bit</code></summary>

```json
{
  "legible": true,
  "tipo": "lista_pedido",
  "texto": "Pelito para Norene\n- 2 sh Keratina Nordika x 900\n- Kapris oxidante 20 vol x 900-(7)\n- media docena msk argosa junior 250\n- nilon protector termico\n- una mos keratina Belkor 1kg\n- Silkara sh orgen x900 - 2\n- Belkor sh color sh - 3\n- Trevis Ampolla reparadora x15 -> 2 colores\n- Argania tintura 4.0 - 3\n- 2 Belkor crema de pluma rubio\n- Kapris coloracion 6.1 con oxidante - 7\n- 3 colores reparadoras Kapris",
  "encabezado": null,
  "renglones": [
    {
      "texto": "- 2 sh Keratina Nordika x 900",
      "cantidad": 2.0,
      "producto": "Keratina Nordika",
      "marca": "Nordika",
      "presentacion": "x 900",
      "cantidad_escrita": "2",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- Kapris oxidante 20 vol x 900-(7)",
      "cantidad": null,
      "producto": "oxidante 20 vol",
      "marca": "Kapris",
      "presentacion": "x 900",
      "cantidad_escrita": "(7)",
      "unidad": null,
      "variantes": [
        {
          "detalle": "oxidante 20 vol",
          "tono": "7",
          "cantidad": null,
          "duda": null
        }
      ],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- media docena msk argosa junior 250",
      "cantidad": 6.0,
      "producto": "argosa junior",
      "marca": "msk",
      "presentacion": "250",
      "cantidad_escrita": null,
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- nilon protector termico",
      "cantidad": null,
      "producto": "nilon protector termico",
      "marca": null,
      "presentacion": null,
      "cantidad_escrita": null,
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- una mos keratina Belkor 1kg",
      "cantidad": 1.0,
      "producto": "keratina Belkor",
      "marca": "Belkor",
      "presentacion": "1kg",
      "cantidad_escrita": null,
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- Silkara sh orgen x900 - 2",
      "cantidad": 2.0,
      "producto": "sh orgen",
      "marca": "Silkara",
      "presentacion": "x900",
      "cantidad_escrita": null,
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- Belkor sh color sh - 3",
      "cantidad": null,
      "producto": "sh color sh",
      "marca": "Belkor",
      "presentacion": null,
      "cantidad_escrita": null,
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- Trevis Ampolla reparadora x15 -> 2 colores",
      "cantidad": null,
      "producto": "Ampolla reparadora",
      "marca": "Trevis",
      "presentacion": "x15",
      "cantidad_escrita": null,
      "unidad": null,
      "variantes": [
        {
          "detalle": "2 colores",
          "tono": null,
          "cantidad": null,
          "duda": "¿cuántos colores?"
        }
      ],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- Argania tintura 4.0 - 3",
      "cantidad": 3.0,
      "producto": "tintura 4.0",
      "marca": "Argania",
      "presentacion": null,
      "cantidad_escrita": null,
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- 2 Belkor crema de pluma rubio",
      "cantidad": 2.0,
      "producto": "crema de pluma rubio",
      "marca": "Belkor",
      "presentacion": null,
      "cantidad_escrita": null,
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- Kapris coloracion 6.1 con oxidante - 7",
      "cantidad": null,
      "producto": "coloracion con oxidante",
      "marca": "Kapris",
      "presentacion": null,
      "cantidad_escrita": "- 7",
      "unidad": null,
      "variantes": [
        {
          "detalle": "coloracion con oxidante",
          "tono": "6.1",
          "cantidad": null,
          "duda": null
        }
      ],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- 3 colores reparadoras Kapris",
      "cantidad": null,
      "producto": "colores reparadoras",
      "marca": "Kapris",
      "presentacion": null,
      "cantidad_escrita": null,
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    }
  ],
  "tachados": [],
  "dudas": [
    "el 7 puede ser un 1",
    "¿cuántos colores?"
  ]
}
```

</details>

<details><summary>JSON de <code>openai:gpt-6-luna</code></summary>

```json
{
  "legible": true,
  "tipo": "lista_pedido",
  "texto": "Pedido para Norma\n- 2 sh Keratina Nordika x 900\n- Kafris oxidante 20 vol x900-(1)\n- mascara dream mask argan fumizil 250\n- silkara protector térmico\n- una mascara [tachado] keratina Belkor 1kg\n- Silkara sh argan x900 - 2\n- Belkor sh color sh -3\n- Trevia Ampolla reparadora x15 -> 2 cajas\n- Argania tintura 4.0 - 3\n- 2 Belkor crema de peinar rulos\n- Kapris coloración 6.1 con oxidante -1\n- 3 cajas reparador Kapris",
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
      "texto": "Kafris oxidante 20 vol x900-(1)",
      "cantidad": 1.0,
      "producto": "oxidante 20 vol",
      "marca": "Kafris",
      "presentacion": "x900",
      "cantidad_escrita": "(1)",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": "La marca «Kafris» puede ser «Kapris»"
    },
    {
      "texto": "mascara dream mask argan fumizil 250",
      "cantidad": null,
      "producto": "mascara dream mask argan fumizil",
      "marca": null,
      "presentacion": "250",
      "cantidad_escrita": null,
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": "La palabra después de «argan» no se lee con seguridad"
    },
    {
      "texto": "silkara protector térmico",
      "cantidad": null,
      "producto": "protector térmico",
      "marca": "silkara",
      "presentacion": null,
      "cantidad_escrita": null,
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "una mascara [tachado] keratina Belkor 1kg",
      "cantidad": 1.0,
      "producto": "mascara keratina",
      "marca": "Belkor",
      "presentacion": "1kg",
      "cantidad_escrita": "una",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Silkara sh argan x900 - 2",
      "cantidad": 2.0,
      "producto": "sh argan",
      "marca": "Silkara",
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
      "texto": "Trevia Ampolla reparadora x15 -> 2 cajas",
      "cantidad": 2.0,
      "producto": "Ampolla reparadora",
      "marca": "Trevia",
      "presentacion": "x15",
      "cantidad_escrita": "2 cajas",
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
      "texto": "Kapris coloración 6.1 con oxidante -1",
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
      "texto": "3 cajas reparador Kapris",
      "cantidad": 3.0,
      "producto": "reparador",
      "marca": "Kapris",
      "presentacion": null,
      "cantidad_escrita": "3 cajas",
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
  "texto": "Pedido para Norma\n- 2 sh Keratina Nordika x 900\n- Kapris oxidante 20 vol x 900 - (1)\n- media docena masc argan lumine 250\n- silkara protector térmico\n- una masc keratina Belkor 1 kg\n- Silkara sh argan x 900 - 2\n- Belkor sh color 5L - 3\n- Trevia Ampolla reparadora x15 - 2 cajas\n- Argania tintura 4.0 - 3\n- 2 Belkor crema de peinar rulos\n- Kapris coloración 6.1 con oxidante - 1\n- 3 cajas reparadoras Kapris",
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
      "texto": "Kapris oxidante 20 vol x 900 - (1)",
      "cantidad": 1.0,
      "producto": "oxidante 20 vol",
      "marca": "Kapris",
      "presentacion": "x 900",
      "cantidad_escrita": "(1)",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": "El 1 puede ser un 9."
    },
    {
      "texto": "media docena masc argan lumine 250",
      "cantidad": 6.0,
      "producto": "masc argan",
      "marca": "lumine",
      "presentacion": "250",
      "cantidad_escrita": "media docena",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "silkara protector térmico",
      "cantidad": null,
      "producto": "protector térmico",
      "marca": "silkara",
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
      "texto": "Belkor sh color 5L - 3",
      "cantidad": 3.0,
      "producto": "sh color",
      "marca": "Belkor",
      "presentacion": "5L",
      "cantidad_escrita": "3",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": "La presentación puede leerse «5L» o «Sh»."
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

## p02-B

Lista L02, grupo desarrollo, luz natural, papel hoja lisa, 15 renglones esperados.

<img src="../../tests/fixtures/benchmark_manuscritos/fotos/p02-B.jpg" alt="Foto p02-B" width="360">

| Modelo | S (a) | S (b) | Omitidos | Errores graves | Sobrantes | Dudas | Segundos | Tokens entrada / salida | USD |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| huggingface:Qwen/Qwen3-VL-2B-Instruct | 0.20 | 0.49 | 4 | 6 | 5 | 8 | 96 | 3690 / 1815 | 0.0000 |
| huggingface:Qwen/Qwen3.5-4B | 0.36 | 0.64 | 3 | 5 | 3 | 4 | 154 | 3548 / 1304 | 0.0000 |
| mlx:mlx-community/Qwen3.5-9B-4bit | 0.00 | 0.00 | 15 | 15 | 0 | 0 | 86 | 3548 / 2019 | 0.0000 |
| openai:gpt-6-luna | 0.76 | 0.87 | 1 | 1 | 0 | 5 | 23 | 3621 / 3543 | 0.0021 |
| openai:gpt-6.1-terra | 0.97 | 0.97 | 0 | 0 | 0 | 2 | 43 | 3621 / 2703 | 0.0171 |

Lo que leyó cada modelo, en el nivel (b):

| # | Esperado | huggingface:Qwen/Qwen3-VL-2B-Instruct | huggingface:Qwen/Qwen3.5-4B | mlx:mlx-community/Qwen3.5-9B-4bit | openai:gpt-6-luna | openai:gpt-6.1-terra |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 2 sh keratina Nordika x900 | duda: 2 sh Kerolina Nordica x 900 | bien: 2 sh Keratina Nordica x900 | omitido | bien: 2 sh keratina nordica x900 | bien: 2 sh keratina Nordica x 900 |
| 2 | Kapris oxidante 20 vol x900 — (1) | duda: Kapris oxidante 20 vol x 900 (1) | duda: Kapris oxidante 20 vol x900 (1) | omitido | bien: Kapris oxidante 20 vol x900 (1) | bien: Kapris oxidante 20 vol x 900 (1) |
| 3 | Kapris tintura 7.1 x3 | omitido | omitido | omitido | omitido | duda: tintura 7.1 x3 |
| 4 | media docena masc argan Lumine 250 | omitido | duda: Media docena masc argan lumine 50 | omitido | duda: Media docena masc argan (Lumine750 | duda: Media docena masc argan Lumine 750 |
| 5 | Silkara protector térmico (7) | mal (cantidad 2): Silkaro protector Termico (2) | mal (cantidad 3): Silkara protector Termico (3) | omitido | duda: Silkare protector Termico (7) | bien: Silkaro protector Termico (7) |
| 6 | una docena spray brillo Silkara | duda: Uno docena spray brillo Silkaro | mal (cantidad 6): Una docena spray brillo Silkara | omitido | bien: una docena spray brillo silkare | bien: Una docena spray brillo Silkaro |
| 7 | Fiorela ox 30 vol 900 (2) | duda: Fiorela x 30 vol 900 (2) | bien: Fiorela x 30 vol 900 (2) | omitido | bien: Fiorela ox 30 vol 900 (2) | bien: Fiorela ox 30 vol 900 (2) |
| 8 | Duomo coloración 9.1 (1) | mal (variante): Duomo coloracion 9.1 (1) | duda: Duomo coloracion 9.1 (1) | omitido | bien: coloracion 9.1 x1 | bien: coloracion 9.1 x1 |
| 9 | 11 Nordika oxidante 20 vol 90 | duda: 11 Nordika oxidante 20 vol 90 | bien: 11 Nordika oxidante 20 vol 90 | omitido | duda: 1l Nordika oxidante 20 vol 90 | bien: 11 Nordika oxidante 20 vol 90 |
| 10 | Lumine ampolla reparadora — 4 cajas | mal (cantidad 4): Lumine ampolla regordora - 4 cajas | bien: Lumine ampolla reparadora - 4 cajos | omitido | bien: Lumine ampolla reparadora -4 cajas | bien: Lumine ampolla reparadora - 4 cajas |
| 11 | Silkara masc nutrición 1k — 2 | duda: Silkara masc nutricion Itk-z | omitido | omitido | bien: Silkare masc nutricion 1k-2 | bien: Silkaro masc nutricion 1k - 2 |
| 12 | Kapris sh keratina 900 x 2 | duda: Kapris sh kerolino .900 x 2 | bien: Kapris sh keratino .900 x2 | omitido | bien: Kapris sh keratina .900 x2 | bien: Kapris sh keratina 900 x 2 |
| 13 | 1 Kapris sh color 300 | duda: Kapris sh color 300 | bien: Kapris sh color 300 | omitido | bien: 1 Kapris sh color 300 | bien: 1 Kapris sh color 300 |
| 14 | Orkidea shampoo keratina 5 L x 1 | omitido | duda: Orkidea Shampoo keratino SLX1 | omitido | duda: Orkidea shampoo keratina 5x1 | bien: Orkidea Shampo keratina 5L x 1 |
| 15 | Lumine masc keratina x1k — 2 | omitido | omitido | omitido | duda: Lumine masc kerolina x1k-2 | bien: Lumine masc keratina x 1k - 2 |
|  | **sobra** | Redido Normo; Kapris Tmura 20 vol x 900 (1) x 3; Media docena masc organ (lumine?50; Orkidea. Shampoo kerolino SLX; Lumine masc kerolino Xlk-z | Kapris tintura x900 (1)x3; Silkao masc nutricion tk-2; Lumine masc keroline x1 tk-2 | - | - | - |

<details><summary>JSON de <code>huggingface:Qwen/Qwen3-VL-2B-Instruct</code></summary>

```json
{
  "legible": true,
  "tipo": "lista_pedido",
  "texto": "Redido Normo\n2 sh Kerolina Nordica x 900\nKapris oxidante 20 vol x 900 (1)\nKapris Tmura 20 vol x 900 (1) x 3\nMedia docena masc organ (lumine?50\nSilkaro protector Termico (2)\nUno docena spray brillo Silkaro\nFiorela x 30 vol 900 (2)\nDuomo coloracion 9.1 (1)\n11 Nordika oxidante 20 vol 90\nLumine ampolla regordora - 4 cajas\nSilkara masc nutricion Itk-z\nKapris sh kerolino .900 x 2\nKapris sh color 300\nOrkidea. Shampoo kerolino SLX\nLumine masc kerolino Xlk-z",
  "encabezado": null,
  "renglones": [
    {
      "texto": "Redido Normo",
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
      "texto": "2 sh Kerolina Nordica x 900",
      "cantidad": 2.0,
      "producto": "Kerolina Nordica",
      "marca": "Nordika",
      "presentacion": "sh",
      "cantidad_escrita": "x 900",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Kapris oxidante 20 vol x 900 (1)",
      "cantidad": 1.0,
      "producto": "Kapris oxidante",
      "marca": "Kapris",
      "presentacion": "20 vol",
      "cantidad_escrita": "x 900",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Kapris Tmura 20 vol x 900 (1) x 3",
      "cantidad": 3.0,
      "producto": "Kapris Tmura",
      "marca": "Kapris",
      "presentacion": "20 vol",
      "cantidad_escrita": "x 900",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Media docena masc organ (lumine?50",
      "cantidad": null,
      "producto": "Masc organ",
      "marca": "Lumine",
      "presentacion": "docena",
      "cantidad_escrita": "50",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Silkaro protector Termico (2)",
      "cantidad": 2.0,
      "producto": "Silkaro protector",
      "marca": "Termico",
      "presentacion": "protector",
      "cantidad_escrita": "(2)",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Uno docena spray brillo Silkaro",
      "cantidad": 1.0,
      "producto": "Spray brillo",
      "marca": "Silkaro",
      "presentacion": "docena",
      "cantidad_escrita": "brillo",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Fiorela x 30 vol 900 (2)",
      "cantidad": 2.0,
      "producto": "Fiorela",
      "marca": "Fiorela",
      "presentacion": "30 vol",
      "cantidad_escrita": "900",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Duomo coloracion 9.1 (1)",
      "cantidad": 1.0,
      "producto": "Duomo coloracion",
      "marca": "Duomo",
      "presentacion": "coloracion",
      "cantidad_escrita": "9.1",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "11 Nordika oxidante 20 vol 90",
      "cantidad": 1.0,
      "producto": "Nordika oxidante",
      "marca": "Nordika",
      "presentacion": "20 vol",
      "cantidad_escrita": "90",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Lumine ampolla regordora - 4 cajas",
      "cantidad": 4.0,
      "producto": "Lumine ampolla",
      "marca": "Lumine",
      "presentacion": "ampolla",
      "cantidad_escrita": "- 4 cajas",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Silkara masc nutricion Itk-z",
      "cantidad": 1.0,
      "producto": "Silkara masc",
      "marca": "Nutricion",
      "presentacion": "Itk-z",
      "cantidad_escrita": "Itk-z",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Kapris sh kerolino .900 x 2",
      "cantidad": 2.0,
      "producto": "Kapris sh kerolino",
      "marca": "Kapris",
      "presentacion": ".900",
      "cantidad_escrita": "x 2",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Kapris sh color 300",
      "cantidad": 1.0,
      "producto": "Kapris sh color",
      "marca": "Kapris",
      "presentacion": "color",
      "cantidad_escrita": "300",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Orkidea. Shampoo kerolino SLX",
      "cantidad": 1.0,
      "producto": "Shampoo kerolino",
      "marca": "Orkidea",
      "presentacion": "SLX",
      "cantidad_escrita": "SLX",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Lumine masc kerolino Xlk-z",
      "cantidad": 1.0,
      "producto": "Lumine masc",
      "marca": "kerolino",
      "presentacion": "Xlk-z",
      "cantidad_escrita": "Xlk-z",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    }
  ],
  "tachados": [
    "Kapris Tmura 20 vol x 900 (1) x 3"
  ],
  "dudas": [
    "el 7 puede ser un 1"
  ]
}
```

</details>

<details><summary>JSON de <code>huggingface:Qwen/Qwen3.5-4B</code></summary>

```json
{
  "legible": true,
  "tipo": "lista_pedido",
  "texto": "Redido Norma\n2 sh Keratina Nordica x900\nKapris oxidante 20 vol x900 (1)\nKapris tintura x900 (1)x3\nMedia docena masc argan lumine 50\nSilkara protector Termico (3)\nUna docena spray brillo Silkara\nFiorela x 30 vol 900 (2)\nDuomo coloracion 9.1 (1)\n11 Nordika oxidante 20 vol 90\nLumine ampolla reparadora - 4 cajos\nSilkao masc nutricion tk-2\nKapris sh keratino .900 x2\nKapris sh color 300\nOrkidea Shampoo keratino SLX1\nLumine masc keroline x1 tk-2",
  "encabezado": {
    "cliente": "Redido Norma",
    "fecha": null,
    "otros": []
  },
  "renglones": [
    {
      "texto": "2 sh Keratina Nordica x900",
      "cantidad": 2.0,
      "producto": "sh Keratina Nordica",
      "marca": null,
      "presentacion": "x900",
      "cantidad_escrita": "x900",
      "unidad": "unidades",
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Kapris oxidante 20 vol x900 (1)",
      "cantidad": 1.0,
      "producto": "oxidante Kapris",
      "marca": null,
      "presentacion": "20 vol",
      "cantidad_escrita": "(1)",
      "unidad": "unidades",
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Kapris tintura x900 (1)x3",
      "cantidad": 3.0,
      "producto": "tintura Kapris",
      "marca": null,
      "presentacion": "x900",
      "cantidad_escrita": "(1)x3",
      "unidad": "unidades",
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Media docena masc argan lumine 50",
      "cantidad": 6.0,
      "producto": "masc argan Lumine",
      "marca": null,
      "presentacion": "50",
      "cantidad_escrita": "docena",
      "unidad": "cajas",
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Silkara protector Termico (3)",
      "cantidad": 3.0,
      "producto": "protector Termico Silkara",
      "marca": null,
      "presentacion": null,
      "cantidad_escrita": "(3)",
      "unidad": "unidades",
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Una docena spray brillo Silkara",
      "cantidad": 6.0,
      "producto": "spray brillo Silkara",
      "marca": null,
      "presentacion": null,
      "cantidad_escrita": "docena",
      "unidad": "cajas",
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Fiorela x 30 vol 900 (2)",
      "cantidad": 2.0,
      "producto": "Fiorela",
      "marca": null,
      "presentacion": "x 30 vol 900",
      "cantidad_escrita": "(2)",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Duomo coloracion 9.1 (1)",
      "cantidad": 1.0,
      "producto": "coloracion Duomo",
      "marca": null,
      "presentacion": "9.1",
      "cantidad_escrita": "(1)",
      "unidad": "unidades",
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "11 Nordika oxidante 20 vol 90",
      "cantidad": 11.0,
      "producto": "oxidante Nordika",
      "marca": null,
      "presentacion": "20 vol 90",
      "cantidad_escrita": "11",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Lumine ampolla reparadora - 4 cajos",
      "cantidad": 4.0,
      "producto": "ampolla reparadora Lumine",
      "marca": null,
      "presentacion": null,
      "cantidad_escrita": "4",
      "unidad": "cajas",
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Silkao masc nutricion tk-2",
      "cantidad": 1.0,
      "producto": "masc nutricion Silkao",
      "marca": null,
      "presentacion": "tk-2",
      "cantidad_escrita": "1",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Kapris sh keratino .900 x2",
      "cantidad": 2.0,
      "producto": "sh keratino Kapris",
      "marca": null,
      "presentacion": ".900",
      "cantidad_escrita": "x2",
      "unidad": "unidades",
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Kapris sh color 300",
      "cantidad": 1.0,
      "producto": "sh color Kapris",
      "marca": null,
      "presentacion": "300",
      "cantidad_escrita": "1",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Orkidea Shampoo keratino SLX1",
      "cantidad": 1.0,
      "producto": "Shampoo keratino Orkidea",
      "marca": null,
      "presentacion": "SLX1",
      "cantidad_escrita": "1",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Lumine masc keroline x1 tk-2",
      "cantidad": 1.0,
      "producto": "masc keroline Lumine",
      "marca": null,
      "presentacion": "tk-2",
      "cantidad_escrita": "x1",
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

<details><summary>JSON de <code>mlx:mlx-community/Qwen3.5-9B-4bit</code> · JSON inválido: 2 validation errors for ImagenLeida</summary>

```text
```json
{
  "legible": true,
  "tipo": "lista_pedido",
  "texto": "Pedido Norma\n2 sh Kerolina Nordica x 900\nKopris Oxidante 20 upl x 900 (1)\nKapris tintura 7/2 x 3\nKapp Media docena masc organ lumine 750\nSilkaro protector Termico (2)\nuna docena spray brillo Silkara\nFiorela x 30 vol 900 (2)\nDuomo coloracion 7.1/1\n11 Nordika oxidante 20 uol 90\nLumine ampolla reparadora - 4 cajas\nSilkaro masc nutricia 1k-2\nKopris sh kerolino .900 x 2\n1 Kapris sh kerolina 900 x 2\n1 Kopris sh color 300\nOrkidea Shampo Kerolino 5Lx1\nLumine masc keroline x 1 k-2",
  "encabezado": {
    "cliente": "Norma"
  },
  "renglones": [
    {
      "texto": "2 sh Kerolina Nordica x 900",
      "cantidad": 2,
      "producto": "sh Kerolina Nordica",
      "marca": null,
      "presentacion": "x 900",
      "cantidad_escrita": "2",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Kopris Oxidante 20 upl x 900 (1)",
      "cantidad": 1,
      "producto": "Oxidante",
      "marca": "Kopris",
      "presentacion": "20 upl x 900",
      "cantidad_escrita": "(1)",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Kapris tintura 7/2 x 3",
      "cantidad": 3,
      "producto": "tintura",
      "marca": "Kapris",
      "presentacion": null,
      "cantidad_escrita": "3",
      "unidad": null,
      "variantes": [
        {
          "detalle": "7/2",
          "tono": "7.1",
          "cantidad": 3,
          "duda": null
        }
      ],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Kapp Media docena masc organ lumine 750",
      "cantidad": 6,
      "producto": "masc organ lumine",
      "marca": "Kapp",
      "presentacion": "750",
      "cantidad_escrita": null,
      "unidad": "docena",
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Silkaro protector Termico (2)",
      "cantidad": 2,
      "producto": "protector Termico",
      "marca": "Silkaro",
      "presentacion": null,
      "cantidad_escrita": "(2)",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "una docena spray brillo Silkara",
      "cantidad": 6,
      "producto": "spray brillo",
      "marca": "Silkara",
      "presentacion": null,
      "cantidad_escrita": null,
      "unidad": "docena",
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Fiorela x 30 vol 900 (2)",
      "cantidad": 2,
      "producto": "x 30 vol",
      "marca": "Fiorela",
      "presentacion": "900",
      "cantidad_escrita": "(2)",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Duomo coloracion 7.1/1",
      "cantidad": null,
      "producto": "coloracion",
      "marca": "Duomo",
      "presentacion": null,
      "cantidad_escrita": null,
      "unidad": null,
      "variantes": [
        {
          "detalle": "7.1/1",
          "tono": "7.1",
          "cantidad": 1,
          "duda": null
        }
      ],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "11 Nordika oxidante 20 uol 90",
      "cantidad": null,
      "producto": "oxidante",
      "marca": "Nordika",
      "presentacion": "20 uol 90",
      "cantidad_escrita": null,
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Lumine ampolla reparadora - 4 cajas",
      "cantidad": 4,
      "producto": "ampolla reparadora",
      "marca": "Lumine",
      "presentacion": null,
      "cantidad_escrita": "4",
      "unidad": "cajas",
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Silkaro masc nutricia 1k-2",
      "cantidad": null,
      "producto": "masc nutricia",
      "marca": "Silkaro",
      "presentacion": null,
      "cantidad_escrita": null,
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Kopris sh kerolino .900 x 2",
      "cantidad": 2,
      "producto": "sh kerolino",
      "marca": "Kopris",
      "presentacion": ".900",
      "cantidad_escrita": "2",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "1 Kapris sh kerolina 900 x 2",
      "cantidad": 2,
      "producto": "sh kerolina",
      "marca": "Kopris",
      "presentacion": "900",
      "cantidad_escrita": "2",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "1 Kopris sh color 300",
      "cantidad": 1,
      "producto": "sh color",
      "marca": "Kopris",
      "presentacion": "300",
      "cantidad_escrita": "1",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Orkidea Shampo Kerolino 5Lx1",
      "cantidad": null,
      "producto": "Shampo Kerolino",
      "marca": "Orkidea",
      "presentacion": "5Lx1",
      "cantidad_escrita": null,
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Lumine masc keroline x 1 k-2",
      "cantidad": null,
      "producto": "masc keroline",
      "marca": "Lumine",
      "presentacion": null,
      "cantidad_escrita": null,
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
```

</details>

<details><summary>JSON de <code>openai:gpt-6-luna</code></summary>

```json
{
  "legible": true,
  "tipo": "lista_pedido",
  "texto": "Pedido Norma\n2 sh keratina nordica x900\nKapris oxidante 20 vol x900 (1)\nKapris ... x900 ... x3\n[texto tachado] Media docena masc argan (Lumine750\nSilkare protector Termico (7)\nuna docena spray brillo silkare\nFiorela ox 30 vol 900 (2)\nDuomo coloracion 9.1 (1)\n1l Nordika oxidante 20 vol 90\nLumine ampolla reparadora -4 cajas\nSilkare masc nutricion 1k-2\nKapris sh keratina .900 x2\n1 ... sh keratina ... x2\n1 Kapris sh color 300\nOrkidea shampoo keratina 5x1\nLumine masc kerolina x1k-2",
  "encabezado": {
    "cliente": "Norma",
    "fecha": null,
    "otros": []
  },
  "renglones": [
    {
      "texto": "2 sh keratina nordica x900",
      "cantidad": 2.0,
      "producto": "sh keratina nordica",
      "marca": null,
      "presentacion": "x900",
      "cantidad_escrita": "2",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Kapris oxidante 20 vol x900 (1)",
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
      "texto": "Media docena masc argan (Lumine750",
      "cantidad": 6.0,
      "producto": "masc argan",
      "marca": "Lumine",
      "presentacion": "750",
      "cantidad_escrita": "Media docena",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Silkare protector Termico (7)",
      "cantidad": 7.0,
      "producto": "protector Termico",
      "marca": "Silkare",
      "presentacion": null,
      "cantidad_escrita": "(7)",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": "El 7 entre paréntesis podría ser un 1."
    },
    {
      "texto": "una docena spray brillo silkare",
      "cantidad": 12.0,
      "producto": "spray brillo",
      "marca": "silkare",
      "presentacion": null,
      "cantidad_escrita": "una docena",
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
      "texto": "Duomo coloracion 9.1 (1)",
      "cantidad": null,
      "producto": "coloracion",
      "marca": "Duomo",
      "presentacion": null,
      "cantidad_escrita": null,
      "unidad": null,
      "variantes": [
        {
          "detalle": "",
          "tono": "9.1",
          "cantidad": 1.0,
          "duda": null
        }
      ],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "1l Nordika oxidante 20 vol 90",
      "cantidad": 1.0,
      "producto": "oxidante 20 vol",
      "marca": "Nordika",
      "presentacion": "1l; 90",
      "cantidad_escrita": "1l",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": "La presentación final parece decir 90; podría ser 900."
    },
    {
      "texto": "Lumine ampolla reparadora -4 cajas",
      "cantidad": 4.0,
      "producto": "ampolla reparadora",
      "marca": "Lumine",
      "presentacion": null,
      "cantidad_escrita": "4",
      "unidad": "cajas",
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Silkare masc nutricion 1k-2",
      "cantidad": 2.0,
      "producto": "masc nutricion",
      "marca": "Silkare",
      "presentacion": "1k",
      "cantidad_escrita": "2",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Kapris sh keratina .900 x2",
      "cantidad": 2.0,
      "producto": "sh keratina",
      "marca": "Kapris",
      "presentacion": ".900",
      "cantidad_escrita": "x2",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "1 Kapris sh color 300",
      "cantidad": 1.0,
      "producto": "sh color",
      "marca": "Kapris",
      "presentacion": "300",
      "cantidad_escrita": "1",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Orkidea shampoo keratina 5x1",
      "cantidad": null,
      "producto": "shampoo keratina",
      "marca": "Orkidea",
      "presentacion": "5x1",
      "cantidad_escrita": null,
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Lumine masc kerolina x1k-2",
      "cantidad": 2.0,
      "producto": "masc kerolina",
      "marca": "Lumine",
      "presentacion": "1k",
      "cantidad_escrita": "-2",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    }
  ],
  "tachados": [
    "Kapris ... x900 ... x3",
    "Texto tachado antes de «Media docena masc argan»: no se distingue.",
    "1 ... sh keratina ... x2"
  ],
  "dudas": []
}
```

</details>

<details><summary>JSON de <code>openai:gpt-6.1-terra</code></summary>

```json
{
  "legible": true,
  "tipo": "lista_pedido",
  "texto": "Pedido Normo\n2 sh keratina Nordica x 900\nKapris oxidante 20 vol x 900 (1)\nKapris tintura [tachado] 7.1 x 3\nKap... Media docena masc argan Lumine 750\nSilkaro protector Termico (7)\nUna docena spray brillo Silkaro\nFiorela ox 30 vol 900 (2)\nDuomo coloracion 9.1 (1)\n11 Nordika oxidante 20 vol 90\nLumine ampolla reparadora - 4 cajas\nSilkaro masc nutricion 1k - 2\nKapris sh keratina 900 x 2\n1 Kapris sh keratina 900 x 2\n1 Kapris sh color 300\nOrkidea Shampo keratina 5L x 1\nLumine masc keratina x 1k - 2",
  "encabezado": {
    "cliente": "Normo",
    "fecha": null,
    "otros": []
  },
  "renglones": [
    {
      "texto": "2 sh keratina Nordica x 900",
      "cantidad": 2.0,
      "producto": "sh keratina",
      "marca": "Nordica",
      "presentacion": "x 900",
      "cantidad_escrita": "2",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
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
          "duda": "El tono 7.1 puede ser 9.1."
        }
      ],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Media docena masc argan Lumine 750",
      "cantidad": 6.0,
      "producto": "masc argan",
      "marca": "Lumine",
      "presentacion": "750",
      "cantidad_escrita": "Media docena",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": "La presentación 750 puede ser 250."
    },
    {
      "texto": "Silkaro protector Termico (7)",
      "cantidad": 7.0,
      "producto": "protector Termico",
      "marca": "Silkaro",
      "presentacion": null,
      "cantidad_escrita": "(7)",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Una docena spray brillo Silkaro",
      "cantidad": 12.0,
      "producto": "spray brillo",
      "marca": "Silkaro",
      "presentacion": null,
      "cantidad_escrita": "Una docena",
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
      "texto": "Duomo coloracion 9.1 (1)",
      "cantidad": null,
      "producto": "coloracion",
      "marca": "Duomo",
      "presentacion": null,
      "cantidad_escrita": null,
      "unidad": null,
      "variantes": [
        {
          "detalle": "",
          "tono": "9.1",
          "cantidad": 1.0,
          "duda": null
        }
      ],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "11 Nordika oxidante 20 vol 90",
      "cantidad": 11.0,
      "producto": "oxidante 20 vol",
      "marca": "Nordika",
      "presentacion": "90",
      "cantidad_escrita": "11",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Lumine ampolla reparadora - 4 cajas",
      "cantidad": 4.0,
      "producto": "ampolla reparadora",
      "marca": "Lumine",
      "presentacion": null,
      "cantidad_escrita": "4",
      "unidad": "cajas",
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Silkaro masc nutricion 1k - 2",
      "cantidad": 2.0,
      "producto": "masc nutricion",
      "marca": "Silkaro",
      "presentacion": "1k",
      "cantidad_escrita": "2",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Kapris sh keratina 900 x 2",
      "cantidad": 2.0,
      "producto": "sh keratina",
      "marca": "Kapris",
      "presentacion": "900",
      "cantidad_escrita": "x 2",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "1 Kapris sh color 300",
      "cantidad": 1.0,
      "producto": "sh color",
      "marca": "Kapris",
      "presentacion": "300",
      "cantidad_escrita": "1",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Orkidea Shampo keratina 5L x 1",
      "cantidad": 1.0,
      "producto": "Shampo keratina",
      "marca": "Orkidea",
      "presentacion": "5L",
      "cantidad_escrita": "x 1",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Lumine masc keratina x 1k - 2",
      "cantidad": 2.0,
      "producto": "masc keratina",
      "marca": "Lumine",
      "presentacion": "x 1k",
      "cantidad_escrita": "2",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    }
  ],
  "tachados": [
    "1 Kapris sh keratina 900 x 2"
  ],
  "dudas": [
    "El nombre del encabezado «Normo» puede ser «Norma»."
  ]
}
```

</details>

## p06-A

Lista L03, grupo desarrollo, luz artificial, papel cuaderno rayado, 15 renglones esperados.

<img src="../../tests/fixtures/benchmark_manuscritos/fotos/p06-A.jpg" alt="Foto p06-A" width="360">

| Modelo | S (a) | S (b) | Omitidos | Errores graves | Sobrantes | Dudas | Segundos | Tokens entrada / salida | USD |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| huggingface:Qwen/Qwen3-VL-2B-Instruct | 0.08 | 0.26 | 9 | 10 | 9 | 5 | 96 | 3790 / 1809 | 0.0000 |
| huggingface:Qwen/Qwen3.5-4B | 0.11 | 0.44 | 6 | 7 | 5 | 7 | 163 | 3648 / 1331 | 0.0000 |
| mlx:mlx-community/Qwen3.5-9B-4bit | 0.39 | 0.40 | 6 | 8 | 5 | 8 | 97 | 3648 / 1772 | 0.0000 |
| openai:gpt-6-luna | 0.61 | 0.51 | 4 | 7 | 3 | 7 | 24 | 3681 / 3782 | 0.0023 |
| openai:gpt-6.1-terra | 0.78 | 0.87 | 1 | 2 | 0 | 2 | 23 | 3681 / 1642 | 0.0119 |

Lo que leyó cada modelo, en el nivel (b):

| # | Esperado | huggingface:Qwen/Qwen3-VL-2B-Instruct | huggingface:Qwen/Qwen3.5-4B | mlx:mlx-community/Qwen3.5-9B-4bit | openai:gpt-6-luna | openai:gpt-6.1-terra |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 2 sh keratina Nordika x900 | omitido | duda: - 2 around Karatina Nordika 900 | omitido | omitido | omitido |
| 2 | Kapris oxidante 20 vol x900 — (1) | duda: Kapri's oxidato 20 vol x 900 (1) | duda: - Kapri oxidate 20 vol x 90 (1) | omitido | omitido | bien: Kapris oxidante 20 vol x 900 (1) |
| 3 | Kapris tintura 7.1 x3 | duda: Kapri tintura 7.1+3 | duda: - Kapri tintura 7.1 x 3 | duda: - Kapri tintura 7.1 x3 | duda: tintura 7.1 x3 | duda: Tintura 7.1 x3 |
| 4 | media docena masc argan Lumine 250 | omitido | omitido | omitido | duda: Media crema ... argan Lumine 250 | bien: Media Docena masc argan Lumine 250 |
| 5 | Silkara protector térmico (7) | duda: Silkara Protector Termico (2) | mal (cantidad 2): - Silkara protector Termico (2) | mal (cantidad 3): - Silkara protector termico (3) | bien: Silkara protector térmico (7) | mal (cantidad 3): Silkara protector Termico (3) |
| 6 | 3 Lumine acond keratina 300 | omitido | omitido | omitido | omitido | bien: 3 Lumine acond Keratina 300 |
| 7 | Belkor ampolla reparadora 12 u | omitido | duda: - Belkor ampolla repodora 120 | duda: - Belkor ampolla repador 12 c | mal (cantidad 1): Belkor ampolla reparadora 1 c/u | bien: Belkor ampolla reparadora 12 U |
| 8 | Kapris ox 10 vol x90 — doce | mal (cantidad 1): Kapris 10 vol x 90 - doce. | bien: - Kapris x 10 vol x 90 - doce. | duda: - Kapri x 10 vol x 90 - doce. | duda: Kapris oxidante 20 vol x 90cc (1) | bien: Kapris ox 10 Vol x 90 - doce. |
| 9 | Silkara acond keratina 900 (2) | omitido | omitido | duda: - Silkara acond keratino 90c (2) | omitido | bien: Silka acond Keratina 900 - (2) |
| 10 | 2 acond keratina Nordika 900 | omitido | omitido | duda: - 2 acond Keratina Nordika 70 c | duda: 1 litro acond Keratina 900 - (2) | bien: 2 acond Keratina Nordika 900 |
| 11 | Nordika masc argan 250 (6) | duda: Nordika more organ 250b) | duda: - Nordike more organ 250s) | omitido | bien: Nordika masc argan 250 (6) | bien: Nordika masc argan 250 (6) |
| 12 | media docena acond argan Orkidea 300 | omitido | omitido | duda: - Meda docena acond argan Orkidea 300 | duda: Media crema acond argan (Orkidea) 300 | bien: Media docena acond argan Orkidea 300 |
| 13 | Fiorela coloración 8.1 x 4 | duda: Fiorella colonizion 8.1 x 4 | duda: - Fiorela colorcion 8.1 x 4 | duda: coloracion 8.1 8.1 8.1 | duda: coloración 8.1 x4 | duda: coloracion 8.1 x4 |
| 14 | Orkidea ampolla reparadora 20 u | omitido | duda: - Orkidea ampolla repodora 20 u | duda: - Orkidea ampolla repador 2 c u | mal (cantidad 2): Orkidea ampolla reparadora 2 c/u | bien: Orkidea ampolla reparadora 20 U |
| 15 | Belkor decol sachet — 10 | omitido | omitido | omitido | duda: Belkor decol sachet - 70 | bien: Belkor decol sachet - 10 |
|  | **sobra** | Podio para Abra.; Meda Domo cross argan Junina 250; 3 Lumine second Karatino 300; Belkor ampolla repodoro 120; Silka second Karatino 900 - (2); Zandor Karatino Nordika 900; Medidocin secondo organ Orkidea 300; Orkidea ampolla repodoro 20 U; Belkor decol Rochet - 70 | - Mediodocena more organ Lumine 250; - 3 Lumine around Karatin 300; - Silkara around Karatin 900 - (2); - Mediodocena around organ Orkidea 300; - Belkor decol rochet - 70 | - Kapri oxidante 20 vol x 90c (1); - Meda Docena more argan Lumine 250; - 3 Lume acond keratino 300; - Nordika more argan (50c); - Belkor decol rocket - 70 | 3 Lumbre acond Keratina 300; Kapris ox 10 Vol 90 - doce.; 2 acond Keratina Nordika 900 | - |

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

<details><summary>JSON de <code>huggingface:Qwen/Qwen3.5-4B</code></summary>

```json
{
  "legible": true,
  "tipo": "lista_pedido",
  "texto": "Pedido para Abina.\n- Kapri oxidate 20 vol x 90 (1)\n- Kapri tintura 7.1 x 3\n- Mediodocena more organ Lumine 250\n- Silkara protector Termico (2)\n- 3 Lumine around Karatin 300\n- Belkor ampolla repodora 120\n- Kapris x 10 vol x 90 - doce.\n- Silkara around Karatin 900 - (2)\n- 2 around Karatina Nordika 900\n- Nordike more organ 250s)\n- Mediodocena around organ Orkidea 300\n- Fiorela colorcion 8.1 x 4\n- Orkidea ampolla repodora 20 u\n- Belkor decol rochet - 70",
  "encabezado": {
    "cliente": "Abina",
    "fecha": null,
    "otros": [
      "FECHA: / /"
    ]
  },
  "renglones": [
    {
      "texto": "- Kapri oxidate 20 vol x 90 (1)",
      "cantidad": 1.0,
      "producto": "Kapri oxidate",
      "marca": "Kapri",
      "presentacion": "20 vol",
      "cantidad_escrita": "(1)",
      "unidad": "unidades",
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- Kapri tintura 7.1 x 3",
      "cantidad": 3.0,
      "producto": "Kapri tintura",
      "marca": "Kapri",
      "presentacion": "7.1",
      "cantidad_escrita": "(3)",
      "unidad": "unidades",
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- Mediodocena more organ Lumine 250",
      "cantidad": 6.0,
      "producto": "Mediodocena more organ",
      "marca": "Lumine",
      "presentacion": "250",
      "cantidad_escrita": null,
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- Silkara protector Termico (2)",
      "cantidad": 2.0,
      "producto": "Silkara protector Termico",
      "marca": "Silkara",
      "presentacion": null,
      "cantidad_escrita": "(2)",
      "unidad": "unidades",
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- 3 Lumine around Karatin 300",
      "cantidad": 3.0,
      "producto": "Lumine around Karatin",
      "marca": "Lumine",
      "presentacion": "300",
      "cantidad_escrita": null,
      "unidad": "unidades",
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- Belkor ampolla repodora 120",
      "cantidad": 1.0,
      "producto": "Belkor ampolla repodora",
      "marca": "Belkor",
      "presentacion": "120",
      "cantidad_escrita": null,
      "unidad": "unidades",
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- Kapris x 10 vol x 90 - doce.",
      "cantidad": 12.0,
      "producto": "Kapris",
      "marca": "Kapris",
      "presentacion": "x 10 vol x 90",
      "cantidad_escrita": null,
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- Silkara around Karatin 900 - (2)",
      "cantidad": 2.0,
      "producto": "Silkara around Karatin",
      "marca": "Silkara",
      "presentacion": "900",
      "cantidad_escrita": "(2)",
      "unidad": "unidades",
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- 2 around Karatina Nordika 900",
      "cantidad": 2.0,
      "producto": "around Karatina Nordika",
      "marca": "Nordika",
      "presentacion": "900",
      "cantidad_escrita": null,
      "unidad": "unidades",
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- Nordike more organ 250s)",
      "cantidad": 6.0,
      "producto": "Nordike more organ",
      "marca": "Nordike",
      "presentacion": "250",
      "cantidad_escrita": null,
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- Mediodocena around organ Orkidea 300",
      "cantidad": 6.0,
      "producto": "Mediodocena around organ",
      "marca": "Orkidea",
      "presentacion": "300",
      "cantidad_escrita": null,
      "unidad": "unidades",
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- Fiorela colorcion 8.1 x 4",
      "cantidad": 4.0,
      "producto": "Fiorela colorcion",
      "marca": "Fiorela",
      "presentacion": "8.1",
      "cantidad_escrita": null,
      "unidad": "unidades",
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- Orkidea ampolla repodora 20 u",
      "cantidad": 20.0,
      "producto": "Orkidea ampolla repodora",
      "marca": "Orkidea",
      "presentacion": "20",
      "cantidad_escrita": null,
      "unidad": "unidades",
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- Belkor decol rochet - 70",
      "cantidad": 1.0,
      "producto": "Belkor decol rochet",
      "marca": "Belkor",
      "presentacion": "70",
      "cantidad_escrita": null,
      "unidad": "unidades",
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

<details><summary>JSON de <code>mlx:mlx-community/Qwen3.5-9B-4bit</code></summary>

```json
{
  "legible": true,
  "tipo": "lista_pedido",
  "texto": "Pedido para Norma.\n- Kapri oxidante 20 vol x 90c (1)\n- Kapri tintura 7.1 x3\n- Meda Docena more argan Lumine 250\n- Silkara protector termico (3)\n- 3 Lume acond keratino 300\n- Belkor ampolla repador 12 c\n- Kapri x 10 vol x 90 - doce.\n- Silkara acond keratino 90c (2)\n- 2 acond Keratina Nordika 70 c\n- Nordika more argan (50c)\n- Meda docena acond argan Orkidea 300\n- Fiorela coloracion 8.1 x4\n- Orkidea ampolla repador 2 c u\n- Belkor decol rocket - 70",
  "encabezado": {
    "cliente": "Norma",
    "fecha": null,
    "otros": [
      "Pedido para"
    ]
  },
  "renglones": [
    {
      "texto": "- Kapri oxidante 20 vol x 90c (1)",
      "cantidad": 1.0,
      "producto": "oxidante",
      "marca": "Kapri",
      "presentacion": "20 vol x 90c",
      "cantidad_escrita": "(1)",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- Kapri tintura 7.1 x3",
      "cantidad": 3.0,
      "producto": "tintura",
      "marca": "Kapri",
      "presentacion": "7.1",
      "cantidad_escrita": "x3",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- Meda Docena more argan Lumine 250",
      "cantidad": null,
      "producto": "more argan",
      "marca": "Lumine",
      "presentacion": "250",
      "cantidad_escrita": null,
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- Silkara protector termico (3)",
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
      "texto": "- 3 Lume acond keratino 300",
      "cantidad": null,
      "producto": "acond keratino",
      "marca": "Lume",
      "presentacion": "300",
      "cantidad_escrita": null,
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- Belkor ampolla repador 12 c",
      "cantidad": null,
      "producto": "ampolla repador",
      "marca": "Belkor",
      "presentacion": "12 c",
      "cantidad_escrita": null,
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- Kapri x 10 vol x 90 - doce.",
      "cantidad": null,
      "producto": "vol",
      "marca": "Kapri",
      "presentacion": "x 10 vol x 90",
      "cantidad_escrita": null,
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- Silkara acond keratino 90c (2)",
      "cantidad": 2.0,
      "producto": "acond keratino",
      "marca": "Silkara",
      "presentacion": "90c",
      "cantidad_escrita": "(2)",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- 2 acond Keratina Nordika 70 c",
      "cantidad": null,
      "producto": "acond Keratina",
      "marca": "Nordika",
      "presentacion": "70 c",
      "cantidad_escrita": null,
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- Nordika more argan (50c)",
      "cantidad": null,
      "producto": "more argan",
      "marca": "Nordika",
      "presentacion": "(50c)",
      "cantidad_escrita": null,
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- Meda docena acond argan Orkidea 300",
      "cantidad": null,
      "producto": "acond argan",
      "marca": "Orkidea",
      "presentacion": "300",
      "cantidad_escrita": null,
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- Fiorela coloracion 8.1 x4",
      "cantidad": null,
      "producto": "coloracion",
      "marca": "Fiorela",
      "presentacion": "8.1",
      "cantidad_escrita": null,
      "unidad": null,
      "variantes": [
        {
          "detalle": "8.1",
          "tono": "8.1",
          "cantidad": null,
          "duda": null
        }
      ],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- Orkidea ampolla repador 2 c u",
      "cantidad": null,
      "producto": "ampolla repador",
      "marca": "Orkidea",
      "presentacion": "2 c u",
      "cantidad_escrita": null,
      "unidad": "cada_uno",
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- Belkor decol rocket - 70",
      "cantidad": null,
      "producto": "decol rocket",
      "marca": "Belkor",
      "presentacion": "- 70",
      "cantidad_escrita": null,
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

<details><summary>JSON de <code>openai:gpt-6-luna</code></summary>

```json
{
  "legible": true,
  "tipo": "lista_pedido",
  "texto": "SOLDATI\nCONECTA\nFECHA: / /\nPedido para Abona.\n- Kapris oxidante 20 vol x 90cc (1)\n- Kapris tintura 7.1 x3\n- Media crema ... argan Lumine 250\n- Silkara protector térmico (7)\n- 3 Lumbre acond Keratina 300\n- Belkor ampolla [tachado] reparadora 1 c/u\n- Kapris ox 10 Vol 90 - doce.\n- [tachado] 1 litro acond Keratina 900 - (2)\n- 2 acond Keratina Nordika 900\n- Nordika masc argan 250 (6)\n- Media crema acond argan (Orkidea) 300\n- Fiorela coloración 8.1 x4\n- Orkidea ampolla reparadora 2 c/u\n- Belkor decol sachet - 70",
  "encabezado": {
    "cliente": "Abona",
    "fecha": null,
    "otros": []
  },
  "renglones": [
    {
      "texto": "Kapris oxidante 20 vol x 90cc (1)",
      "cantidad": 1.0,
      "producto": "oxidante",
      "marca": "Kapris",
      "presentacion": "90cc",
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
      "texto": "Media crema ... argan Lumine 250",
      "cantidad": null,
      "producto": "Media crema ... argan",
      "marca": "Lumine",
      "presentacion": "250",
      "cantidad_escrita": null,
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": "La palabra después de «crema» no se distingue."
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
      "texto": "3 Lumbre acond Keratina 300",
      "cantidad": 3.0,
      "producto": "acond Keratina",
      "marca": "Lumbre",
      "presentacion": "300",
      "cantidad_escrita": "3",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Belkor ampolla [tachado] reparadora 1 c/u",
      "cantidad": 1.0,
      "producto": "ampolla reparadora",
      "marca": "Belkor",
      "presentacion": null,
      "cantidad_escrita": "1",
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
      "presentacion": "90",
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
      "presentacion": "900",
      "cantidad_escrita": "(2)",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": "El inicio podría decir «1 litro»; hay un tachado antes."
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
      "texto": "Media crema acond argan (Orkidea) 300",
      "cantidad": null,
      "producto": "Media crema acond argan",
      "marca": "Orkidea",
      "presentacion": "300",
      "cantidad_escrita": null,
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Fiorela coloración 8.1 x4",
      "cantidad": null,
      "producto": "coloración",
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
      "texto": "Orkidea ampolla reparadora 2 c/u",
      "cantidad": 2.0,
      "producto": "ampolla reparadora",
      "marca": "Orkidea",
      "presentacion": null,
      "cantidad_escrita": "2",
      "unidad": "cada_uno",
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Belkor decol sachet - 70",
      "cantidad": null,
      "producto": "decol sachet",
      "marca": "Belkor",
      "presentacion": "70",
      "cantidad_escrita": null,
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": "La palabra después de «Belkor» podría leerse de otra forma."
    }
  ],
  "tachados": [
    "Una palabra entre «ampolla» y «reparadora» en el renglón de Belkor.",
    "Un texto al inicio del renglón que dice «1 litro acond Keratina 900»."
  ],
  "dudas": []
}
```

</details>

<details><summary>JSON de <code>openai:gpt-6.1-terra</code></summary>

```json
{
  "legible": true,
  "tipo": "lista_pedido",
  "texto": "SOLDATI\nCONECTA\nFECHA: / /\nPedido para Norma.\nKapris oxidante 20 vol x 900 (1)\nKapris Tintura 7.1 x 3\nMedia Docena masc argan Lumine 250\nSilkara protector Termico (3)\n3 Lumine acond Keratina 300\nBelkor ampolla reparadora 12 U\nKapris ox 10 Vol x 90 - doce.\nSilka acond Keratina 900 - (2)\n2 acond Keratina Nordika 900\nNordika masc argan 250 (6)\nMedia docena acond argan Orkidea 300\nFiorela coloracion 8.1 x 4\nOrkidea ampolla reparadora 20 U\nBelkor decol sachet - 10",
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
      "texto": "Kapris Tintura 7.1 x 3",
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
      "duda": null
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
      "cantidad_escrita": "12",
      "unidad": "unidades",
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Kapris ox 10 Vol x 90 - doce.",
      "cantidad": 12.0,
      "producto": "ox 10 Vol",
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
      "cantidad_escrita": "20",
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

## p07-A

Lista L04, grupo desarrollo, luz artificial, papel otro, 15 renglones esperados.

<img src="../../tests/fixtures/benchmark_manuscritos/fotos/p07-A.jpg" alt="Foto p07-A" width="360">

| Modelo | S (a) | S (b) | Omitidos | Errores graves | Sobrantes | Dudas | Segundos | Tokens entrada / salida | USD |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| huggingface:Qwen/Qwen3-VL-2B-Instruct | 0.30 | 0.34 | 8 | 8 | 7 | 7 | 81 | 3990 / 1502 | 0.0000 |
| huggingface:Qwen/Qwen3.5-4B | 0.00 | 0.00 | 15 | 15 | 0 | 0 | 164 | 3848 / 1345 | 0.0000 |
| mlx:mlx-community/Qwen3.5-9B-4bit | 0.42 | 0.54 | 5 | 5 | 5 | 7 | 108 | 3848 / 1889 | 0.0000 |
| openai:gpt-6-luna | 0.66 | 0.55 | 5 | 7 | 5 | 2 | 23 | 3981 / 3576 | 0.0022 |
| openai:gpt-6.1-terra | 1.00 | 0.97 | 0 | 0 | 0 | 2 | 35 | 3981 / 2322 | 0.0156 |

Lo que leyó cada modelo, en el nivel (b):

| # | Esperado | huggingface:Qwen/Qwen3-VL-2B-Instruct | huggingface:Qwen/Qwen3.5-4B | mlx:mlx-community/Qwen3.5-9B-4bit | openai:gpt-6-luna | openai:gpt-6.1-terra |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 2 sh keratina Nordika x900 | omitido | omitido | omitido | omitido | bien: 2 sh keratina Nordica x 900 |
| 2 | Kapris oxidante 20 vol x900 — (1) | omitido | omitido | omitido | omitido | bien: Kapris oxidante 20vol x 900 - (1) |
| 3 | Kapris tintura 7.1 x3 | duda: Kapris tintura 7.1x3 | omitido | duda: tintura 7.1 7.1 x3 | duda: tintura 7.1 x3 | duda: tintura 7.1 x3 |
| 4 | media docena masc argan Lumine 250 | omitido | omitido | duda: media docena marc argan lumine 250 | duda: media docena mate argan lumine 250 | bien: media docena masc argan Lumine 250 |
| 5 | Silkara protector térmico (7) | omitido | omitido | duda: Silkara protector kimico (7) | bien: Silkara protector termico (7) | bien: Silkara protector termico (7) |
| 6 | Trevia shampoo matizador 900 (3) | omitido | omitido | omitido | omitido | bien: Trevia shampoo matizador 900 (3) |
| 7 | Orkidea óleo argan x60 — cuatro | omitido | omitido | duda: Orkidea Oles argan x 60 - cuatro | bien: Orkidea óleo argan x60 - cuatro | bien: Orkidea oleo argan x 60 - cuatro |
| 8 | 2 Fiorela serum puntas | duda: 2 Firela serum puntas | omitido | bien: 2 Fiorela serum puntas | bien: 2 Fiorela serum puntas | bien: 2 Fiorela serum puntas |
| 9 | 2 cajas Silkara ampolla reparadora | duda: 2 cajas Silkara ampolla reparadora | omitido | bien: 2 cajas Silkara ampolla reparadora | bien: 2 cajas Silkara ampolla reparadora | bien: 2 cajas Silkara ampolla reparadora |
| 10 | 1 baño de crema coco Trevia 1k | omitido | omitido | omitido | bien: 1 baño crema coco Trevia 1k | bien: 1 baño crema coco Trevia 1K |
| 11 | diez gel fijador Kapris 500 | duda: duz gel fijador kapris 500 | omitido | bien: diez gel fijador kapris 500 | bien: diez gel fijador kapris 500 | bien: diez gel fijador Kapris 500 |
| 12 | 2 Nordika tintura 5.0 | omitido | omitido | omitido | omitido | duda: tintura 5.0 x2 |
| 13 | 2 Orkidea sh color 900 | duda: 2 orkidea sh color 900 | omitido | duda: 2 orkidea sh color 900 | bien: 2 orkidea sh color 900 | bien: 2 orkidea sh color 900 |
| 14 | 1 Silkara sh keratina 900 | duda: 1 Silkara sh Keratina 900 | omitido | duda: 1 Silkara sh keratina 900 | omitido | bien: 1 Silkara sh keratina 900 |
| 15 | 10 serum puntas Orkidea | duda: 10 Serum puntas Orkidea | omitido | duda: 10 serum puntas orkidea | bien: 10 serum puntas orkidea | bien: 10 serum puntas orkidea |
|  | **sobra** | Pedido para Yorma; Media docena mate argan luminine 250; Eflora protector kumiko (4); Trena shampo matizador 300 (3); Orviva oleo argan x 80-cuatro; 1 bano crema coco frente 1K; 2 Nordika tintura 5.0 | - | 254 tintura Yorda x 900; Ka pris oxidante 200ml x 300 - (1); Trena shampoo matizador 900 (3); 1 bano crema coco trena 1K; tintura 5.0 5.0 5.0 x9 | 234 ... moda x 900; La pri oxidante 20vol x 900 -(1); Trevia shampoo matizador 300 (3); tintura 5.0 x2; 1 silkara sh keratina 300 | - |

<details><summary>JSON de <code>huggingface:Qwen/Qwen3-VL-2B-Instruct</code></summary>

```json
{
  "legible": true,
  "tipo": "lista_pedido",
  "texto": "Pedido para Yorma\n254 bote na Yorma x 900\nKapris tintura 7.1x3\nMedia docena mate argan luminine 250\nEflora protector kumiko (4)\nTrena shampo matizador 300 (3)\nOrviva oleo argan x 80-cuatro\n2 Firela serum puntas\n2 cajas Silkara ampolla reparadora\n1 bano crema coco frente 1K\nduz gel fijador kapris 500\n2 Nordika tintura 5.0\n2 orkidea sh color 900\n1 Silkara sh Keratina 900\n10 Serum puntas Orkidea",
  "encabezado": null,
  "renglones": [
    {
      "texto": "Pedido para Yorma",
      "cantidad": null,
      "producto": null,
      "marca": null,
      "presentacion": null,
      "cantidad_escrita": "254 bote na Yorma x 900",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Kapris tintura 7.1x3",
      "cantidad": null,
      "producto": null,
      "marca": null,
      "presentacion": null,
      "cantidad_escrita": "7.1x3",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Media docena mate argan luminine 250",
      "cantidad": null,
      "producto": null,
      "marca": null,
      "presentacion": null,
      "cantidad_escrita": "Media docena mate argan luminine 250",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Eflora protector kumiko (4)",
      "cantidad": null,
      "producto": null,
      "marca": null,
      "presentacion": null,
      "cantidad_escrita": "Eflora protector kumiko (4)",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Trena shampo matizador 300 (3)",
      "cantidad": null,
      "producto": null,
      "marca": null,
      "presentacion": null,
      "cantidad_escrita": "Trena shampo matizador 300 (3)",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Orviva oleo argan x 80-cuatro",
      "cantidad": null,
      "producto": null,
      "marca": null,
      "presentacion": null,
      "cantidad_escrita": "Orviva oleo argan x 80-cuatro",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "2 Firela serum puntas",
      "cantidad": null,
      "producto": null,
      "marca": null,
      "presentacion": null,
      "cantidad_escrita": "2 Firela serum puntas",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "2 cajas Silkara ampolla reparadora",
      "cantidad": null,
      "producto": null,
      "marca": null,
      "presentacion": null,
      "cantidad_escrita": "2 cajas Silkara ampolla reparadora",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "1 bano crema coco frente 1K",
      "cantidad": null,
      "producto": null,
      "marca": null,
      "presentacion": null,
      "cantidad_escrita": "1 bano crema coco frente 1K",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "duz gel fijador kapris 500",
      "cantidad": null,
      "producto": null,
      "marca": null,
      "presentacion": null,
      "cantidad_escrita": "duz gel fijador kapris 500",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "2 Nordika tintura 5.0",
      "cantidad": null,
      "producto": null,
      "marca": null,
      "presentacion": null,
      "cantidad_escrita": "2 Nordika tintura 5.0",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "2 orkidea sh color 900",
      "cantidad": null,
      "producto": null,
      "marca": null,
      "presentacion": null,
      "cantidad_escrita": "2 orkidea sh color 900",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "1 Silkara sh Keratina 900",
      "cantidad": null,
      "producto": null,
      "marca": null,
      "presentacion": null,
      "cantidad_escrita": "1 Silkara sh Keratina 900",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "10 Serum puntas Orkidea",
      "cantidad": null,
      "producto": null,
      "marca": null,
      "presentacion": null,
      "cantidad_escrita": "10 Serum puntas Orkidea",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    }
  ],
  "tachados": [
    "Kapris tintura 7.1x3"
  ],
  "dudas": []
}
```

</details>

<details><summary>JSON de <code>huggingface:Qwen/Qwen3.5-4B</code> · JSON inválido: 3 validation errors for ImagenLeida</summary>

```text
```json
{
  "legible": true,
  "tipo": "lista_pedido",
  "texto": "Pedido para Yorma\n25# boroña Yorma x 900\nLa plus oxidante 20vol x 300 - (1)\nKapris tintura 7.1 x 3\nMedia docena mare argan lumine 250\nSilkara protector termico (1)\nTrena shampoo matizador 200 (3)\nOrkidea oleo argan x 60 cuatro\n2 Fiorela serum puntas\n2 cajas Silkara ampolla reparadora\n1 bano crema coco Trena 1K\ndiez gel fijador kapris 500\n2 Nordika tintura 5.0\n2 orkidea sh color 200\n1 Silkara sh keratina 200\n10 serum puntos Orkidea",
  "encabezado": {
    "cliente": "Yorma",
    "otros": [
      "hoja 1"
    ]
  },
  "renglones": [
    {
      "texto": "25# boroña Yorma x 900",
      "producto": "boroña",
      "marca": "Yorma",
      "presentacion": "x 900",
      "cantidad_escrita": "25#",
      "cantidad": 25,
      "unidad": "unidades"
    },
    {
      "texto": "La plus oxidante 20vol x 300 - (1)",
      "producto": "oxidante",
      "marca": "La plus",
      "presentacion": "20vol",
      "cantidad_escrita": "(1)",
      "cantidad": 1,
      "unidad": "unidades"
    },
    {
      "texto": "Kapris tintura 7.1 x 3",
      "producto": "tintura",
      "marca": "Kapris",
      "presentacion": "7.1",
      "cantidad_escrita": "x 3",
      "cantidad": 3,
      "unidad": "unidades"
    },
    {
      "texto": "Media docena mare argan lumine 250",
      "producto": "mare argan",
      "marca": "lumine",
      "presentacion": "250",
      "cantidad": 6,
      "unidad": "docenas"
    },
    {
      "texto": "Silkara protector termico (1)",
      "producto": "protector termico",
      "marca": "Silkara",
      "cantidad_escrita": "(1)",
      "cantidad": 1,
      "unidad": "unidades"
    },
    {
      "texto": "Trena shampoo matizador 200 (3)",
      "producto": "shampoo matizador",
      "marca": "Trena",
      "presentacion": "200",
      "cantidad_escrita": "(3)",
      "cantidad": 3,
      "unidad": "unidades"
    },
    {
      "texto": "Orkidea oleo argan x 60 cuatro",
      "producto": "oleo argan",
      "marca": "Orkidea",
      "presentacion": "x 60",
      "cantidad": 4,
      "unidad": "cuatro"
    },
    {
      "texto": "2 Fiorela serum puntas",
      "producto": "serum puntas",
      "marca": "Fiorela",
      "cantidad": 2,
      "unidad": "unidades"
    },
    {
      "texto": "2 cajas Silkara ampolla reparadora",
      "producto": "ampolla reparadora",
      "marca": "Silkara",
      "cantidad": 2,
      "unidad": "cajas"
    },
    {
      "texto": "1 bano crema coco Trena 1K",
      "producto": "crema coco",
      "marca": "Trena",
      "presentacion": "1K",
      "cantidad": 1,
      "unidad": "bano"
    },
    {
      "texto": "diez gel fijador kapris 500",
      "producto": "gel fijador",
      "marca": "kapris",
      "presentacion": "500",
      "cantidad": 10,
      "unidad": "unidades"
    },
    {
      "texto": "2 Nordika tintura 5.0",
      "producto": "tintura",
      "marca": "Nordika",
      "presentacion": "5.0",
      "cantidad": 2,
      "unidad": "unidades"
    },
    {
      "texto": "2 orkidea sh color 200",
      "producto": "sh color",
      "marca": "orkidea",
      "presentacion": "200",
      "cantidad": 2,
      "unidad": "unidades"
    },
    {
      "texto": "1 Silkara sh keratina 200",
      "producto": "sh keratina",
      "marca": "Silkara",
      "presentacion": "200",
      "cantidad": 1,
      "unidad": "unidades"
    },
    {
      "texto": "10 serum puntos Orkidea",
      "producto": "serum puntos",
      "marca": "Orkidea",
      "cantidad": 10,
      "unidad": "unidades"
    }
  ],
  "dudas": []
}
```

```

</details>

<details><summary>JSON de <code>mlx:mlx-community/Qwen3.5-9B-4bit</code></summary>

```json
{
  "legible": true,
  "tipo": "lista_pedido",
  "texto": "Pedido para Yorma\n254 tintura Yorda x 900\nKa pris oxidante 200ml x 300 - (1)\nKapris tintura 7.1 x 3\nmedia docena marc argan lumine 250\nSilkara protector kimico (7)\nTrena shampoo matizador 900 (3)\nOrkidea Oles argan x 60 - cuatro\n2 Fiorela serum puntas\n2 cajas Silkara ampolla reparadora\n1 bano crema coco trena 1K\ndiez gel fijador kapris 500\n9 Drolipo tintura 5.0\n2 orkidea sh color 900\n1 Silkara sh keratina 900\n10 serum puntas orkidea",
  "encabezado": {
    "cliente": "Yorma",
    "fecha": null,
    "otros": []
  },
  "renglones": [
    {
      "texto": "254 tintura Yorda x 900",
      "cantidad": null,
      "producto": "tintura Yorda",
      "marca": null,
      "presentacion": "x 900",
      "cantidad_escrita": null,
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Ka pris oxidante 200ml x 300 - (1)",
      "cantidad": 1.0,
      "producto": "oxidante",
      "marca": "Ka pris",
      "presentacion": "200ml x 300",
      "cantidad_escrita": "(1)",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Kapris tintura 7.1 x 3",
      "cantidad": 3.0,
      "producto": "tintura",
      "marca": "Kapris",
      "presentacion": null,
      "cantidad_escrita": "3",
      "unidad": null,
      "variantes": [
        {
          "detalle": "7.1",
          "tono": "7.1",
          "cantidad": 3.0,
          "duda": null
        }
      ],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "media docena marc argan lumine 250",
      "cantidad": 6.0,
      "producto": "marc argan lumine",
      "marca": null,
      "presentacion": "250",
      "cantidad_escrita": null,
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Silkara protector kimico (7)",
      "cantidad": 1.0,
      "producto": "protector kimico",
      "marca": "Silkara",
      "presentacion": null,
      "cantidad_escrita": "(7)",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Trena shampoo matizador 900 (3)",
      "cantidad": 3.0,
      "producto": "shampoo matizador",
      "marca": "Trena",
      "presentacion": "900",
      "cantidad_escrita": "(3)",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Orkidea Oles argan x 60 - cuatro",
      "cantidad": null,
      "producto": "Oles argan",
      "marca": "Orkidea",
      "presentacion": "x 60",
      "cantidad_escrita": null,
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "2 Fiorela serum puntas",
      "cantidad": 2.0,
      "producto": "serum puntas",
      "marca": "Fiorela",
      "presentacion": null,
      "cantidad_escrita": "2",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "2 cajas Silkara ampolla reparadora",
      "cantidad": 2.0,
      "producto": "ampolla reparadora",
      "marca": "Silkara",
      "presentacion": null,
      "cantidad_escrita": "2 cajas",
      "unidad": "cajas",
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "1 bano crema coco trena 1K",
      "cantidad": 1.0,
      "producto": "crema coco trena",
      "marca": null,
      "presentacion": "1K",
      "cantidad_escrita": "1",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "diez gel fijador kapris 500",
      "cantidad": 10.0,
      "producto": "gel fijador kapris",
      "marca": null,
      "presentacion": "500",
      "cantidad_escrita": "10",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "9 Drolipo tintura 5.0",
      "cantidad": null,
      "producto": "tintura 5.0",
      "marca": "Drolipo",
      "presentacion": null,
      "cantidad_escrita": "9",
      "unidad": null,
      "variantes": [
        {
          "detalle": "5.0",
          "tono": "5.0",
          "cantidad": 9.0,
          "duda": null
        }
      ],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "2 orkidea sh color 900",
      "cantidad": null,
      "producto": "sh color",
      "marca": "orkidea",
      "presentacion": "900",
      "cantidad_escrita": null,
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "1 Silkara sh keratina 900",
      "cantidad": null,
      "producto": "sh keratina",
      "marca": "Silkara",
      "presentacion": "900",
      "cantidad_escrita": null,
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "10 serum puntas orkidea",
      "cantidad": null,
      "producto": "serum puntas orkidea",
      "marca": null,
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

<details><summary>JSON de <code>openai:gpt-6-luna</code></summary>

```json
{
  "legible": true,
  "tipo": "lista_pedido",
  "texto": "Pedido para Yorma\n234 ... moda x 900\nLa pri oxidante 20vol x 900 -(1)\nKapris tintura 7.1 x3\nmedia docena mate argan lumine 250\nSilkara protector termico (7)\nTrevia shampoo matizador 300 (3)\nOrkidea óleo argan x60 - cuatro\n2 Fiorela serum puntas\n2 cajas Silkara ampolla reparadora\n1 baño crema coco Trevia 1k\ndiez gel fijador kapris 500\n2 Dorfito tintura 5.0\n2 orkidea sh color 900\n1 silkara sh keratina 300\n10 serum puntas orkidea",
  "encabezado": {
    "cliente": "Yorma",
    "fecha": null,
    "otros": []
  },
  "renglones": [
    {
      "texto": "234 ... moda x 900",
      "cantidad": null,
      "producto": null,
      "marca": null,
      "presentacion": "x 900",
      "cantidad_escrita": null,
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": "El número inicial podría leerse como «2x4»; la palabra antes de «moda» no se distingue con seguridad."
    },
    {
      "texto": "La pri oxidante 20vol x 900 -(1)",
      "cantidad": 1.0,
      "producto": "oxidante",
      "marca": "La pri",
      "presentacion": "20vol x 900",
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
      "cantidad_escrita": "x3",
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
      "texto": "media docena mate argan lumine 250",
      "cantidad": 6.0,
      "producto": "mate argan",
      "marca": "lumine",
      "presentacion": "250",
      "cantidad_escrita": "media docena",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Silkara protector termico (7)",
      "cantidad": 7.0,
      "producto": "protector termico",
      "marca": "Silkara",
      "presentacion": null,
      "cantidad_escrita": "(7)",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Trevia shampoo matizador 300 (3)",
      "cantidad": 3.0,
      "producto": "shampoo matizador",
      "marca": "Trevia",
      "presentacion": "300",
      "cantidad_escrita": "(3)",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Orkidea óleo argan x60 - cuatro",
      "cantidad": 4.0,
      "producto": "óleo argan",
      "marca": "Orkidea",
      "presentacion": "x60",
      "cantidad_escrita": "cuatro",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "2 Fiorela serum puntas",
      "cantidad": 2.0,
      "producto": "serum puntas",
      "marca": "Fiorela",
      "presentacion": null,
      "cantidad_escrita": "2",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "2 cajas Silkara ampolla reparadora",
      "cantidad": 2.0,
      "producto": "ampolla reparadora",
      "marca": "Silkara",
      "presentacion": null,
      "cantidad_escrita": "2",
      "unidad": "cajas",
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "1 baño crema coco Trevia 1k",
      "cantidad": 1.0,
      "producto": "baño crema coco",
      "marca": "Trevia",
      "presentacion": "1k",
      "cantidad_escrita": "1",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "diez gel fijador kapris 500",
      "cantidad": 10.0,
      "producto": "gel fijador",
      "marca": "kapris",
      "presentacion": "500",
      "cantidad_escrita": "diez",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "2 Dorfito tintura 5.0",
      "cantidad": 2.0,
      "producto": "tintura",
      "marca": "Dorfito",
      "presentacion": null,
      "cantidad_escrita": "2",
      "unidad": null,
      "variantes": [
        {
          "detalle": "",
          "tono": "5.0",
          "cantidad": 2.0,
          "duda": null
        }
      ],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "2 orkidea sh color 900",
      "cantidad": 2.0,
      "producto": "sh color",
      "marca": "orkidea",
      "presentacion": "900",
      "cantidad_escrita": "2",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "1 silkara sh keratina 300",
      "cantidad": 1.0,
      "producto": "sh keratina",
      "marca": "silkara",
      "presentacion": "300",
      "cantidad_escrita": "1",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "10 serum puntas orkidea",
      "cantidad": 10.0,
      "producto": "serum puntas",
      "marca": "orkidea",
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

<details><summary>JSON de <code>openai:gpt-6.1-terra</code></summary>

```json
{
  "legible": true,
  "tipo": "lista_pedido",
  "texto": "Pedido para Norma\n2 sh keratina Nordica x 900\nKapris oxidante 20vol x 900 - (1)\nKapris tintura 7.1 x 3\nmedia docena masc argan Lumine 250\nSilkara protector termico (7)\nTrevia shampoo matizador 900 (3)\nOrkidea oleo argan x 60 - cuatro\n2 Fiorela serum puntas\n2 cajas Silkara ampolla reparadora\n1 baño crema coco Trevia 1K\ndiez gel fijador Kapris 500\n2 Nordika tintura 5.0\n2 orkidea sh color 900\n1 Silkara sh keratina 900\n10 serum puntas orkidea",
  "encabezado": {
    "cliente": "Norma",
    "fecha": null,
    "otros": []
  },
  "renglones": [
    {
      "texto": "2 sh keratina Nordica x 900",
      "cantidad": 2.0,
      "producto": "sh keratina",
      "marca": "Nordica",
      "presentacion": "x 900",
      "cantidad_escrita": "2",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Kapris oxidante 20vol x 900 - (1)",
      "cantidad": 1.0,
      "producto": "oxidante 20vol",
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
      "cantidad_escrita": "x 3",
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
      "texto": "Silkara protector termico (7)",
      "cantidad": 7.0,
      "producto": "protector termico",
      "marca": "Silkara",
      "presentacion": null,
      "cantidad_escrita": "(7)",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Trevia shampoo matizador 900 (3)",
      "cantidad": 3.0,
      "producto": "shampoo matizador",
      "marca": "Trevia",
      "presentacion": "900",
      "cantidad_escrita": "(3)",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Orkidea oleo argan x 60 - cuatro",
      "cantidad": 4.0,
      "producto": "oleo argan",
      "marca": "Orkidea",
      "presentacion": "x 60",
      "cantidad_escrita": "cuatro",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "2 Fiorela serum puntas",
      "cantidad": 2.0,
      "producto": "serum puntas",
      "marca": "Fiorela",
      "presentacion": null,
      "cantidad_escrita": "2",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "2 cajas Silkara ampolla reparadora",
      "cantidad": 2.0,
      "producto": "ampolla reparadora",
      "marca": "Silkara",
      "presentacion": null,
      "cantidad_escrita": "2",
      "unidad": "cajas",
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "1 baño crema coco Trevia 1K",
      "cantidad": 1.0,
      "producto": "baño crema coco",
      "marca": "Trevia",
      "presentacion": "1K",
      "cantidad_escrita": "1",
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
    },
    {
      "texto": "2 Nordika tintura 5.0",
      "cantidad": null,
      "producto": "tintura",
      "marca": "Nordika",
      "presentacion": null,
      "cantidad_escrita": "2",
      "unidad": null,
      "variantes": [
        {
          "detalle": "",
          "tono": "5.0",
          "cantidad": 2.0,
          "duda": null
        }
      ],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "2 orkidea sh color 900",
      "cantidad": 2.0,
      "producto": "sh color",
      "marca": "orkidea",
      "presentacion": "900",
      "cantidad_escrita": "2",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "1 Silkara sh keratina 900",
      "cantidad": 1.0,
      "producto": "sh keratina",
      "marca": "Silkara",
      "presentacion": "900",
      "cantidad_escrita": "1",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "10 serum puntas orkidea",
      "cantidad": 10.0,
      "producto": "serum puntas",
      "marca": "orkidea",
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

## p07-B

Lista L07, grupo desarrollo, luz artificial, papel cuaderno rayado, 15 renglones esperados.

<img src="../../tests/fixtures/benchmark_manuscritos/fotos/p07-B.jpg" alt="Foto p07-B" width="360">

| Modelo | S (a) | S (b) | Omitidos | Errores graves | Sobrantes | Dudas | Segundos | Tokens entrada / salida | USD |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| huggingface:Qwen/Qwen3-VL-2B-Instruct | 0.34 | 0.54 | 4 | 5 | 5 | 9 | 99 | 3990 / 1833 | 0.0000 |
| huggingface:Qwen/Qwen3.5-4B | 0.48 | 0.59 | 4 | 5 | 4 | 5 | 163 | 3848 / 1328 | 0.0000 |
| mlx:mlx-community/Qwen3.5-9B-4bit | 0.36 | 0.53 | 4 | 6 | 4 | 7 | 67 | 3848 / 1094 | 0.0000 |
| openai:gpt-6-luna | 0.78 | 0.81 | 2 | 2 | 2 | 3 | 26 | 3981 / 4080 | 0.0024 |
| openai:gpt-6.1-terra | 0.99 | 0.96 | 0 | 0 | 0 | 3 | 29 | 3981 / 2175 | 0.0149 |

Lo que leyó cada modelo, en el nivel (b):

| # | Esperado | huggingface:Qwen/Qwen3-VL-2B-Instruct | huggingface:Qwen/Qwen3.5-4B | mlx:mlx-community/Qwen3.5-9B-4bit | openai:gpt-6-luna | openai:gpt-6.1-terra |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 2 sh keratina Nordika x900 | duda: 9 sh Keratina Nordika x 900 | mal (cantidad 9): 9 sh Keratina Nordika x 900 | duda: 9sh Keratina Nordika x900 | bien: 2 Sh Keratina Nordika x 900 | bien: 2 Sh Keratina Nordika x 900 |
| 2 | Kapris oxidante 20 vol x900 — (1) | omitido | duda: Kapris oxidante 20 vol x 200 - (1) | omitido | duda: Kapris oxidante 20 vol x 200 - (1) | bien: Kapris oxidante 20 vol x 900 - (1) |
| 3 | Kapris tintura 7.1 x3 | duda: Kapris tintura 7.1 x 3 | duda: Kapris tintura 7.1 x 3 | omitido | duda: tintura 7.1 x3 | duda: tintura 7.1 x3 |
| 4 | media docena masc argan Lumine 250 | omitido | omitido | omitido | bien: Media docena masc argan Lumine 250 | bien: media docena masc argan lumine 250 |
| 5 | Silkara protector térmico (7) | duda: Silkara protector termico (7) | bien: Silkara protector térmico (7) | mal (cantidad 1): Silkara protector termico (7) | omitido | bien: Silkara protector térmico (7) |
| 6 | 4 Belkor sh matizador 900 | bien: 4 Selkor Sh matizador 900 | omitido | duda: 4 Belkor sh matizador 900 | bien: 4 Belkor sh matizador 900 | bien: 4 Belkor sh matizador 900 |
| 7 | 4 Brisa shampoo nutrición 5 L | duda: 4 Blisa Shampoo Nutricion S1 | duda: 4 Brisa shampo nutrición 51 | duda: 4 Blisa shampoo nutricion s1 | bien: 4 Brisa shampoo nutrición 5l | duda: 4 Brisa shampoo nutrición 5 l |
| 8 | tres serum puntas Lumine | duda: tres serum pontas Lumine | bien: tres serum puntas lumine | bien: tres serum ponta lumine | bien: Tres serum puntas Lumine | bien: tres serum puntas lumine |
| 9 | 4 protector térmico Lumine | omitido | bien: 4 protector térmico lumine | bien: 4 protector termico lumine | bien: 4 Protector térmico Lumine | bien: 4 protector térmico lumine |
| 10 | Orkidea spray brillo x250 — 3 | mal (cantidad 250): Orkidea Spray brillo x 250 -3 | bien: Orkidea spray brillo x 250 - 3 | mal (cantidad 1): Orkidea spray brillo x 250 -3 | bien: ORKIDEA spray brillo x 250 -3 | bien: ORKIDEA spray brillo x 250 - 3 |
| 11 | Montello papel aluminio 5 kg x 1 | duda: Montello papel alumino x 8 kg x 1 | bien: Papel papel aluminio x 5 kg x 1 | duda: Pentello papel aluminio x 5kg x1 | bien: Montello papel aluminio x 5kg x1 | bien: Montello papel aluminio x 5 kg x 1 |
| 12 | 2 cajas ampollas Nordika | duda: 2 cajas empellas Yordike | omitido | duda: 2 cajas ampollas yordike | omitido | bien: 2 cajas ampollas Nordika |
| 13 | Brisa acond color 900 x 2 | duda: Blisa 2 cord Color 900 x 2 | duda: Brisa color color 900 x 2 | duda: Blisa 2 cord color 900 x2 | bien: Brisa acond color 900 x2 | bien: Brisa acond color 900 x 2 |
| 14 | 3 Belkor coloración 10.1 | omitido | duda: 3 Belkor coloración no.1 | duda: 3 Belkor coloracion no.1 | duda: coloración 10.1 x3 | duda: coloración 10.1 x3 |
| 15 | Orkidea acond color 900 — 2 | duda: Orkidea second color 900 -2 | omitido | omitido | bien: Orkidea acond color 900 -2 | bien: ORKIDEA acond color 900 - 2 |
|  | **sobra** | Peso do para norma; Kefiris oxidante 50 vola 900 - (1); Media Docena Marc Zagon Wamine 250; 4 Protector termico wamine; 3 Belkor colorizado NO.1 | Media docena Marca Azul Lumine 250; 4 Belkor sh mizjador 200; 2 cajas empuellas yardike; Orkidea scrol color 200 - 2 | Kafnis oxidante 30vda 900 -(1); Kapris tinvla 7.1 x3; media docena marc 2vgn lumine 250; Orkidea acord color 900-2 | Si (??) protector térmico (7); 2 cajas ampollas cyodike | - |

<details><summary>JSON de <code>huggingface:Qwen/Qwen3-VL-2B-Instruct</code></summary>

```json
{
  "legible": true,
  "tipo": "lista_pedido",
  "texto": "Peso do para norma\n9 sh Keratina Nordika x 900\nKefiris oxidante 50 vola 900 - (1)\nKapris tintura 7.1 x 3\nMedia Docena Marc Zagon Wamine 250\nSilkara protector termico (7)\n4 Selkor Sh matizador 900\n4 Blisa Shampoo Nutricion S1\ntres serum pontas Lumine\n4 Protector termico wamine\nOrkidea Spray brillo x 250 -3\nMontello papel alumino x 8 kg x 1\n2 cajas empellas Yordike\nBlisa 2 cord Color 900 x 2\n3 Belkor colorizado NO.1\nOrkidea second color 900 -2",
  "encabezado": null,
  "renglones": [
    {
      "texto": "Peso do para norma",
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
      "texto": "9 sh Keratina Nordika x 900",
      "cantidad": 9.0,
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
      "texto": "Kefiris oxidante 50 vola 900 - (1)",
      "cantidad": 1.0,
      "producto": "Kefiris oxidante",
      "marca": "Kefiris",
      "presentacion": "50 vola 900",
      "cantidad_escrita": "50 vola 900",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Kapris tintura 7.1 x 3",
      "cantidad": 3.0,
      "producto": "Kapris tintura",
      "marca": "Kapris",
      "presentacion": "7.1 x 3",
      "cantidad_escrita": "7.1 x 3",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Media Docena Marc Zagon Wamine 250",
      "cantidad": 250.0,
      "producto": "Media Docena Marc Zagon Wamine",
      "marca": "Zagon Wamine",
      "presentacion": "250",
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
      "texto": "4 Selkor Sh matizador 900",
      "cantidad": 4.0,
      "producto": "Selkor Sh matizador",
      "marca": "Selkor",
      "presentacion": "900",
      "cantidad_escrita": "900",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "4 Blisa Shampoo Nutricion S1",
      "cantidad": 4.0,
      "producto": "Blisa Shampoo Nutricion",
      "marca": "Blisa",
      "presentacion": "S1",
      "cantidad_escrita": "S1",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "tres serum pontas Lumine",
      "cantidad": 3.0,
      "producto": "tres serum pontas Lumine",
      "marca": "Lumine",
      "presentacion": "pontas",
      "cantidad_escrita": "pontas",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "4 Protector termico wamine",
      "cantidad": 4.0,
      "producto": "Protector termico wamine",
      "marca": "wamine",
      "presentacion": "",
      "cantidad_escrita": "wamine",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Orkidea Spray brillo x 250 -3",
      "cantidad": 250.0,
      "producto": "Orkidea Spray brillo",
      "marca": "Orkidea",
      "presentacion": "x 250",
      "cantidad_escrita": "x 250",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Montello papel alumino x 8 kg x 1",
      "cantidad": 8.0,
      "producto": "Montello papel alumino",
      "marca": "Montello",
      "presentacion": "x 8 kg x 1",
      "cantidad_escrita": "x 8 kg x 1",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "2 cajas empellas Yordike",
      "cantidad": 2.0,
      "producto": "2 cajas empellas Yordike",
      "marca": "Yordike",
      "presentacion": "empellas",
      "cantidad_escrita": "empellas",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Blisa 2 cord Color 900 x 2",
      "cantidad": 2.0,
      "producto": "Blisa 2 cord Color",
      "marca": "Blisa",
      "presentacion": "Color 900",
      "cantidad_escrita": "Color 900",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "3 Belkor colorizado NO.1",
      "cantidad": 3.0,
      "producto": "Belkor colorizado",
      "marca": "Belkor",
      "presentacion": "NO.1",
      "cantidad_escrita": "NO.1",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Orkidea second color 900 -2",
      "cantidad": 2.0,
      "producto": "Orkidea second color",
      "marca": "Orkidea",
      "presentacion": "color 900",
      "cantidad_escrita": "color 900",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    }
  ],
  "tachados": [
    "Kefiris oxidante 50 vola 900 - (1)"
  ],
  "dudas": [
    "el 7 puede ser un 1"
  ]
}
```

</details>

<details><summary>JSON de <code>huggingface:Qwen/Qwen3.5-4B</code></summary>

```json
{
  "legible": true,
  "tipo": "lista_pedido",
  "texto": "Pedido para Norma\n9 sh Keratina Nordika x 900\nKapris oxidante 20 vol x 200 - (1)\nKapris tintura 7.1 x 3\nMedia docena Marca Azul Lumine 250\nSilkara protector térmico (7)\n4 Belkor sh mizjador 200\n4 Brisa shampo nutrición 51\ntres serum puntas lumine\n4 protector térmico lumine\nOrkidea spray brillo x 250 - 3\nPapel papel aluminio x 5 kg x 1\n2 cajas empuellas yardike\nBrisa color color 900 x 2\n3 Belkor coloración no.1\nOrkidea scrol color 200 - 2",
  "encabezado": {
    "cliente": "Norma",
    "fecha": null,
    "otros": [
      "HOJA 1",
      "FECHA"
    ]
  },
  "renglones": [
    {
      "texto": "9 sh Keratina Nordika x 900",
      "cantidad": 9.0,
      "producto": "sh Keratina",
      "marca": "Nordika",
      "presentacion": "x 900",
      "cantidad_escrita": "x 900",
      "unidad": "unidades",
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Kapris oxidante 20 vol x 200 - (1)",
      "cantidad": 1.0,
      "producto": "oxidante 20 vol",
      "marca": "Kapris",
      "presentacion": "x 200",
      "cantidad_escrita": "(1)",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Kapris tintura 7.1 x 3",
      "cantidad": 3.0,
      "producto": "tintura 7.1",
      "marca": "Kapris",
      "presentacion": null,
      "cantidad_escrita": "x 3",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Media docena Marca Azul Lumine 250",
      "cantidad": 6.0,
      "producto": "Marca Azul",
      "marca": "Lumine",
      "presentacion": "250",
      "cantidad_escrita": "docena",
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
      "texto": "4 Belkor sh mizjador 200",
      "cantidad": 4.0,
      "producto": "sh mizjador",
      "marca": "Belkor",
      "presentacion": "200",
      "cantidad_escrita": "4",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "4 Brisa shampo nutrición 51",
      "cantidad": 4.0,
      "producto": "shampo nutrición",
      "marca": "Brisa",
      "presentacion": "51",
      "cantidad_escrita": "4",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "tres serum puntas lumine",
      "cantidad": 3.0,
      "producto": "serum puntas",
      "marca": "lumine",
      "presentacion": null,
      "cantidad_escrita": "tres",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "4 protector térmico lumine",
      "cantidad": 4.0,
      "producto": "protector térmico",
      "marca": "lumine",
      "presentacion": null,
      "cantidad_escrita": "4",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Orkidea spray brillo x 250 - 3",
      "cantidad": 3.0,
      "producto": "spray brillo",
      "marca": "Orkidea",
      "presentacion": "x 250",
      "cantidad_escrita": "- 3",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Papel papel aluminio x 5 kg x 1",
      "cantidad": 1.0,
      "producto": "papel aluminio",
      "marca": null,
      "presentacion": "x 5 kg",
      "cantidad_escrita": "x 1",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "2 cajas empuellas yardike",
      "cantidad": 2.0,
      "producto": "empuellas",
      "marca": "yardike",
      "presentacion": null,
      "cantidad_escrita": "2",
      "unidad": "cajas",
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Brisa color color 900 x 2",
      "cantidad": 2.0,
      "producto": "color color",
      "marca": "Brisa",
      "presentacion": "900",
      "cantidad_escrita": "x 2",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "3 Belkor coloración no.1",
      "cantidad": 3.0,
      "producto": "coloración",
      "marca": "Belkor",
      "presentacion": null,
      "cantidad_escrita": "no.1",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Orkidea scrol color 200 - 2",
      "cantidad": 2.0,
      "producto": "scrol color",
      "marca": "Orkidea",
      "presentacion": "200",
      "cantidad_escrita": "- 2",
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

<details><summary>JSON de <code>mlx:mlx-community/Qwen3.5-9B-4bit</code></summary>

```json
{
  "legible": true,
  "tipo": "lista_pedido",
  "texto": "Pedido para Norma\n9sh Keratina Nordika x900\nKafnis oxidante 30vda 900 -(1)\nKapris tinvla 7.1 x3\nmedia docena marc 2vgn lumine 250\nSilkara protector termico (7)\n4 Belkor sh matizador 900\n4 Blisa shampoo nutricion s1\ntres serum ponta lumine\n4 protector termico lumine\nOrkidea spray brillo x 250 -3\nPentello papel aluminio x 5kg x1\n2 cajas ampollas yordike\nBlisa 2 cord color 900 x2\n3 Belkor coloracion no.1\nOrkidea acord color 900-2",
  "encabezado": {
    "cliente": "Norma",
    "fecha": null,
    "otros": []
  },
  "renglones": [
    {
      "texto": "9sh Keratina Nordika x900",
      "cantidad": 1.0,
      "producto": "Keratina Nordika",
      "marca": "Nordika",
      "presentacion": "x900",
      "cantidad_escrita": null,
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Kafnis oxidante 30vda 900 -(1)",
      "cantidad": 1.0,
      "producto": "oxidante 30vda",
      "marca": "Kafnis",
      "presentacion": "900",
      "cantidad_escrita": null,
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Kapris tinvla 7.1 x3",
      "cantidad": 3.0,
      "producto": "tinvla",
      "marca": "Kapris",
      "presentacion": "7.1",
      "cantidad_escrita": null,
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "media docena marc 2vgn lumine 250",
      "cantidad": 6.0,
      "producto": "marc 2vgn lumine",
      "marca": "Lumine",
      "presentacion": null,
      "cantidad_escrita": null,
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Silkara protector termico (7)",
      "cantidad": 1.0,
      "producto": "protector termico",
      "marca": "Silkara",
      "presentacion": null,
      "cantidad_escrita": null,
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "4 Belkor sh matizador 900",
      "cantidad": 4.0,
      "producto": "sh matizador",
      "marca": "Belkor",
      "presentacion": null,
      "cantidad_escrita": null,
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "4 Blisa shampoo nutricion s1",
      "cantidad": 4.0,
      "producto": "shampoo nutricion",
      "marca": "Blisa",
      "presentacion": null,
      "cantidad_escrita": null,
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "tres serum ponta lumine",
      "cantidad": 3.0,
      "producto": "serum ponta",
      "marca": "Lumine",
      "presentacion": null,
      "cantidad_escrita": null,
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "4 protector termico lumine",
      "cantidad": 4.0,
      "producto": "protector termico",
      "marca": "Lumine",
      "presentacion": null,
      "cantidad_escrita": null,
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Orkidea spray brillo x 250 -3",
      "cantidad": 1.0,
      "producto": "spray brillo",
      "marca": "Orkidea",
      "presentacion": null,
      "cantidad_escrita": null,
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Pentello papel aluminio x 5kg x1",
      "cantidad": 1.0,
      "producto": "papel aluminio",
      "marca": "Pentello",
      "presentacion": null,
      "cantidad_escrita": null,
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "2 cajas ampollas yordike",
      "cantidad": 2.0,
      "producto": "ampollas yordike",
      "marca": null,
      "presentacion": null,
      "cantidad_escrita": null,
      "unidad": "cajas",
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Blisa 2 cord color 900 x2",
      "cantidad": 2.0,
      "producto": "cord color",
      "marca": "Blisa",
      "presentacion": null,
      "cantidad_escrita": null,
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "3 Belkor coloracion no.1",
      "cantidad": 3.0,
      "producto": "coloracion",
      "marca": "Belkor",
      "presentacion": null,
      "cantidad_escrita": null,
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Orkidea acord color 900-2",
      "cantidad": 1.0,
      "producto": "acord color",
      "marca": "Orkidea",
      "presentacion": null,
      "cantidad_escrita": null,
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    }
  ],
  "tachados": [],
  "dudas": [
    "tinvla puede ser tinta",
    "marc 2vgn lumine puede ser marca 2vgn lumine",
    "shampoo nutricion s1 puede ser shampoo nutrición s1"
  ]
}
```

</details>

<details><summary>JSON de <code>openai:gpt-6-luna</code></summary>

```json
{
  "legible": true,
  "tipo": "lista_pedido",
  "texto": "HOJA N°\nFECHA\nPedido para Norma\n2 Sh Keratina Nordika x 900\nKapris oxidante 20 vol x 200 - (1)\nKapris tintura 7.1 x 3\nMedia docena masc argan Lumine 250\nSi (??) protector térmico (7)\n4 Belkor sh matizador 900\n4 Brisa shampoo nutrición 5l\nTres serum puntas Lumine\n4 Protector térmico Lumine\nORKIDEA spray brillo x 250 -3\nMontello papel aluminio x 5kg x1\n2 cajas ampollas cyodike\nBrisa acond color 900 x2\n3 Belkor coloración 10.1\nOrkidea acond color 900 -2\nNOTA",
  "encabezado": {
    "cliente": "Norma",
    "fecha": null,
    "otros": [
      "HOJA N°",
      "FECHA",
      "NOTA"
    ]
  },
  "renglones": [
    {
      "texto": "2 Sh Keratina Nordika x 900",
      "cantidad": 2.0,
      "producto": "Sh Keratina",
      "marca": "Nordika",
      "presentacion": "x 900",
      "cantidad_escrita": "2",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Kapris oxidante 20 vol x 200 - (1)",
      "cantidad": 1.0,
      "producto": "oxidante 20 vol",
      "marca": "Kapris",
      "presentacion": "x 200",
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
      "cantidad_escrita": "x 3",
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
      "texto": "Media docena masc argan Lumine 250",
      "cantidad": 6.0,
      "producto": "masc argan",
      "marca": "Lumine",
      "presentacion": "250",
      "cantidad_escrita": "Media docena",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Si (??) protector térmico (7)",
      "cantidad": 7.0,
      "producto": "protector térmico",
      "marca": null,
      "presentacion": null,
      "cantidad_escrita": "(7)",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": "El texto antes de «protector térmico» no se distingue bien; podría ser parte del nombre del producto."
    },
    {
      "texto": "4 Belkor sh matizador 900",
      "cantidad": 4.0,
      "producto": "sh matizador",
      "marca": "Belkor",
      "presentacion": "900",
      "cantidad_escrita": "4",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "4 Brisa shampoo nutrición 5l",
      "cantidad": 4.0,
      "producto": "shampoo nutrición",
      "marca": "Brisa",
      "presentacion": "5l",
      "cantidad_escrita": "4",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Tres serum puntas Lumine",
      "cantidad": 3.0,
      "producto": "serum puntas",
      "marca": "Lumine",
      "presentacion": null,
      "cantidad_escrita": "Tres",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "4 Protector térmico Lumine",
      "cantidad": 4.0,
      "producto": "Protector térmico",
      "marca": "Lumine",
      "presentacion": null,
      "cantidad_escrita": "4",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "ORKIDEA spray brillo x 250 -3",
      "cantidad": 3.0,
      "producto": "spray brillo",
      "marca": "ORKIDEA",
      "presentacion": "x 250",
      "cantidad_escrita": "-3",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Montello papel aluminio x 5kg x1",
      "cantidad": 1.0,
      "producto": "papel aluminio",
      "marca": "Montello",
      "presentacion": "x 5kg",
      "cantidad_escrita": "x1",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "2 cajas ampollas cyodike",
      "cantidad": 2.0,
      "producto": "ampollas cyodike",
      "marca": null,
      "presentacion": null,
      "cantidad_escrita": "2",
      "unidad": "cajas",
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Brisa acond color 900 x2",
      "cantidad": 2.0,
      "producto": "acond color",
      "marca": "Brisa",
      "presentacion": "900",
      "cantidad_escrita": "x2",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "3 Belkor coloración 10.1",
      "cantidad": null,
      "producto": "coloración",
      "marca": "Belkor",
      "presentacion": null,
      "cantidad_escrita": "3",
      "unidad": null,
      "variantes": [
        {
          "detalle": "",
          "tono": "10.1",
          "cantidad": 3.0,
          "duda": null
        }
      ],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Orkidea acond color 900 -2",
      "cantidad": 2.0,
      "producto": "acond color",
      "marca": "Orkidea",
      "presentacion": "900",
      "cantidad_escrita": "-2",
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
  "texto": "HOJA N°\nFECHA\nPedido para Norma\n2 Sh Keratina Nordika x 900\nKapris oxidante 20 vol x 900 - (1)\nKapris tintura 7.1 x 3\nmedia docena masc argan lumine 250\nSilkara protector térmico (7)\n4 Belkor sh matizador 900\n4 Brisa shampoo nutrición 5 l\ntres serum puntas lumine\n4 protector térmico lumine\nORKIDEA spray brillo x 250 - 3\nMontello papel aluminio x 5 kg x 1\n2 cajas ampollas Nordika\nBrisa acond color 900 x 2\n3 Belkor coloración 10.1\nORKIDEA acond color 900 - 2\nNOTA",
  "encabezado": {
    "cliente": "Norma",
    "fecha": null,
    "otros": []
  },
  "renglones": [
    {
      "texto": "2 Sh Keratina Nordika x 900",
      "cantidad": 2.0,
      "producto": "Sh Keratina",
      "marca": "Nordika",
      "presentacion": "x 900",
      "cantidad_escrita": "2",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Kapris oxidante 20 vol x 900 - (1)",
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
      "cantidad_escrita": "x 3",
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
      "texto": "media docena masc argan lumine 250",
      "cantidad": 6.0,
      "producto": "masc argan",
      "marca": "lumine",
      "presentacion": "250",
      "cantidad_escrita": "media docena",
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
      "texto": "4 Belkor sh matizador 900",
      "cantidad": 4.0,
      "producto": "sh matizador",
      "marca": "Belkor",
      "presentacion": "900",
      "cantidad_escrita": "4",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "4 Brisa shampoo nutrición 5 l",
      "cantidad": 4.0,
      "producto": "shampoo nutrición",
      "marca": "Brisa",
      "presentacion": "5 l",
      "cantidad_escrita": "4",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": "La medida 5 l podría leerse 1 l."
    },
    {
      "texto": "tres serum puntas lumine",
      "cantidad": 3.0,
      "producto": "serum puntas",
      "marca": "lumine",
      "presentacion": null,
      "cantidad_escrita": "tres",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "4 protector térmico lumine",
      "cantidad": 4.0,
      "producto": "protector térmico",
      "marca": "lumine",
      "presentacion": null,
      "cantidad_escrita": "4",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "ORKIDEA spray brillo x 250 - 3",
      "cantidad": 3.0,
      "producto": "spray brillo",
      "marca": "ORKIDEA",
      "presentacion": "x 250",
      "cantidad_escrita": "3",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Montello papel aluminio x 5 kg x 1",
      "cantidad": 1.0,
      "producto": "papel aluminio",
      "marca": "Montello",
      "presentacion": "x 5 kg",
      "cantidad_escrita": "x 1",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "2 cajas ampollas Nordika",
      "cantidad": 2.0,
      "producto": "ampollas",
      "marca": "Nordika",
      "presentacion": null,
      "cantidad_escrita": "2",
      "unidad": "cajas",
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Brisa acond color 900 x 2",
      "cantidad": 2.0,
      "producto": "acond color",
      "marca": "Brisa",
      "presentacion": "900",
      "cantidad_escrita": "x 2",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "3 Belkor coloración 10.1",
      "cantidad": null,
      "producto": "coloración",
      "marca": "Belkor",
      "presentacion": null,
      "cantidad_escrita": "3",
      "unidad": null,
      "variantes": [
        {
          "detalle": "",
          "tono": "10.1",
          "cantidad": 3.0,
          "duda": null
        }
      ],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "ORKIDEA acond color 900 - 2",
      "cantidad": 2.0,
      "producto": "acond color",
      "marca": "ORKIDEA",
      "presentacion": "900",
      "cantidad_escrita": "2",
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

## p08-A

Lista L06, grupo desarrollo, luz artificial, papel cuaderno rayado, 15 renglones esperados.

<img src="../../tests/fixtures/benchmark_manuscritos/fotos/p08-A.jpg" alt="Foto p08-A" width="360">

| Modelo | S (a) | S (b) | Omitidos | Errores graves | Sobrantes | Dudas | Segundos | Tokens entrada / salida | USD |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| huggingface:Qwen/Qwen3-VL-2B-Instruct | 0.57 | 0.82 | 1 | 1 | 2 | 7 | 121 | 4490 / 2091 | 0.0000 |
| huggingface:Qwen/Qwen3.5-4B | 0.96 | 0.92 | 0 | 0 | 0 | 6 | 187 | 4348 / 1507 | 0.0000 |
| mlx:mlx-community/Qwen3.5-9B-4bit | 0.00 | 0.00 | 15 | 15 | 0 | 0 | 131 | 4348 / 2092 | 0.0000 |
| openai:gpt-6-luna | 0.67 | 0.97 | 0 | 0 | 0 | 2 | 20 | 4521 / 3049 | 0.0020 |
| openai:gpt-6.1-terra | 1.00 | 0.97 | 0 | 0 | 0 | 2 | 24 | 4521 / 1945 | 0.0142 |

Lo que leyó cada modelo, en el nivel (b):

| # | Esperado | huggingface:Qwen/Qwen3-VL-2B-Instruct | huggingface:Qwen/Qwen3.5-4B | mlx:mlx-community/Qwen3.5-9B-4bit | openai:gpt-6-luna | openai:gpt-6.1-terra |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 2 sh keratina Nordika x900 | omitido | duda: 2 sn keratina Nordika x 900 | omitido | bien: 2 sh keratina Nordika x900 | bien: 2 sh keratina Nordika x 900 |
| 2 | Kapris oxidante 20 vol x900 — (1) | duda: Kapris oxidante 20801x900 -(1) | duda: kapris oxidante 20 vol x 900 - (1) | omitido | bien: KAPRIS oxidanto 20 vol x900 - (1) | bien: KAPRIS oxidante 20 vol x 900 - (1) |
| 3 | Kapris tintura 7.1 x3 | duda: KAPRIS TINTURA 7.1x3 | duda: kapris tintura 7.1 x 3 | omitido | duda: TINTURA 7.1 x3 | duda: Tintura 7.1 x3 |
| 4 | media docena masc argan Lumine 250 | duda: Modis Docena masc argan Lumine 250 | bien: media docena masc argan Lumine 250 | omitido | bien: media docena masc argan Lumine 250 | bien: media docena masc argan Lumine 250 |
| 5 | Silkara protector térmico (7) | duda: Silkara protoclor Termico (7) | bien: silkara protector termico (7) | omitido | bien: SILKARA protector térmico (7) | bien: SILKARA protector Térmico (7) |
| 6 | Argania oxidante 10 vol x 90 — 7 | bien: Argania oxidante 10 vol x 90 -7 | duda: argania oxidante 10 vol x 90 - 7 | omitido | bien: Argania oxidanto 10 vol x90 - 7 | bien: Argania oxidante 10 vol x 90 - 7 |
| 7 | Fiorela gel fijador x500 — 3 | bien: Fiorella Gel Fijador x500 -3 | bien: fiorela gel fijador x 500 - 3 | omitido | bien: FIORELA GEL FIJADOR x500 - 3 | bien: FIORELA GEL FIJADOR x 500 - 3 |
| 8 | Belkor protector térmico x250 — 1 | bien: Belkor protector Termico x250-1 | bien: belkor protector termico x 250 - 1 | omitido | bien: BELKOR protector térmico x250 - 1 | bien: BELKOR protector Térmico x 250 - 1 |
| 9 | Orkidea máscara keratina x250 (3) | bien: Orkidea mascara Keratina x250 (3) | bien: orkidea mascara keratina x 250 (3) | omitido | bien: ORKIDEA máscara keratina x250 (3) | bien: ORKIDEA máscara keratina x 250 (3) |
| 10 | 24 sachets decolorante Duomo | bien: 24 sachets decolorante Duomo | bien: 24 sachets decolorante Duomo | omitido | bien: 24 sachets decolorante Duomo | bien: 24 SACHETS decolorante DUOMO |
| 11 | dos Fiorela máscara nutrición 250 | bien: Dos Fiorella mascaras nutricion 250 | bien: dos fiorela mascara nutrición 250 | omitido | bien: Dos FIORELA máscara nutrición 250 | bien: DOS FIORELA máscara nutrición 250 |
| 12 | Belkor tintura 6.0 x2 | duda: Belkor Tintura 6.0 x2 | duda: belkor tintura 6.0 x 2 | omitido | duda: Tintura 6.0 x2 | duda: Tintura 6.0 x2 |
| 13 | Nordika oxidante 20 vol 900 x 4 | duda: 2 sn Karanita Nordika x900 | duda: nordika oxidante 20 vol 900 x 4 | omitido | bien: NORDIKA oxidanto 20 vol 900 x4 | bien: NORDIKA oxidante 20 Vol 900 x 4 |
| 14 | Lumine acond argan 300 x 3 | duda: Lumine acena argan 300x3 | bien: lumine acond argan 300 x 3 | omitido | bien: LUMINE acond argan 300 x3 | bien: LUMINE acond argan 300 x 3 |
| 15 | 12 u Fiorela ampolla reparadora | bien: 12 u. Fiorella ampolla reparadora | bien: 12 u. fiorela ampolla reparadora | omitido | bien: 12 u. FIORELA ampolla reparadora | bien: 12 u. FIORELA ampolla reparadora |
|  | **sobra** | PEDIDO PARA NORMAL; Hormiga oxidante 20 Vol 900x4 | - | - | - | - |

<details><summary>JSON de <code>huggingface:Qwen/Qwen3-VL-2B-Instruct</code></summary>

```json
{
  "legible": true,
  "tipo": "lista_pedido",
  "texto": "PEDIDO PARA NORMAL\n2 sn Karanita Nordika x900\nKapris oxidante 20801x900-(1)\nKAPRIS TINTURA 7.1x3\nModis Docena masc argan Lumine 250\nSilkara protoclor Termico (7)\nArgania oxidante 10 vol x 90 -7\nFiorella Gel Fijador x500 -3\nBelkor protector Termico x250-1\nOrkidea mascara Keratina x250 (3)\n24 sachets decolorante Duomo\nDos Fiorella mascaras nutricion 250\nBelkor Tintura 6.0 x2\nHormiga oxidante 20 Vol 900x4\nLumine acena argan 300x3\n12 u. Fiorella ampolla reparadora",
  "encabezado": null,
  "renglones": [
    {
      "texto": "PEDIDO PARA NORMAL",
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
      "texto": "2 sn Karanita Nordika x900",
      "cantidad": 2.0,
      "producto": "Karanita Nordika",
      "marca": "Nordika",
      "presentacion": "x900",
      "cantidad_escrita": "x900",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Kapris oxidante 20801x900 -(1)",
      "cantidad": 1.0,
      "producto": "Kapris oxidante",
      "marca": "Kapris",
      "presentacion": "20801x900",
      "cantidad_escrita": "20801x900",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "KAPRIS TINTURA 7.1x3",
      "cantidad": 3.0,
      "producto": "Kapris tintura",
      "marca": "Kapris",
      "presentacion": "7.1x3",
      "cantidad_escrita": "7.1x3",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Modis Docena masc argan Lumine 250",
      "cantidad": 1.0,
      "producto": "Modis Docena masc argan Lumine",
      "marca": "Modis",
      "presentacion": "250",
      "cantidad_escrita": "250",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Silkara protoclor Termico (7)",
      "cantidad": 7.0,
      "producto": "Silkara protoclor Termico",
      "marca": "Silkara",
      "presentacion": "(7)",
      "cantidad_escrita": "(7)",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Argania oxidante 10 vol x 90 -7",
      "cantidad": 7.0,
      "producto": "Argania oxidante",
      "marca": "Argania",
      "presentacion": "10 vol x 90",
      "cantidad_escrita": "10 vol x 90",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Fiorella Gel Fijador x500 -3",
      "cantidad": 3.0,
      "producto": "Fiorella gel fijador",
      "marca": "Fiorella",
      "presentacion": "x500",
      "cantidad_escrita": "x500",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Belkor protector Termico x250-1",
      "cantidad": 1.0,
      "producto": "Belkor protector Termico",
      "marca": "Belkor",
      "presentacion": "x250",
      "cantidad_escrita": "x250",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Orkidea mascara Keratina x250 (3)",
      "cantidad": 3.0,
      "producto": "Orkidea mascara Keratina",
      "marca": "Orkidea",
      "presentacion": "x250",
      "cantidad_escrita": "x250",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "24 sachets decolorante Duomo",
      "cantidad": 24.0,
      "producto": "sachets decolorante Duomo",
      "marca": "Duomo",
      "presentacion": null,
      "cantidad_escrita": "24 sachets",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Dos Fiorella mascaras nutricion 250",
      "cantidad": 2.0,
      "producto": "Fiorella mascaras nutricion",
      "marca": "Fiorella",
      "presentacion": "250",
      "cantidad_escrita": "250",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Belkor Tintura 6.0 x2",
      "cantidad": 2.0,
      "producto": "Belkor Tintura",
      "marca": "Belkor",
      "presentacion": "6.0",
      "cantidad_escrita": "6.0",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Hormiga oxidante 20 Vol 900x4",
      "cantidad": 4.0,
      "producto": "Hormiga oxidante",
      "marca": "Hormiga",
      "presentacion": "20 Vol 900",
      "cantidad_escrita": "20 Vol 900",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Lumine acena argan 300x3",
      "cantidad": 3.0,
      "producto": "Lumine acena argan",
      "marca": "Lumine",
      "presentacion": "300x3",
      "cantidad_escrita": "300x3",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "12 u. Fiorella ampolla reparadora",
      "cantidad": 12.0,
      "producto": "Fiorella ampolla reparadora",
      "marca": "Fiorella",
      "presentacion": "u.",
      "cantidad_escrita": "12 u.",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    }
  ],
  "tachados": [
    "2 sn Karanita Nordika x900",
    "Kapris oxidante 20801x900 -(1)",
    "KAPRIS TINTURA 7.1x3",
    "Modis Docena masc argan Lumine 250",
    "Silkara protoclor Termico (7)",
    "Argania oxidante 10 vol x 90 -7",
    "Fiorella Gel Fijador x500 -3",
    "Belkor protector Termico x250-1",
    "Orkidea mascara Keratina x250 (3)",
    "24 sachets decolorante Duomo",
    "Dos Fiorella mascaras nutricion 250",
    "Belkor Tintura 6.0 x2",
    "Hormiga oxidante 20 Vol 900x4",
    "Lumine acena argan 300x3",
    "12 u. Fiorella ampolla reparadora"
  ],
  "dudas": []
}
```

</details>

<details><summary>JSON de <code>huggingface:Qwen/Qwen3.5-4B</code></summary>

```json
{
  "legible": true,
  "tipo": "lista_pedido",
  "texto": "PEDIDO PARA NORMA\n2 sn keratina Nordika x 900\nkapris oxidante 20 vol x 900 - (1)\nkapris tintura 7.1 x 3\nmedia docena masc argan Lumine 250\nsilkara protector termico (7)\nargania oxidante 10 vol x 90 - 7\nfiorela gel fijador x 500 - 3\nbelkor protector termico x 250 - 1\norkidea mascara keratina x 250 (3)\n24 sachets decolorante Duomo\ndos fiorela mascara nutrición 250\nbelkor tintura 6.0 x 2\nnordika oxidante 20 vol 900 x 4\nlumine acond argan 300 x 3\n12 u. fiorela ampolla reparadora",
  "encabezado": {
    "cliente": "NORMA",
    "fecha": null,
    "otros": []
  },
  "renglones": [
    {
      "texto": "2 sn keratina Nordika x 900",
      "cantidad": 2.0,
      "producto": "keratina",
      "marca": "Nordika",
      "presentacion": "x 900",
      "cantidad_escrita": "x 900",
      "unidad": "unidades",
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "kapris oxidante 20 vol x 900 - (1)",
      "cantidad": 1.0,
      "producto": "oxidante",
      "marca": "Kapris",
      "presentacion": "20 vol",
      "cantidad_escrita": "x 900",
      "unidad": "unidades",
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "kapris tintura 7.1 x 3",
      "cantidad": 3.0,
      "producto": "tintura",
      "marca": "Kapris",
      "presentacion": "7.1",
      "cantidad_escrita": "x 3",
      "unidad": "unidades",
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "media docena masc argan Lumine 250",
      "cantidad": 6.0,
      "producto": "masc",
      "marca": "Argan Lumine",
      "presentacion": "250",
      "cantidad_escrita": "media docena",
      "unidad": "unidades",
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "silkara protector termico (7)",
      "cantidad": 7.0,
      "producto": "protector termico",
      "marca": "Silkara",
      "presentacion": null,
      "cantidad_escrita": "(7)",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "argania oxidante 10 vol x 90 - 7",
      "cantidad": 7.0,
      "producto": "oxidante",
      "marca": "Argania",
      "presentacion": "10 vol",
      "cantidad_escrita": "x 90",
      "unidad": "unidades",
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "fiorela gel fijador x 500 - 3",
      "cantidad": 3.0,
      "producto": "gel fijador",
      "marca": "Fiorela",
      "presentacion": "x 500",
      "cantidad_escrita": "x 500",
      "unidad": "unidades",
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "belkor protector termico x 250 - 1",
      "cantidad": 1.0,
      "producto": "protector termico",
      "marca": "Belkor",
      "presentacion": "x 250",
      "cantidad_escrita": "x 250",
      "unidad": "unidades",
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "orkidea mascara keratina x 250 (3)",
      "cantidad": 3.0,
      "producto": "mascara keratina",
      "marca": "Orkidea",
      "presentacion": "x 250",
      "cantidad_escrita": "(3)",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "24 sachets decolorante Duomo",
      "cantidad": 24.0,
      "producto": "decolorante",
      "marca": "Duomo",
      "presentacion": "sachets",
      "cantidad_escrita": "24 sachets",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "dos fiorela mascara nutrición 250",
      "cantidad": 2.0,
      "producto": "mascara nutrición",
      "marca": "Fiorela",
      "presentacion": "250",
      "cantidad_escrita": "dos",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "belkor tintura 6.0 x 2",
      "cantidad": 2.0,
      "producto": "tintura",
      "marca": "Belkor",
      "presentacion": "6.0",
      "cantidad_escrita": "x 2",
      "unidad": "unidades",
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "nordika oxidante 20 vol 900 x 4",
      "cantidad": 4.0,
      "producto": "oxidante",
      "marca": "Nordika",
      "presentacion": "20 vol",
      "cantidad_escrita": "900 x 4",
      "unidad": "unidades",
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "lumine acond argan 300 x 3",
      "cantidad": 3.0,
      "producto": "acond",
      "marca": "Argan Lumine",
      "presentacion": "300",
      "cantidad_escrita": "x 3",
      "unidad": "unidades",
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "12 u. fiorela ampolla reparadora",
      "cantidad": 12.0,
      "producto": "ampolla reparadora",
      "marca": "Fiorela",
      "presentacion": null,
      "cantidad_escrita": "12 u.",
      "unidad": "unidades",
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

<details><summary>JSON de <code>mlx:mlx-community/Qwen3.5-9B-4bit</code> · JSON inválido: 3 validation errors for ImagenLeida</summary>

```text
```json
{
  "legible": true,
  "tipo": "lista_pedido",
  "texto": "PEDIDO PARA NORMA\n2 sh Karamita Nordika x900\nKAPRIS OXIDANTE 20 VOL X 900 - (1)\nKAPRIS TINTURA 7.1 x3\nmodia docena masc argan LUMINO 250\nSILKARA PROTECTOR TERMICO (7)\nARGANIA OXIDANTE 10 VOL X 90 - 7\nFIORELA GEL FIJADOR x500 -3\nBELKOR PROTECTOR TERMICO X250-1\nORKIDEA MASCARA KERATINA x250 (3)\n24 SACHETS DECOLORANTE DUOMO\nDOS FIORELA MASCARA NUTRICION 250\nBELKOR TINTURA 6.0 x2\nNORDIKA OXIDANTE 20 VOL 900 X4\nLUMINE ACN D ARGAN 300 x3\n12 u. FIORELA AMPOLLA REPARADORA",
  "encabezado": {
    "cliente": "NORMA",
    "fecha": null,
    "otros": []
  },
  "renglones": [
    {
      "texto": "2 sh Karamita Nordika x900",
      "cantidad": 2,
      "producto": "sh Karamita Nordika",
      "marca": null,
      "presentacion": "x900",
      "cantidad_escrita": "2",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "KAPRIS OXIDANTE 20 VOL X 900 - (1)",
      "cantidad": 1,
      "producto": "OXIDANTE",
      "marca": "KAPRIS",
      "presentacion": "20 VOL X 900",
      "cantidad_escrita": "(1)",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "KAPRIS TINTURA 7.1 x3",
      "cantidad": 3,
      "producto": "TINTURA",
      "marca": "KAPRIS",
      "presentacion": null,
      "cantidad_escrita": "x3",
      "unidad": null,
      "variantes": [
        {
          "detalle": null,
          "tono": "7.1",
          "cantidad": 3,
          "duda": null
        }
      ],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "modia docena masc argan LUMINO 250",
      "cantidad": 6,
      "producto": "masc argan LUMINO",
      "marca": null,
      "presentacion": "250",
      "cantidad_escrita": "modia docena",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "SILKARA PROTECTOR TERMICO (7)",
      "cantidad": 1,
      "producto": "PROTECTOR TERMICO",
      "marca": "SILKARA",
      "presentacion": null,
      "cantidad_escrita": "(7)",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "ARGANIA OXIDANTE 10 VOL X 90 - 7",
      "cantidad": 1,
      "producto": "OXIDANTE",
      "marca": "ARGANIA",
      "presentacion": "10 VOL X 90",
      "cantidad_escrita": "- 7",
      "unidad": null,
      "variantes": [
        {
          "detalle": null,
          "tono": "7",
          "cantidad": 1,
          "duda": null
        }
      ],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "FIORELA GEL FIJADOR x500 -3",
      "cantidad": 3,
      "producto": "GEL FIJADOR",
      "marca": "FIORELA",
      "presentacion": "x500",
      "cantidad_escrita": "-3",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "BELKOR PROTECTOR TERMICO X250-1",
      "cantidad": 1,
      "producto": "PROTECTOR TERMICO",
      "marca": "BELKOR",
      "presentacion": "X250",
      "cantidad_escrita": "-1",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "ORKIDEA MASCARA KERATINA x250 (3)",
      "cantidad": 3,
      "producto": "MASCARA KERATINA",
      "marca": "ORKIDEA",
      "presentacion": "x250",
      "cantidad_escrita": "(3)",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "24 SACHETS DECOLORANTE DUOMO",
      "cantidad": 24,
      "producto": "SACHETS DECOLORANTE DUOMO",
      "marca": null,
      "presentacion": null,
      "cantidad_escrita": "24",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "DOS FIORELA MASCARA NUTRICION 250",
      "cantidad": 2,
      "producto": "FIORELA MASCARA NUTRICION",
      "marca": null,
      "presentacion": "250",
      "cantidad_escrita": "DOS",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "BELKOR TINTURA 6.0 x2",
      "cantidad": 2,
      "producto": "TINTURA",
      "marca": "BELKOR",
      "presentacion": null,
      "cantidad_escrita": "x2",
      "unidad": null,
      "variantes": [
        {
          "detalle": null,
          "tono": "6.0",
          "cantidad": 2,
          "duda": null
        }
      ],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "NORDIKA OXIDANTE 20 VOL 900 X4",
      "cantidad": 4,
      "producto": "OXIDANTE",
      "marca": "NORDIKA",
      "presentacion": "20 VOL 900",
      "cantidad_escrita": "X4",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "LUMINE ACN D ARGAN 300 x3",
      "cantidad": 3,
      "producto": "ACN D ARGAN",
      "marca": "LUMINE",
      "presentacion": "300",
      "cantidad_escrita": "x3",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "12 u. FIORELA AMPOLLA REPARADORA",
      "cantidad": 12,
      "producto": "FIORELA AMPOLLA REPARADORA",
      "marca": null,
      "presentacion": null,
      "cantidad_escrita": "12 u.",
      "unidad": "unidades",
      "variantes": [],
      "sigue_a": null,
      "duda": null
    }
  ],
  "tachados": [],
  "dudas": []
}
```
```

</details>

<details><summary>JSON de <code>openai:gpt-6-luna</code></summary>

```json
{
  "legible": true,
  "tipo": "lista_pedido",
  "texto": "PEDIDO PARA NORMA\n2 sh keratina Nordika x900\nKAPRIS oxidanto 20 vol x900 - (1)\nKAPRIS TINTURA 7.1 x3\nmedia docena masc argan Lumine 250\nSILKARA protector térmico (7)\nArgania oxidanto 10 vol x90 - 7\nFIORELA GEL FIJADOR x500 - 3\nBELKOR protector térmico x250 - 1\nORKIDEA máscara keratina x250 (3)\n24 sachets decolorante Duomo\nDos FIORELA máscara nutrición 250\nBELKOR Tintura 6.0 x2\nNORDIKA oxidanto 20 vol 900 x4\nLUMINE acond argan 300 x3\n12 u. FIORELA ampolla reparadora",
  "encabezado": {
    "cliente": "NORMA",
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
      "texto": "KAPRIS oxidanto 20 vol x900 - (1)",
      "cantidad": 1.0,
      "producto": "oxidanto",
      "marca": "KAPRIS",
      "presentacion": "20 vol x900",
      "cantidad_escrita": "(1)",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "KAPRIS TINTURA 7.1 x3",
      "cantidad": null,
      "producto": "TINTURA",
      "marca": "KAPRIS",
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
      "texto": "SILKARA protector térmico (7)",
      "cantidad": 7.0,
      "producto": "protector térmico",
      "marca": "SILKARA",
      "presentacion": null,
      "cantidad_escrita": "(7)",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Argania oxidanto 10 vol x90 - 7",
      "cantidad": 7.0,
      "producto": "oxidanto",
      "marca": "Argania",
      "presentacion": "10 vol x90",
      "cantidad_escrita": "7",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "FIORELA GEL FIJADOR x500 - 3",
      "cantidad": 3.0,
      "producto": "GEL FIJADOR",
      "marca": "FIORELA",
      "presentacion": "x500",
      "cantidad_escrita": "3",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "BELKOR protector térmico x250 - 1",
      "cantidad": 1.0,
      "producto": "protector térmico",
      "marca": "BELKOR",
      "presentacion": "x250",
      "cantidad_escrita": "1",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "ORKIDEA máscara keratina x250 (3)",
      "cantidad": 3.0,
      "producto": "máscara keratina",
      "marca": "ORKIDEA",
      "presentacion": "x250",
      "cantidad_escrita": "(3)",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "24 sachets decolorante Duomo",
      "cantidad": 24.0,
      "producto": "sachets decolorante",
      "marca": "Duomo",
      "presentacion": null,
      "cantidad_escrita": "24",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Dos FIORELA máscara nutrición 250",
      "cantidad": 2.0,
      "producto": "máscara nutrición",
      "marca": "FIORELA",
      "presentacion": "250",
      "cantidad_escrita": "Dos",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "BELKOR Tintura 6.0 x2",
      "cantidad": null,
      "producto": "Tintura",
      "marca": "BELKOR",
      "presentacion": null,
      "cantidad_escrita": null,
      "unidad": null,
      "variantes": [
        {
          "detalle": "",
          "tono": "6.0",
          "cantidad": 2.0,
          "duda": null
        }
      ],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "NORDIKA oxidanto 20 vol 900 x4",
      "cantidad": 4.0,
      "producto": "oxidanto",
      "marca": "NORDIKA",
      "presentacion": "20 vol 900",
      "cantidad_escrita": "x4",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "LUMINE acond argan 300 x3",
      "cantidad": 3.0,
      "producto": "acond argan",
      "marca": "LUMINE",
      "presentacion": "300",
      "cantidad_escrita": "x3",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "12 u. FIORELA ampolla reparadora",
      "cantidad": 12.0,
      "producto": "ampolla reparadora",
      "marca": "FIORELA",
      "presentacion": null,
      "cantidad_escrita": "12",
      "unidad": "unidades",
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
  "texto": "PEDIDO PARA NORMA\n2 sh keratina Nordika x 900\nKAPRIS oxidante 20 vol x 900 - (1)\nKAPRIS Tintura 7.1 x 3\nmedia docena masc argan Lumine 250\nSILKARA protector Térmico (7)\nArgania oxidante 10 vol x 90 - 7\nFIORELA GEL FIJADOR x 500 - 3\nBELKOR protector Térmico x 250 - 1\nORKIDEA máscara keratina x 250 (3)\n24 SACHETS decolorante DUOMO\nDOS FIORELA máscara nutrición 250\nBELKOR Tintura 6.0 x 2\nNORDIKA oxidante 20 Vol 900 x 4\nLUMINE acond argan 300 x 3\n12 u. FIORELA ampolla reparadora\nhúsares",
  "encabezado": {
    "cliente": "NORMA",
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
      "texto": "KAPRIS oxidante 20 vol x 900 - (1)",
      "cantidad": 1.0,
      "producto": "oxidante 20 vol",
      "marca": "KAPRIS",
      "presentacion": "x 900",
      "cantidad_escrita": "(1)",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "KAPRIS Tintura 7.1 x 3",
      "cantidad": null,
      "producto": "Tintura",
      "marca": "KAPRIS",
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
      "texto": "SILKARA protector Térmico (7)",
      "cantidad": 7.0,
      "producto": "protector Térmico",
      "marca": "SILKARA",
      "presentacion": null,
      "cantidad_escrita": "(7)",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Argania oxidante 10 vol x 90 - 7",
      "cantidad": 7.0,
      "producto": "oxidante 10 vol",
      "marca": "Argania",
      "presentacion": "x 90",
      "cantidad_escrita": "7",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "FIORELA GEL FIJADOR x 500 - 3",
      "cantidad": 3.0,
      "producto": "GEL FIJADOR",
      "marca": "FIORELA",
      "presentacion": "x 500",
      "cantidad_escrita": "3",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "BELKOR protector Térmico x 250 - 1",
      "cantidad": 1.0,
      "producto": "protector Térmico",
      "marca": "BELKOR",
      "presentacion": "x 250",
      "cantidad_escrita": "1",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "ORKIDEA máscara keratina x 250 (3)",
      "cantidad": 3.0,
      "producto": "máscara keratina",
      "marca": "ORKIDEA",
      "presentacion": "x 250",
      "cantidad_escrita": "(3)",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "24 SACHETS decolorante DUOMO",
      "cantidad": 24.0,
      "producto": "SACHETS decolorante",
      "marca": "DUOMO",
      "presentacion": null,
      "cantidad_escrita": "24",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "DOS FIORELA máscara nutrición 250",
      "cantidad": 2.0,
      "producto": "máscara nutrición",
      "marca": "FIORELA",
      "presentacion": "250",
      "cantidad_escrita": "DOS",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "BELKOR Tintura 6.0 x 2",
      "cantidad": null,
      "producto": "Tintura",
      "marca": "BELKOR",
      "presentacion": null,
      "cantidad_escrita": null,
      "unidad": null,
      "variantes": [
        {
          "detalle": "",
          "tono": "6.0",
          "cantidad": 2.0,
          "duda": null
        }
      ],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "NORDIKA oxidante 20 Vol 900 x 4",
      "cantidad": 4.0,
      "producto": "oxidante 20 Vol",
      "marca": "NORDIKA",
      "presentacion": "900",
      "cantidad_escrita": "x 4",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "LUMINE acond argan 300 x 3",
      "cantidad": 3.0,
      "producto": "acond argan",
      "marca": "LUMINE",
      "presentacion": "300",
      "cantidad_escrita": "x 3",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "12 u. FIORELA ampolla reparadora",
      "cantidad": 12.0,
      "producto": "ampolla reparadora",
      "marca": "FIORELA",
      "presentacion": null,
      "cantidad_escrita": "12",
      "unidad": "unidades",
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

## p14-A

Lista L24, grupo desarrollo, luz poca luz, papel otro, 15 renglones esperados.

<img src="../../tests/fixtures/benchmark_manuscritos/fotos/p14-A.jpg" alt="Foto p14-A" width="360">

| Modelo | S (a) | S (b) | Omitidos | Errores graves | Sobrantes | Dudas | Segundos | Tokens entrada / salida | USD |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| huggingface:Qwen/Qwen3-VL-2B-Instruct | 0.42 | 0.63 | 3 | 3 | 4 | 10 | 108 | 4490 / 1873 | 0.0000 |
| huggingface:Qwen/Qwen3.5-4B | 0.40 | 0.71 | 2 | 3 | 2 | 7 | 197 | 4348 / 1563 | 0.0000 |
| mlx:mlx-community/Qwen3.5-9B-4bit | 0.58 | 0.73 | 2 | 3 | 2 | 6 | 85 | 4348 / 1314 | 0.0000 |
| openai:gpt-6-luna | 0.64 | 0.95 | 0 | 0 | 0 | 4 | 18 | 4521 / 2707 | 0.0018 |
| openai:gpt-6.1-terra | 0.96 | 0.97 | 0 | 0 | 0 | 2 | 33 | 4521 / 2230 | 0.0157 |

Lo que leyó cada modelo, en el nivel (b):

| # | Esperado | huggingface:Qwen/Qwen3-VL-2B-Instruct | huggingface:Qwen/Qwen3.5-4B | mlx:mlx-community/Qwen3.5-9B-4bit | openai:gpt-6-luna | openai:gpt-6.1-terra |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 2 sh keratina Nordika x900 | bien: - 2 Sh Keratina Nordika x900 | duda: - 2 sh keratina Nordika x 900 | bien: - 2 Sh keratina Nordika x900 | bien: - 2 Sh keratina Nordika x900 | bien: 2 sh keratina Nordika x900 |
| 2 | Kapris oxidante 20 vol x900 — (1) | duda: - Kapris oxidante 20 vol x900-(1) | duda: - Kapris oxidante 20 vol x 900 - (1) | bien: - Kapris oxidante 20 vol x900 - (1) | bien: - Kapris oxidante 20 vol x900 - (1) | bien: Kapris oxidante 20 vol x900 - (1) |
| 3 | Kapris tintura 7.1 x3 | omitido | duda: - Kapris coloración 6.1 con oxidante - 1 | omitido | duda: tintura 7.1 x3 | duda: kapris tintura 7.1 x3 |
| 4 | media docena masc argan Lumine 250 | duda: - media docena masc argen lumine 250 | bien: - media docena masc argen lumine 250 | bien: - media docena masc argen lumine 250 | bien: - media docena masc argen lumine 250 | bien: media docena masc argan Lumine 250 |
| 5 | Silkara protector térmico (7) | duda: - Silkara protector termico (7) | bien: - Silkara protector térmico (7) | duda: - Silkara protector térmico (7) | bien: - Silkara protector térmico (7) | bien: Silkara protector térmico (7) |
| 6 | Orkidea spray brillo x250 — 3 | bien: - Orkidea Spray brillo x250-3 | bien: - orkidea spray brillo x 250 - 3 | bien: - Orkidea spray brillo x250 - 3 | bien: - Orkidea spray brillo x250 - 3 | bien: Orkidea spray brillo x250 - 3 |
| 7 | Silkara sh argan x900 — 2 | duda: - Silkara 8h argen x900-2 | bien: - Silkara sh argen x 900 - 2 | bien: - Silkara sh argen x900 - 2 | bien: - Silkara Sh argen x900 - 2 | bien: Silkara sh argan x900 - 2 |
| 8 | Belkor sh color 5L — 3 | omitido | duda: - Belkor sh color sl - 4,3 | omitido | bien: - Belkor sh color 5L - 3 | bien: Belkor sh color 5L - 3 |
| 9 | doce oxidante Belkor 20 vol x90 | duda: - doce oxidante Belkar 20 vol x90 | duda: - doce oxidante Belkor 20 vol x 90 | mal (cantidad 1): - doce oxidante Belkar 20 vol x90 | bien: - doce oxidante Belkor 20 vol x90 | bien: doce oxidante Belkor 20 vol x90 |
| 10 | 4 Brisa shampoo nutrición 5 L | duda: - 4 Brise Shampoo nutricion SL | bien: - 4 Brise Shampoo nutrición 5L | duda: - 4 Brise Shampoo nutrición SL | bien: - 4 Brisa shampoo nutrición 5L | bien: 4 Brise shampao nutrición 5L |
| 11 | Kapris coloración 6.1 con oxidante — 1 | duda: - Kapris coloracion 6.1 con oxidante -1 | omitido | duda: - Kapri's coloración 6.1 con oxidante - 1 | bien: coloración con oxidante 6.1 x1 | duda: Kapris coloración 6.1 con oxidante - 1 |
| 12 | Nordika baño de crema karité 1k x 2 | omitido | omitido | duda: - Nordika baño de crewe karité' 1k x2 | duda: - Nordika baño de crema lacité 1k x2 | bien: Nordica baño de crema karité 1k x2 |
| 13 | diez gel fijador Kapris 500 | duda: - diet gel fijador Kapris 500 | mal (cantidad 1): - ditz gel fijador Kapris 500 | duda: - diet gel fijador kapris 500 | duda: - diet gel fijador Kapris 500 | bien: diez gel fijador Kapris 500 |
| 14 | Fiorela sh matizador 5 L (1) | duda: - fiorela 8h matizadora 5L (1) | duda: - fiorela sh matizacolor 5L (1) | bien: - fiorela sh matizador 5 L (1) | bien: - Fiorela sh matizador 5L (1) | bien: fiorela sh matizador 5 L (1) |
| 15 | Belkor ampolla reparadora 12 u | duda: - Belkor ampolla reparadora 120 | duda: - Belkor ampolla reparadora 120 | duda: - Belkor ampolla reparadora 120 | duda: - Belkor ampolla reparadora 12U | bien: Belkor ampolla reparadora 12 U |
|  | **sobra** | Pedido para Norma; - Kapris tinture 7.1 x3; - Belkor 8h color SL -4,3; - Nordica beijo de crema lcarite 1k x2 | - kapris tinture 7.1 x 3; - Nordica beijo de creme lcarite' 1k x 2 | - kapri's tinture 7.1 x3; - Belkor sn color SL - 4, 3 | - | - |

<details><summary>JSON de <code>huggingface:Qwen/Qwen3-VL-2B-Instruct</code></summary>

```json
{
  "legible": true,
  "tipo": "lista_pedido",
  "texto": "Pedido para Norma\n- 2 Sh Keratina Nordika x900\n- Kapris oxidante 20 vol x900-(1)\n- Kapris tinture 7.1 x3\n- media docena masc argen lumine 250\n- Silkara protector termico (7)\n- Orkidea Spray brillo x250-3\n- Silkara 8h argen x900-2\n- Belkor 8h color SL -4,3\n- doce oxidante Belkar 20 vol x90\n- 4 Brise Shampoo nutricion SL\n- Kapris coloracion 6.1 con oxidante -1\n- Nordica beijo de crema lcarite 1k x2\n- diet gel fijador Kapris 500\n- fiorela 8h matizadora 5L (1)\n- Belkor ampolla reparadora 120",
  "encabezado": null,
  "renglones": [
    {
      "texto": "Pedido para Norma",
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
      "texto": "- 2 Sh Keratina Nordika x900",
      "cantidad": 2.0,
      "producto": "Sh Keratina Nordika",
      "marca": "Nordika",
      "presentacion": "x900",
      "cantidad_escrita": "x900",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- Kapris oxidante 20 vol x900-(1)",
      "cantidad": 1.0,
      "producto": "Kapris oxidante",
      "marca": "Kapris",
      "presentacion": "20 vol",
      "cantidad_escrita": "x900-(1)",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- Kapris tinture 7.1 x3",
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
      "texto": "- media docena masc argen lumine 250",
      "cantidad": 6.0,
      "producto": "media docena masc argen lumine",
      "marca": "Argen Lumine",
      "presentacion": "250",
      "cantidad_escrita": "250",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- Silkara protector termico (7)",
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
      "texto": "- Orkidea Spray brillo x250-3",
      "cantidad": 3.0,
      "producto": "Orkidea Spray brillo",
      "marca": "Orkidea",
      "presentacion": "x250",
      "cantidad_escrita": "x250-3",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- Silkara 8h argen x900-2",
      "cantidad": 2.0,
      "producto": "Silkara 8h argen",
      "marca": "Silkara",
      "presentacion": "x900",
      "cantidad_escrita": "x900-2",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- Belkor 8h color SL -4,3",
      "cantidad": 4.0,
      "producto": "Belkor 8h color",
      "marca": "Belkor",
      "presentacion": "SL",
      "cantidad_escrita": "-4,3",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- doce oxidante Belkar 20 vol x90",
      "cantidad": 90.0,
      "producto": "doce oxidante Belkar",
      "marca": "Belkar",
      "presentacion": "20 vol",
      "cantidad_escrita": "x90",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- 4 Brise Shampoo nutricion SL",
      "cantidad": 4.0,
      "producto": "Brise Shampoo nutricion",
      "marca": "Brise",
      "presentacion": "SL",
      "cantidad_escrita": "SL",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- Kapris coloracion 6.1 con oxidante -1",
      "cantidad": 1.0,
      "producto": "Kapris coloracion",
      "marca": "Kapris",
      "presentacion": "6.1 con oxidante",
      "cantidad_escrita": "-1",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- Nordica beijo de crema lcarite 1k x2",
      "cantidad": 2.0,
      "producto": "Nordica beijo de crema",
      "marca": "Nordica",
      "presentacion": "lcarite 1k",
      "cantidad_escrita": "1k x2",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- diet gel fijador Kapris 500",
      "cantidad": 500.0,
      "producto": "diet gel fijador Kapris",
      "marca": "Kapris",
      "presentacion": "500",
      "cantidad_escrita": "500",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- fiorela 8h matizadora 5L (1)",
      "cantidad": 1.0,
      "producto": "fiorela 8h matizadora",
      "marca": "Fiorela",
      "presentacion": "5L",
      "cantidad_escrita": "5L (1)",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- Belkor ampolla reparadora 120",
      "cantidad": 120.0,
      "producto": "Belkor ampolla reparadora",
      "marca": "Belkor",
      "presentacion": "120",
      "cantidad_escrita": "120",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    }
  ],
  "tachados": [
    "",
    "",
    "",
    "",
    "",
    "",
    "",
    "",
    "",
    "",
    "",
    "",
    ""
  ],
  "dudas": [
    "el 7 puede ser un 1"
  ]
}
```

</details>

<details><summary>JSON de <code>huggingface:Qwen/Qwen3.5-4B</code></summary>

```json
{
  "legible": true,
  "tipo": "lista_pedido",
  "texto": "Pedido para Norma\n- 2 sh keratina Nordika x 900\n- Kapris oxidante 20 vol x 900 - (1)\n- kapris tinture 7.1 x 3\n- media docena masc argen lumine 250\n- Silkara protector térmico (7)\n- orkidea spray brillo x 250 - 3\n- Silkara sh argen x 900 - 2\n- Belkor sh color sl - 4,3\n- doce oxidante Belkor 20 vol x 90\n- 4 Brise Shampoo nutrición 5L\n- Kapris coloración 6.1 con oxidante - 1\n- Nordica beijo de creme lcarite' 1k x 2\n- ditz gel fijador Kapris 500\n- fiorela sh matizacolor 5L (1)\n- Belkor ampolla reparadora 120",
  "encabezado": {
    "cliente": "Norma",
    "fecha": null,
    "otros": [
      "Pedido"
    ]
  },
  "renglones": [
    {
      "texto": "- 2 sh keratina Nordika x 900",
      "cantidad": 2.0,
      "producto": "keratina",
      "marca": "Nordika",
      "presentacion": "sh",
      "cantidad_escrita": "x 900",
      "unidad": "unidades",
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- Kapris oxidante 20 vol x 900 - (1)",
      "cantidad": 1.0,
      "producto": "oxidante",
      "marca": "Kapris",
      "presentacion": "20 vol",
      "cantidad_escrita": "x 900",
      "unidad": "unidades",
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- kapris tinture 7.1 x 3",
      "cantidad": 3.0,
      "producto": "tinture",
      "marca": "kapris",
      "presentacion": "7.1",
      "cantidad_escrita": "x 3",
      "unidad": "unidades",
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- media docena masc argen lumine 250",
      "cantidad": 6.0,
      "producto": "masc",
      "marca": "argen lumine",
      "presentacion": "250",
      "cantidad_escrita": "media docena",
      "unidad": "unidades",
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- Silkara protector térmico (7)",
      "cantidad": 7.0,
      "producto": "protector térmico",
      "marca": "Silkara",
      "presentacion": null,
      "cantidad_escrita": "(7)",
      "unidad": "cada_uno",
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- orkidea spray brillo x 250 - 3",
      "cantidad": 3.0,
      "producto": "spray brillo",
      "marca": "orkidea",
      "presentacion": "x 250",
      "cantidad_escrita": "- 3",
      "unidad": "unidades",
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- Silkara sh argen x 900 - 2",
      "cantidad": 2.0,
      "producto": "sh argen",
      "marca": "Silkara",
      "presentacion": "x 900",
      "cantidad_escrita": "- 2",
      "unidad": "unidades",
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- Belkor sh color sl - 4,3",
      "cantidad": 4.3,
      "producto": "sh color",
      "marca": "Belkor",
      "presentacion": "sl",
      "cantidad_escrita": "- 4,3",
      "unidad": "unidades",
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- doce oxidante Belkor 20 vol x 90",
      "cantidad": 12.0,
      "producto": "oxidante",
      "marca": "Belkor",
      "presentacion": "20 vol",
      "cantidad_escrita": "x 90",
      "unidad": "unidades",
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- 4 Brise Shampoo nutrición 5L",
      "cantidad": 4.0,
      "producto": "Shampoo nutrición",
      "marca": "Brise",
      "presentacion": "5L",
      "cantidad_escrita": "4",
      "unidad": "unidades",
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- Kapris coloración 6.1 con oxidante - 1",
      "cantidad": 1.0,
      "producto": "coloración",
      "marca": "Kapris",
      "presentacion": "6.1",
      "cantidad_escrita": "- 1",
      "unidad": "unidades",
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- Nordica beijo de creme lcarite' 1k x 2",
      "cantidad": 2.0,
      "producto": "beijo de creme",
      "marca": "Nordica",
      "presentacion": "1k",
      "cantidad_escrita": "x 2",
      "unidad": "unidades",
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- ditz gel fijador Kapris 500",
      "cantidad": 1.0,
      "producto": "gel fijador",
      "marca": "Kapris",
      "presentacion": "500",
      "cantidad_escrita": "ditz",
      "unidad": "unidades",
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- fiorela sh matizacolor 5L (1)",
      "cantidad": 1.0,
      "producto": "sh matizacolor",
      "marca": "fiorela",
      "presentacion": "5L",
      "cantidad_escrita": "(1)",
      "unidad": "unidades",
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- Belkor ampolla reparadora 120",
      "cantidad": 1.0,
      "producto": "ampolla reparadora",
      "marca": "Belkor",
      "presentacion": "120",
      "cantidad_escrita": "-",
      "unidad": "unidades",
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

<details><summary>JSON de <code>mlx:mlx-community/Qwen3.5-9B-4bit</code></summary>

```json
{
  "legible": true,
  "tipo": "lista_pedido",
  "texto": "Pedido para Norma\n- 2 Sh keratina Nordika x900\n- Kapris oxidante 20 vol x900 - (1)\n- kapri's tinture 7.1 x3\n- media docena masc argen lumine 250\n- Silkara protector térmico (7)\n- Orkidea spray brillo x250 - 3\n- Silkara sh argen x900 - 2\n- Belkor sn color SL - 4, 3\n- doce oxidante Belkar 20 vol x90\n- 4 Brise Shampoo nutrición SL\n- Kapri's coloración 6.1 con oxidante - 1\n- Nordika baño de crewe karité' 1k x2\n- diet gel fijador kapris 500\n- fiorela sh matizador 5 L (1)\n- Belkor ampolla reparadora 120",
  "encabezado": {
    "cliente": "Norma",
    "fecha": null,
    "otros": []
  },
  "renglones": [
    {
      "texto": "- 2 Sh keratina Nordika x900",
      "cantidad": 2.0,
      "producto": "Sh keratina Nordika",
      "marca": "Nordika",
      "presentacion": "x900",
      "cantidad_escrita": "2",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- Kapris oxidante 20 vol x900 - (1)",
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
      "texto": "- kapri's tinture 7.1 x3",
      "cantidad": 3.0,
      "producto": "tinture",
      "marca": "kapri's",
      "presentacion": "7.1",
      "cantidad_escrita": "x3",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- media docena masc argen lumine 250",
      "cantidad": 6.0,
      "producto": "masc argen lumine",
      "marca": "lumine",
      "presentacion": "250",
      "cantidad_escrita": null,
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- Silkara protector térmico (7)",
      "cantidad": 1.0,
      "producto": "protector térmico",
      "marca": "Silkara",
      "presentacion": null,
      "cantidad_escrita": "(7)",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": "el 7 puede ser un 1"
    },
    {
      "texto": "- Orkidea spray brillo x250 - 3",
      "cantidad": 3.0,
      "producto": "spray brillo",
      "marca": "Orkidea",
      "presentacion": "x250",
      "cantidad_escrita": "- 3",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- Silkara sh argen x900 - 2",
      "cantidad": 2.0,
      "producto": "sh argen",
      "marca": "Silkara",
      "presentacion": "x900",
      "cantidad_escrita": "- 2",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- Belkor sn color SL - 4, 3",
      "cantidad": null,
      "producto": "sn color SL",
      "marca": "Belkor",
      "presentacion": null,
      "cantidad_escrita": "- 4, 3",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- doce oxidante Belkar 20 vol x90",
      "cantidad": 1.0,
      "producto": "oxidante Belkar 20 vol",
      "marca": "Belkar",
      "presentacion": "x90",
      "cantidad_escrita": null,
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- 4 Brise Shampoo nutrición SL",
      "cantidad": 4.0,
      "producto": "Shampoo nutrición SL",
      "marca": "Brise",
      "presentacion": null,
      "cantidad_escrita": null,
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- Kapri's coloración 6.1 con oxidante - 1",
      "cantidad": null,
      "producto": "coloración 6.1 con oxidante",
      "marca": "Kapri's",
      "presentacion": null,
      "cantidad_escrita": "- 1",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- Nordika baño de crewe karité' 1k x2",
      "cantidad": 2.0,
      "producto": "baño de crewe karité'",
      "marca": "Nordika",
      "presentacion": "1k",
      "cantidad_escrita": null,
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- diet gel fijador kapris 500",
      "cantidad": null,
      "producto": "gel fijador kapris",
      "marca": "kapris",
      "presentacion": null,
      "cantidad_escrita": null,
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- fiorela sh matizador 5 L (1)",
      "cantidad": 1.0,
      "producto": "sh matizador",
      "marca": "fiorela",
      "presentacion": "5 L",
      "cantidad_escrita": "(1)",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- Belkor ampolla reparadora 120",
      "cantidad": null,
      "producto": "ampolla reparadora",
      "marca": "Belkor",
      "presentacion": null,
      "cantidad_escrita": null,
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    }
  ],
  "tachados": [],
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
  "texto": "Pedido para Norma\n- 2 Sh keratina Nordika x900\n- Kapris oxidante 20 vol x900 - (1)\n- Kapris tintura 7.1 x3\n- media docena masc argen lumine 250\n- Silkara protector térmico (7)\n- Orkidea spray brillo x250 - 3\n- Silkara Sh argen x900 - 2\n- Belkor sh color 5L - 3\n- doce oxidante Belkor 20 vol x90\n- 4 Brisa shampoo nutrición 5L\n- Kapris coloración 6.1 con oxidante - 1\n- Nordika baño de crema lacité 1k x2\n- diet gel fijador Kapris 500\n- Fiorela sh matizador 5L (1)\n- Belkor ampolla reparadora 12U",
  "encabezado": {
    "cliente": "Norma",
    "fecha": null,
    "otros": []
  },
  "renglones": [
    {
      "texto": "- 2 Sh keratina Nordika x900",
      "cantidad": 2.0,
      "producto": "Sh keratina",
      "marca": "Nordika",
      "presentacion": "x900",
      "cantidad_escrita": "2",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- Kapris oxidante 20 vol x900 - (1)",
      "cantidad": 1.0,
      "producto": "oxidante",
      "marca": "Kapris",
      "presentacion": "20 vol x900",
      "cantidad_escrita": "(1)",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- Kapris tintura 7.1 x3",
      "cantidad": null,
      "producto": "tintura",
      "marca": "Kapris",
      "presentacion": null,
      "cantidad_escrita": "x3",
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
      "texto": "- media docena masc argen lumine 250",
      "cantidad": 6.0,
      "producto": "masc argen",
      "marca": "lumine",
      "presentacion": "250",
      "cantidad_escrita": "media docena",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- Silkara protector térmico (7)",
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
      "texto": "- Orkidea spray brillo x250 - 3",
      "cantidad": 3.0,
      "producto": "spray brillo",
      "marca": "Orkidea",
      "presentacion": "x250",
      "cantidad_escrita": "3",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- Silkara Sh argen x900 - 2",
      "cantidad": 2.0,
      "producto": "Sh argen",
      "marca": "Silkara",
      "presentacion": "x900",
      "cantidad_escrita": "2",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- Belkor sh color 5L - 3",
      "cantidad": 3.0,
      "producto": "sh color",
      "marca": "Belkor",
      "presentacion": "5L",
      "cantidad_escrita": "3",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- doce oxidante Belkor 20 vol x90",
      "cantidad": 12.0,
      "producto": "oxidante",
      "marca": "Belkor",
      "presentacion": "20 vol x90",
      "cantidad_escrita": "doce",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- 4 Brisa shampoo nutrición 5L",
      "cantidad": 4.0,
      "producto": "shampoo nutrición",
      "marca": "Brisa",
      "presentacion": "5L",
      "cantidad_escrita": "4",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- Kapris coloración 6.1 con oxidante - 1",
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
      "texto": "- Nordika baño de crema lacité 1k x2",
      "cantidad": 2.0,
      "producto": "baño de crema lacité",
      "marca": "Nordika",
      "presentacion": "1k",
      "cantidad_escrita": "x2",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- diet gel fijador Kapris 500",
      "cantidad": null,
      "producto": "diet gel fijador",
      "marca": "Kapris",
      "presentacion": "500",
      "cantidad_escrita": null,
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- Fiorela sh matizador 5L (1)",
      "cantidad": 1.0,
      "producto": "sh matizador",
      "marca": "Fiorela",
      "presentacion": "5L",
      "cantidad_escrita": "(1)",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- Belkor ampolla reparadora 12U",
      "cantidad": null,
      "producto": "ampolla reparadora",
      "marca": "Belkor",
      "presentacion": "12U",
      "cantidad_escrita": null,
      "unidad": "unidades",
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
  "texto": "Pedido para Norma\n- 2 sh keratina Nordika x900\n- Kapris oxidante 20 vol x900 - (1)\n- kapris tintura 7.1 x3\n- media docena masc argan Lumine 250\n- Silkara protector térmico (7)\n- Orkidea spray brillo x250 - 3\n- Silkara sh argan x900 - 2\n- Belkor sh color 5L - 4 3\n- doce oxidante Belkor 20 vol x90\n- 4 Brise shampao nutrición 5L\n- Kapris coloración 6.1 con oxidante - 1\n- Nordica baño de crema karité 1k x2\n- diez gel fijador Kapris 500\n- fiorela sh matizador 5 L (1)\n- Belkor ampolla reparadora 12 U",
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
      "texto": "kapris tintura 7.1 x3",
      "cantidad": 3.0,
      "producto": "tintura 7.1",
      "marca": "kapris",
      "presentacion": null,
      "cantidad_escrita": "x3",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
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
      "texto": "Orkidea spray brillo x250 - 3",
      "cantidad": 3.0,
      "producto": "spray brillo",
      "marca": "Orkidea",
      "presentacion": "x250",
      "cantidad_escrita": "3",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Silkara sh argan x900 - 2",
      "cantidad": 2.0,
      "producto": "sh argan",
      "marca": "Silkara",
      "presentacion": "x900",
      "cantidad_escrita": "2",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Belkor sh color 5L - 3",
      "cantidad": 3.0,
      "producto": "sh color",
      "marca": "Belkor",
      "presentacion": "5L",
      "cantidad_escrita": "3",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "doce oxidante Belkor 20 vol x90",
      "cantidad": 12.0,
      "producto": "oxidante 20 vol",
      "marca": "Belkor",
      "presentacion": "x90",
      "cantidad_escrita": "doce",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "4 Brise shampao nutrición 5L",
      "cantidad": 4.0,
      "producto": "shampao nutrición",
      "marca": "Brise",
      "presentacion": "5L",
      "cantidad_escrita": "4",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Kapris coloración 6.1 con oxidante - 1",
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
      "texto": "Nordica baño de crema karité 1k x2",
      "cantidad": 2.0,
      "producto": "baño de crema karité",
      "marca": "Nordica",
      "presentacion": "1k",
      "cantidad_escrita": "x2",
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
    },
    {
      "texto": "fiorela sh matizador 5 L (1)",
      "cantidad": 1.0,
      "producto": "sh matizador",
      "marca": "fiorela",
      "presentacion": "5 L",
      "cantidad_escrita": "(1)",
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
      "cantidad_escrita": "12",
      "unidad": "unidades",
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
