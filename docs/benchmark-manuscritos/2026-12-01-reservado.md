# Registro de la corrida 2026-12-01-reservado

Huella del prompt: 268e151f. Modelos: `openai:gpt-6-luna`, `openai:gpt-6.1-terra`.

## Por modelo

| Modelo | Grupo | Fotos | S (a) | S (b) | Errores graves (b) | Segundos p50 | Tokens entrada / salida | USD |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| openai:gpt-6-luna | reservado | 8 | 0.792 | 0.864 | 8.6 % | 19.54 | 35748 / 26474 | 0.0168 |
| openai:gpt-6.1-terra | reservado | 8 | 0.927 | 0.951 | 2.6 % | 23.83 | 35748 / 16155 | 0.1165 |

## p03-A

Lista L04, grupo reservado, luz natural, papel hoja lisa, 15 renglones esperados.

| Modelo | S (a) | S (b) | Omitidos | Errores graves | Sobrantes | Dudas | Segundos | Tokens entrada / salida | USD |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| openai:gpt-6-luna | 0.88 | 0.89 | 1 | 1 | 1 | 2 | 19 | 4521 / 3050 | 0.0020 |
| openai:gpt-6.1-terra | 1.00 | 0.97 | 0 | 0 | 0 | 2 | 25 | 4521 / 1957 | 0.0143 |

Lo que leyó cada modelo, en el nivel (b):

| # | Esperado | openai:gpt-6-luna | openai:gpt-6.1-terra |
| --- | --- | --- | --- |
| 1 | 2 sh keratina Nordika x900 | omitido | bien: 2 sh keratina Nordika x 900 |
| 2 | Kapris oxidante 20 vol x900 — (1) | bien: Kaprio oxidante 20 vol x 900 - (1) | bien: Kapris oxidante 20 vol x 900 - (1) |
| 3 | Kapris tintura 7.1 x3 | duda: tintura 7.1 x3 | duda: tintura 7.1 x3 |
| 4 | media docena masc argan Lumine 250 | bien: media docena de Mascara argan Lumine 250 | bien: media docena de masc argan Lumine 250 |
| 5 | Silkara protector térmico (7) | bien: Silkara protector térmico (7) | bien: Silkara protector térmico (7) |
| 6 | Trevia shampoo matizador 900 (3) | bien: Trevia shampoo matizador 900 (3) | bien: Trevia shampoo matizador 900 (3) |
| 7 | Orkidea óleo argan x60 — cuatro | bien: Orkidea óleo argan x60 - cuatro | bien: Orkidea óleo argan x60 - cuatro |
| 8 | 2 Fiorela serum puntas | bien: 2 Fiorela serum puntas | bien: 2 Fiorela serum puntas |
| 9 | 2 cajas Silkara ampolla reparadora | bien: 2 cajas Silkara ampolla reparadora. | bien: 2 cajas Silkara ampolla reparadora |
| 10 | 1 baño de crema coco Trevia 1k | bien: 1 baño de crema coco Trevia 1k | bien: 1 baño de crema coco Trevia 1k |
| 11 | diez gel fijador Kapris 500 | bien: diez gel fijador Kapris 500 | bien: diez gel fijador Kapris 500 |
| 12 | 2 Nordika tintura 5.0 | duda: tintura 5.0 x2 | duda: tintura 5.0 x2 |
| 13 | 2 Orkidea sh color 900 | bien: 2 Orkidea sh color 900 | bien: 2 Orkidea sh color 900 |
| 14 | 1 Silkara sh keratina 900 | bien: 1 Silkara sh keratina 900 | bien: 1 Silkara sh keratina 900 |
| 15 | 10 serum puntas Orkidea | bien: 10 serum puntas Orkidea | bien: 10 serum puntas Orkidea |
|  | **sobra** | 2 sh Karolina. Modulo x 900 | - |

<details><summary>JSON de <code>openai:gpt-6-luna</code></summary>

```json
{
  "legible": true,
  "tipo": "lista_pedido",
  "texto": "Pedido para Choma.\n2 sh Karolina. Modulo x 900\nKaprio oxidante 20 vol x 900 - (1)\nKapris tintura 7.1 x 3\nmedia docena de Mascara argan Lumine 250\nSilkara protector térmico (7)\nTrevia shampoo matizador 900 (3)\nOrkidea óleo argan x60 - cuatro\n2 Fiorela serum puntas\n2 cajas Silkara ampolla reparadora.\n1 baño de crema coco Trevia 1k\ndiez gel fijador Kapris 500\n2 Nordika tintura 5.0\n2 Orkidea sh color 900\n1 Silkara sh keratina 900\n10 serum puntas Orkidea",
  "encabezado": {
    "cliente": "Choma",
    "fecha": null,
    "otros": []
  },
  "renglones": [
    {
      "texto": "2 sh Karolina. Modulo x 900",
      "cantidad": 2.0,
      "producto": "sh Modulo",
      "marca": "Karolina",
      "presentacion": "900",
      "cantidad_escrita": "2",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Kaprio oxidante 20 vol x 900 - (1)",
      "cantidad": 1.0,
      "producto": "oxidante 20 vol",
      "marca": "Kaprio",
      "presentacion": "900",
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
      "texto": "media docena de Mascara argan Lumine 250",
      "cantidad": 6.0,
      "producto": "Mascara argan",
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
      "texto": "2 cajas Silkara ampolla reparadora.",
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
      "texto": "1 baño de crema coco Trevia 1k",
      "cantidad": 1.0,
      "producto": "baño de crema coco",
      "marca": "Trevia",
      "presentacion": "1k",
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
      "cantidad_escrita": null,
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
      "texto": "2 Orkidea sh color 900",
      "cantidad": 2.0,
      "producto": "sh color",
      "marca": "Orkidea",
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
      "texto": "10 serum puntas Orkidea",
      "cantidad": 10.0,
      "producto": "serum puntas",
      "marca": "Orkidea",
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
  "texto": "Pedido para Norma\n2 sh keratina Nordika x 900\nKapris oxidante 20 vol x 900 - (1)\nKapris tintura 7.1 x 3\nmedia docena de masc argan Lumine 250\nSilkara protector térmico (7)\nTrevia shampoo matizador 900 (3)\nOrkidea óleo argan x60 - cuatro\n2 Fiorela serum puntas\n2 cajas Silkara ampolla reparadora\n1 baño de crema coco Trevia 1k\ndiez gel fijador Kapris 500\n2 Nordika tintura 5.0\n2 Orkidea sh color 900\n1 Silkara sh keratina 900\n10 serum puntas Orkidea",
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
      "texto": "media docena de masc argan Lumine 250",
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
      "texto": "1 baño de crema coco Trevia 1k",
      "cantidad": 1.0,
      "producto": "baño de crema coco",
      "marca": "Trevia",
      "presentacion": "1k",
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
      "texto": "2 Orkidea sh color 900",
      "cantidad": 2.0,
      "producto": "sh color",
      "marca": "Orkidea",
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
      "texto": "10 serum puntas Orkidea",
      "cantidad": 10.0,
      "producto": "serum puntas",
      "marca": "Orkidea",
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

## p04-A

Lista L02, grupo reservado, luz natural, papel hoja lisa, 15 renglones esperados.

| Modelo | S (a) | S (b) | Omitidos | Errores graves | Sobrantes | Dudas | Segundos | Tokens entrada / salida | USD |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| openai:gpt-6-luna | 0.81 | 0.93 | 0 | 0 | 0 | 5 | 21 | 4521 / 3317 | 0.0021 |
| openai:gpt-6.1-terra | 0.88 | 0.91 | 1 | 1 | 1 | 1 | 24 | 4521 / 1980 | 0.0144 |

Lo que leyó cada modelo, en el nivel (b):

| # | Esperado | openai:gpt-6-luna | openai:gpt-6.1-terra |
| --- | --- | --- | --- |
| 1 | 2 sh keratina Nordika x900 | bien: 2 sh Keratina Nordika x900 | bien: 2 sh Keratina Nordika x900 |
| 2 | Kapris oxidante 20 vol x900 — (1) | bien: Kapris oxidante 20 vol x900 - (1) | bien: Kapris oxidante 20 vol x900 - (1) |
| 3 | Kapris tintura 7.1 x3 | duda: Kapris tintura 7.1 x3 | duda: tintura 7.1 x3 |
| 4 | media docena masc argan Lumine 250 | bien: Media docena masc argan Lumine 250 | bien: Media docena masc argan Lumine 250 |
| 5 | Silkara protector térmico (7) | bien: Silkara protector térmico (7) | bien: Silkara protector térmico (7) |
| 6 | una docena spray brillo Silkara | bien: Una docena spray brillo Silkara | omitido |
| 7 | Fiorela ox 30 vol 900 (2) | duda: Fiorela ox 30 vol 100 (2) | bien: Fiorela ox 30 vol 900 (2) |
| 8 | Duomo coloración 9.1 (1) | duda: Duomo coloración 9.1 (1) | bien: coloración 9.1 x1 |
| 9 | 11 Nordika oxidante 20 vol 90 | bien: 11 Nordiska oxidante 20 vol 90 | bien: 11 Nordika oxidante 20 vol 90 |
| 10 | Lumine ampolla reparadora — 4 cajas | bien: Lumine ampoya reparadora - 4 cajas | bien: Lumine ampoya reparadora - 4 cajas |
| 11 | Silkara masc nutrición 1k — 2 | bien: Silkara masc nutrición 1/K - 2 | bien: Silkara masc nutrición 1K - 2 |
| 12 | Kapris sh keratina 900 x 2 | bien: Kapris sh Keratina 900 x2 | bien: Kapris sh Keratina 900 x2 |
| 13 | 1 Kapris sh color 300 | bien: 1 Kapris sh color 300 | bien: 1 Kapris sh color 300 |
| 14 | Orkidea shampoo keratina 5 L x 1 | duda: Orkidea shampoo keratina 5L x1 | bien: Orkidea shampoo keratina 5L x1 |
| 15 | Lumine masc keratina x1k — 2 | duda: Lumine masc Keratina 8/1K - 2 | bien: Lumine masc Keratina x1K - 2 |
|  | **sobra** | - | Una docena spray brillo Silk ara |

<details><summary>JSON de <code>openai:gpt-6-luna</code></summary>

```json
{
  "legible": true,
  "tipo": "lista_pedido",
  "texto": "Pedido para Norma:\n2 sh Keratina Nordika x900\nKapris oxidante 20 vol x900 - (1)\nKapris tintura 7.1 x3\nMedia docena masc argan Lumine 250\nSilkara protector térmico (7)\nUna docena spray brillo Silkara\nFiorela ox 30 vol 100 (2)\nDuomo coloración 9.1 (1)\n11 Nordiska oxidante 20 vol 90\nLumine ampoya reparadora - 4 cajas\nSilkara masc nutrición 1/K - 2\nKapris sh Keratina 900 x2\n1 Kapris sh color 300\nOrkidea shampoo keratina 5L x1\nLumine masc Keratina 8/1K - 2",
  "encabezado": {
    "cliente": "Norma",
    "fecha": null,
    "otros": []
  },
  "renglones": [
    {
      "texto": "2 sh Keratina Nordika x900",
      "cantidad": 2.0,
      "producto": "sh Keratina",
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
      "texto": "Kapris tintura 7.1 x3",
      "cantidad": 3.0,
      "producto": "tintura 7.1",
      "marca": "Kapris",
      "presentacion": null,
      "cantidad_escrita": "x3",
      "unidad": null,
      "variantes": [],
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
      "texto": "Una docena spray brillo Silkara",
      "cantidad": 12.0,
      "producto": "spray brillo",
      "marca": "Silkara",
      "presentacion": null,
      "cantidad_escrita": "Una docena",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Fiorela ox 30 vol 100 (2)",
      "cantidad": 2.0,
      "producto": "ox",
      "marca": "Fiorela",
      "presentacion": "30 vol 100",
      "cantidad_escrita": "(2)",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Duomo coloración 9.1 (1)",
      "cantidad": 1.0,
      "producto": "coloración 9.1",
      "marca": "Duomo",
      "presentacion": null,
      "cantidad_escrita": "(1)",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "11 Nordiska oxidante 20 vol 90",
      "cantidad": 11.0,
      "producto": "oxidante",
      "marca": "Nordiska",
      "presentacion": "20 vol 90",
      "cantidad_escrita": "11",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Lumine ampoya reparadora - 4 cajas",
      "cantidad": 4.0,
      "producto": "ampoya reparadora",
      "marca": "Lumine",
      "presentacion": null,
      "cantidad_escrita": "4",
      "unidad": "cajas",
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Silkara masc nutrición 1/K - 2",
      "cantidad": 2.0,
      "producto": "masc nutrición",
      "marca": "Silkara",
      "presentacion": "1/K",
      "cantidad_escrita": "2",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Kapris sh Keratina 900 x2",
      "cantidad": 2.0,
      "producto": "sh Keratina",
      "marca": "Kapris",
      "presentacion": "900",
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
      "texto": "Orkidea shampoo keratina 5L x1",
      "cantidad": 1.0,
      "producto": "shampoo keratina",
      "marca": "Orkidea",
      "presentacion": "5L",
      "cantidad_escrita": "x1",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": "La medida puede leerse «5/»."
    },
    {
      "texto": "Lumine masc Keratina 8/1K - 2",
      "cantidad": 2.0,
      "producto": "masc Keratina",
      "marca": "Lumine",
      "presentacion": "8/1K",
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

<details><summary>JSON de <code>openai:gpt-6.1-terra</code></summary>

```json
{
  "legible": true,
  "tipo": "lista_pedido",
  "texto": "Pedido Para Norma.\n2 sh Keratina Nordika x900\nKapris oxidante 20 vol x900 - (1)\nKapris tintura 7.1 x3\nMedia docena masc argan Lumine 250\nSilkara protector térmico (7)\nUna docena spray brillo Silk ara\nFiorela ox 30 vol 900 (2)\nDuomo coloración 9.1 (1)\n11 Nordika oxidante 20 vol 90\nLumine ampoya reparadora - 4 cajas\nSilkara masc nutrición 1K - 2\nKapris sh Keratina 900 x2\n1 Kapris sh color 300\nOrkidea shampoo keratina 5L x1\nLumine masc Keratina x1K - 2",
  "encabezado": {
    "cliente": "Norma",
    "fecha": null,
    "otros": []
  },
  "renglones": [
    {
      "texto": "2 sh Keratina Nordika x900",
      "cantidad": 2.0,
      "producto": "sh Keratina",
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
      "texto": "Una docena spray brillo Silk ara",
      "cantidad": 12.0,
      "producto": "spray brillo",
      "marca": "Silk ara",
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
      "texto": "Duomo coloración 9.1 (1)",
      "cantidad": null,
      "producto": "coloración",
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
      "texto": "Lumine ampoya reparadora - 4 cajas",
      "cantidad": 4.0,
      "producto": "ampoya reparadora",
      "marca": "Lumine",
      "presentacion": null,
      "cantidad_escrita": "4",
      "unidad": "cajas",
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Silkara masc nutrición 1K - 2",
      "cantidad": 2.0,
      "producto": "masc nutrición",
      "marca": "Silkara",
      "presentacion": "1K",
      "cantidad_escrita": "2",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Kapris sh Keratina 900 x2",
      "cantidad": 2.0,
      "producto": "sh Keratina",
      "marca": "Kapris",
      "presentacion": "900",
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
      "texto": "Orkidea shampoo keratina 5L x1",
      "cantidad": 1.0,
      "producto": "shampoo keratina",
      "marca": "Orkidea",
      "presentacion": "5L",
      "cantidad_escrita": "x1",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Lumine masc Keratina x1K - 2",
      "cantidad": 2.0,
      "producto": "masc Keratina",
      "marca": "Lumine",
      "presentacion": "x1K",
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

## p05-A

Lista L10, grupo reservado, luz natural, papel hoja lisa, 15 renglones esperados.

| Modelo | S (a) | S (b) | Omitidos | Errores graves | Sobrantes | Dudas | Segundos | Tokens entrada / salida | USD |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| openai:gpt-6-luna | 0.88 | 0.96 | 0 | 0 | 0 | 3 | 20 | 4521 / 3186 | 0.0020 |
| openai:gpt-6.1-terra | 0.88 | 0.96 | 0 | 0 | 0 | 3 | 22 | 4521 / 1850 | 0.0138 |

Lo que leyó cada modelo, en el nivel (b):

| # | Esperado | openai:gpt-6-luna | openai:gpt-6.1-terra |
| --- | --- | --- | --- |
| 1 | 2 sh keratina Nordika x900 | bien: 2 sh Keratina nordika x 900 | bien: 2 sh Keratina nordika x 900 |
| 2 | Kapris oxidante 20 vol x900 — (1) | bien: Kapris oxidante 20 vol x 900 -(1) | bien: Kapris oxidante 20 vol x 900 - (1) |
| 3 | Kapris tintura 7.1 x3 | duda: Tintura 7.1 x3 | duda: Tintura 7.1 x3 |
| 4 | media docena masc argan Lumine 250 | bien: media docena masc argan lumine 250 | bien: media docena masc argan lumine 250 |
| 5 | Silkara protector térmico (7) | bien: Silkara protector térmico (7) | bien: Silkara protector térmico (7) |
| 6 | cuatro Silkara sh matizador 300 | bien: cuatro Silkaro sh matizador 300 | bien: cuatro silk ar a sh matizador 300 |
| 7 | 2 cajas Silkara ampolla reparadora | bien: 2 cajas Silkara ampolla reparadora | bien: 2 cajas silk ara ampolla reparadora |
| 8 | 3 Kapris acond keratina 900 | bien: 3 kapris acond keratina x 900 | bien: 3 kapris acond keratina x 900 |
| 9 | 6 ox 40 vol Duomo x900 | bien: 6 ox 40 vol Duomo x 900 | bien: 6 ox 40 vol Duomo x 900 |
| 10 | 1 capa de corte Montello | duda: 1 caja de corte montello | duda: 1 caja de corte montello |
| 11 | 1 Fiorela sh nutrición 5 L | bien: 1 fiorela sh nutrición 5L | bien: 1 fiorela sh nutrición 5 L |
| 12 | Nordika baño de crema karité 1k x 2 | bien: Nordika baño de crema karité 1k x 2 | bien: nordika baño de crema karité 1k x 2 |
| 13 | Fiorela sh matizador 5 L (1) | bien: fiorela sh matizador 5L (1) | bien: fiorella sh matizador 5 L (1) |
| 14 | Fiorela coloración 8.1 x 4 | duda: coloración 8.1 x4 | duda: coloración 8.1 x4 |
| 15 | Brisa sh nutrición 900 (5) | bien: Brisa sh nutrición 900 (5) | bien: Brisa sh nutrición 900 (5) |
|  | **sobra** | - | - |

<details><summary>JSON de <code>openai:gpt-6-luna</code></summary>

```json
{
  "legible": true,
  "tipo": "lista_pedido",
  "texto": "Pedido para Norma\n2 sh Keratina nordika x 900\nKapris oxidante 20 vol x 900 -(1)\nkapris Tintura 7.1 x 3\nmedia docena masc argan lumine 250\nSilkara protector térmico (7)\ncuatro Silkaro sh matizador 300\n2 cajas Silkara ampolla reparadora\n3 kapris acond keratina x 900\n6 ox 40 vol Duomo x 900\n1 caja de corte montello\n1 fiorela sh nutrición 5L\nNordika baño de crema karité 1k x 2\nfiorela sh matizador 5L (1)\nFiorela coloración 8.1 x 4\nBrisa sh nutrición 900 (5)",
  "encabezado": {
    "cliente": "Norma",
    "fecha": null,
    "otros": []
  },
  "renglones": [
    {
      "texto": "2 sh Keratina nordika x 900",
      "cantidad": 2.0,
      "producto": "sh Keratina",
      "marca": "nordika",
      "presentacion": "900",
      "cantidad_escrita": "2",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Kapris oxidante 20 vol x 900 -(1)",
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
      "texto": "kapris Tintura 7.1 x 3",
      "cantidad": null,
      "producto": "Tintura",
      "marca": "kapris",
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
      "texto": "cuatro Silkaro sh matizador 300",
      "cantidad": 4.0,
      "producto": "sh matizador",
      "marca": "Silkaro",
      "presentacion": "300",
      "cantidad_escrita": "cuatro",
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
      "texto": "3 kapris acond keratina x 900",
      "cantidad": 3.0,
      "producto": "acond keratina",
      "marca": "kapris",
      "presentacion": "900",
      "cantidad_escrita": "3",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "6 ox 40 vol Duomo x 900",
      "cantidad": 6.0,
      "producto": "ox 40 vol",
      "marca": "Duomo",
      "presentacion": "900",
      "cantidad_escrita": "6",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "1 caja de corte montello",
      "cantidad": 1.0,
      "producto": "corte",
      "marca": "montello",
      "presentacion": null,
      "cantidad_escrita": "1",
      "unidad": "cajas",
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "1 fiorela sh nutrición 5L",
      "cantidad": 1.0,
      "producto": "sh nutrición",
      "marca": "fiorela",
      "presentacion": "5L",
      "cantidad_escrita": "1",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Nordika baño de crema karité 1k x 2",
      "cantidad": 2.0,
      "producto": "baño de crema karité",
      "marca": "Nordika",
      "presentacion": "1k",
      "cantidad_escrita": "x 2",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "fiorela sh matizador 5L (1)",
      "cantidad": 1.0,
      "producto": "sh matizador",
      "marca": "fiorela",
      "presentacion": "5L",
      "cantidad_escrita": "(1)",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Fiorela coloración 8.1 x 4",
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
      "texto": "Brisa sh nutrición 900 (5)",
      "cantidad": 5.0,
      "producto": "sh nutrición",
      "marca": "Brisa",
      "presentacion": "900",
      "cantidad_escrita": "(5)",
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
  "texto": "Pedido para Norma\n2 sh Keratina nordika x 900\nKapris oxidante 20 vol x 900 - (1)\nkapris Tintura 7.1 x 3\nmedia docena masc argan lumine 250\nSilkara protector térmico (7)\ncuatro silk ar a sh matizador 300\n2 cajas silk ara ampolla reparadora\n3 kapris acond keratina x 900\n6 ox 40 vol Duomo x 900\n1 caja de corte montello\n1 fiorela sh nutrición 5 L\nnordika baño de crema karité 1k x 2\nfiorella sh matizador 5 L (1)\nFiorela coloración 8.1 x 4\nBrisa sh nutrición 900 (5)",
  "encabezado": {
    "cliente": "Norma",
    "fecha": null,
    "otros": []
  },
  "renglones": [
    {
      "texto": "2 sh Keratina nordika x 900",
      "cantidad": 2.0,
      "producto": "sh Keratina",
      "marca": "nordika",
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
      "texto": "kapris Tintura 7.1 x 3",
      "cantidad": null,
      "producto": "Tintura",
      "marca": "kapris",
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
      "texto": "cuatro silk ar a sh matizador 300",
      "cantidad": 4.0,
      "producto": "sh matizador",
      "marca": "Silkara",
      "presentacion": "300",
      "cantidad_escrita": "cuatro",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "2 cajas silk ara ampolla reparadora",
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
      "texto": "3 kapris acond keratina x 900",
      "cantidad": 3.0,
      "producto": "acond keratina",
      "marca": "kapris",
      "presentacion": "x 900",
      "cantidad_escrita": "3",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "6 ox 40 vol Duomo x 900",
      "cantidad": 6.0,
      "producto": "ox 40 vol",
      "marca": "Duomo",
      "presentacion": "x 900",
      "cantidad_escrita": "6",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "1 caja de corte montello",
      "cantidad": 1.0,
      "producto": "de corte",
      "marca": "montello",
      "presentacion": null,
      "cantidad_escrita": "1",
      "unidad": "cajas",
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "1 fiorela sh nutrición 5 L",
      "cantidad": 1.0,
      "producto": "sh nutrición",
      "marca": "fiorela",
      "presentacion": "5 L",
      "cantidad_escrita": "1",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "nordika baño de crema karité 1k x 2",
      "cantidad": 2.0,
      "producto": "baño de crema karité",
      "marca": "nordika",
      "presentacion": "1k",
      "cantidad_escrita": "x 2",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "fiorella sh matizador 5 L (1)",
      "cantidad": 1.0,
      "producto": "sh matizador",
      "marca": "fiorella",
      "presentacion": "5 L",
      "cantidad_escrita": "(1)",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Fiorela coloración 8.1 x 4",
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
      "texto": "Brisa sh nutrición 900 (5)",
      "cantidad": 5.0,
      "producto": "sh nutrición",
      "marca": "Brisa",
      "presentacion": "900",
      "cantidad_escrita": "(5)",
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

## p09-A

Lista L20, grupo reservado, luz natural, papel hoja lisa, 15 renglones esperados.

| Modelo | S (a) | S (b) | Omitidos | Errores graves | Sobrantes | Dudas | Segundos | Tokens entrada / salida | USD |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| openai:gpt-6-luna | 0.94 | 0.93 | 0 | 0 | 0 | 5 | 15 | 4521 / 2526 | 0.0017 |
| openai:gpt-6.1-terra | 0.96 | 0.97 | 0 | 0 | 0 | 2 | 29 | 4521 / 2044 | 0.0147 |

Lo que leyó cada modelo, en el nivel (b):

| # | Esperado | openai:gpt-6-luna | openai:gpt-6.1-terra |
| --- | --- | --- | --- |
| 1 | 2 sh keratina Nordika x900 | duda: - 2 Sh keratina Nordika x800 | bien: 2 Sh keratina Nordika x900 |
| 2 | Kapris oxidante 20 vol x900 — (1) | duda: - Kapris Oxidante 20 vol x800 - (1) | bien: Kapris oxidante 20 vol x900 - (1) |
| 3 | Kapris tintura 7.1 x3 | duda: Tintura 7.1 x3 | duda: Kapris Tintura 7.1 x3 |
| 4 | media docena masc argan Lumine 250 | bien: - media docena masc argan Lumine 250 | bien: Media docena masc argan Lumine 250 |
| 5 | Silkara protector térmico (7) | bien: - silkara Protector termico (7) | bien: Silkara protector termico (7) |
| 6 | 4 Belkor sh matizador 900 | bien: - 4 Belkor Sh matizador 900 | bien: 4 Belkor Sh matizador 900 |
| 7 | 5 Kapris masc argan 1 kg | bien: - 5 Kapris masc argan 1 kg | bien: 5 Kapris masc argan 1 kg |
| 8 | 7 Fiorela acond color 900 | bien: - 7 Fiorela acond color 900 | bien: 7 Fiorela acond color 900 |
| 9 | 2 Nordika tintura 5.0 | duda: Tintura 5.0 x2 | duda: 2 Nordika tintura 5.0 |
| 10 | 6 ox 40 vol Duomo x900 | duda: - 6 ox 40 vol Duomo x800 | bien: 6 ox 40 vol Duomo x900 |
| 11 | una masc keratina Belkor 1 kg | bien: - una masc keratina Belkor 1 kg | bien: una masc keratina Belkor 1 kg |
| 12 | 5 Lumine sh nutrición 900 | bien: - 5 Lumine Sh nutrición 900 | bien: 5 Lumine Sh nutrición 900 |
| 13 | Montello papel aluminio 5 kg x 1 | bien: - montello papel aluminio 5 kg x1 | bien: montello papel aluminio 5 kg x1 |
| 14 | Duomo oxidante 30 vol 90 (17) | bien: - Duomo oxidante 30 vol 90 (17) | bien: Duomo oxidante 30 vol 90 (17) |
| 15 | 3 cajas ampolla reparadora Kapris | bien: - 3 Cajas ampolla reparadora Kapris | bien: 3 cajas ampolla reparadora Kapris |
|  | **sobra** | - | - |

<details><summary>JSON de <code>openai:gpt-6-luna</code></summary>

```json
{
  "legible": true,
  "tipo": "lista_pedido",
  "texto": "PEDIDO PARA NORMA:\n- 2 Sh keratina Nordika x800\n- Kapris Oxidante 20 vol x800 - (1)\n- Kapris Tintura 7.1 x3\n- media docena masc argan Lumine 250\n- silkara Protector termico (7)\n- 4 Belkor Sh matizador 900\n- 5 Kapris masc argan 1 kg\n- 7 Fiorela acond color 900\n- 2 Nordika Tintura 5.0\n- 6 ox 40 vol Duomo x800\n- una masc keratina Belkor 1 kg\n- 5 Lumine Sh nutrición 900\n- montello papel aluminio 5 kg x1\n- Duomo oxidante 30 vol 90 (17)\n- 3 Cajas ampolla reparadora Kapris",
  "encabezado": {
    "cliente": "Norma",
    "fecha": null,
    "otros": []
  },
  "renglones": [
    {
      "texto": "- 2 Sh keratina Nordika x800",
      "cantidad": 2.0,
      "producto": "Sh keratina",
      "marca": "Nordika",
      "presentacion": "x800",
      "cantidad_escrita": "2",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- Kapris Oxidante 20 vol x800 - (1)",
      "cantidad": 1.0,
      "producto": "Oxidante 20 vol",
      "marca": "Kapris",
      "presentacion": "x800",
      "cantidad_escrita": "(1)",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- Kapris Tintura 7.1 x3",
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
      "texto": "- media docena masc argan Lumine 250",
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
      "texto": "- silkara Protector termico (7)",
      "cantidad": 7.0,
      "producto": "Protector termico",
      "marca": "silkara",
      "presentacion": null,
      "cantidad_escrita": "(7)",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- 4 Belkor Sh matizador 900",
      "cantidad": 4.0,
      "producto": "Sh matizador",
      "marca": "Belkor",
      "presentacion": "900",
      "cantidad_escrita": "4",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- 5 Kapris masc argan 1 kg",
      "cantidad": 5.0,
      "producto": "masc argan",
      "marca": "Kapris",
      "presentacion": "1 kg",
      "cantidad_escrita": "5",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- 7 Fiorela acond color 900",
      "cantidad": 7.0,
      "producto": "acond color",
      "marca": "Fiorela",
      "presentacion": "900",
      "cantidad_escrita": "7",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- 2 Nordika Tintura 5.0",
      "cantidad": null,
      "producto": "Tintura",
      "marca": "Nordika",
      "presentacion": null,
      "cantidad_escrita": null,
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
      "texto": "- 6 ox 40 vol Duomo x800",
      "cantidad": 6.0,
      "producto": "ox 40 vol",
      "marca": "Duomo",
      "presentacion": "x800",
      "cantidad_escrita": "6",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- una masc keratina Belkor 1 kg",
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
      "texto": "- 5 Lumine Sh nutrición 900",
      "cantidad": 5.0,
      "producto": "Sh nutrición",
      "marca": "Lumine",
      "presentacion": "900",
      "cantidad_escrita": "5",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- montello papel aluminio 5 kg x1",
      "cantidad": 1.0,
      "producto": "papel aluminio",
      "marca": "montello",
      "presentacion": "5 kg",
      "cantidad_escrita": "x1",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- Duomo oxidante 30 vol 90 (17)",
      "cantidad": 17.0,
      "producto": "oxidante 30 vol",
      "marca": "Duomo",
      "presentacion": "90",
      "cantidad_escrita": "(17)",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "- 3 Cajas ampolla reparadora Kapris",
      "cantidad": 3.0,
      "producto": "ampolla reparadora",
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
  "texto": "PEDIDO PARA NORMA:\n- 2 Sh keratina Nordika x900\n- Kapris oxidante 20 vol x900 - (1)\n- Kapris Tintura 7.1 x3\n- Media docena masc argan Lumine 250\n- Silkara protector termico (7)\n- 4 Belkor Sh matizador 900\n- 5 Kapris masc argan 1 kg\n- 7 Fiorela acond color 900\n- 2 Nordika tintura 5.0\n- 6 ox 40 vol Duomo x900\n- una masc keratina Belkor 1 kg\n- 5 Lumine Sh nutrición 900\n- montello papel aluminio 5 kg x1\n- Duomo oxidante 30 vol 90 (17)\n- 3 cajas ampolla reparadora Kapris",
  "encabezado": {
    "cliente": "NORMA",
    "fecha": null,
    "otros": []
  },
  "renglones": [
    {
      "texto": "2 Sh keratina Nordika x900",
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
      "texto": "Kapris Tintura 7.1 x3",
      "cantidad": 3.0,
      "producto": "Tintura 7.1",
      "marca": "Kapris",
      "presentacion": null,
      "cantidad_escrita": "x3",
      "unidad": null,
      "variantes": [],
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
      "texto": "4 Belkor Sh matizador 900",
      "cantidad": 4.0,
      "producto": "Sh matizador",
      "marca": "Belkor",
      "presentacion": "900",
      "cantidad_escrita": "4",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "5 Kapris masc argan 1 kg",
      "cantidad": 5.0,
      "producto": "masc argan",
      "marca": "Kapris",
      "presentacion": "1 kg",
      "cantidad_escrita": "5",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "7 Fiorela acond color 900",
      "cantidad": 7.0,
      "producto": "acond color",
      "marca": "Fiorela",
      "presentacion": "900",
      "cantidad_escrita": "7",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "2 Nordika tintura 5.0",
      "cantidad": 2.0,
      "producto": "tintura 5.0",
      "marca": "Nordika",
      "presentacion": null,
      "cantidad_escrita": "2",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "6 ox 40 vol Duomo x900",
      "cantidad": 6.0,
      "producto": "ox 40 vol",
      "marca": "Duomo",
      "presentacion": "x900",
      "cantidad_escrita": "6",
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
      "texto": "5 Lumine Sh nutrición 900",
      "cantidad": 5.0,
      "producto": "Sh nutrición",
      "marca": "Lumine",
      "presentacion": "900",
      "cantidad_escrita": "5",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "montello papel aluminio 5 kg x1",
      "cantidad": 1.0,
      "producto": "papel aluminio",
      "marca": "montello",
      "presentacion": "5 kg",
      "cantidad_escrita": "x1",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Duomo oxidante 30 vol 90 (17)",
      "cantidad": 17.0,
      "producto": "oxidante 30 vol",
      "marca": "Duomo",
      "presentacion": "90",
      "cantidad_escrita": "(17)",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "3 cajas ampolla reparadora Kapris",
      "cantidad": 3.0,
      "producto": "ampolla reparadora",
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

## p10-A

Lista L08, grupo reservado, luz artificial, papel hoja lisa, 11 renglones esperados.

| Modelo | S (a) | S (b) | Omitidos | Errores graves | Sobrantes | Dudas | Segundos | Tokens entrada / salida | USD |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| openai:gpt-6-luna | 0.66 | 0.82 | 0 | 1 | 1 | 6 | 26 | 4521 / 4048 | 0.0025 |
| openai:gpt-6.1-terra | 0.77 | 0.88 | 0 | 1 | 1 | 2 | 29 | 4521 / 2245 | 0.0157 |

Lo que leyó cada modelo, en el nivel (b):

| # | Esperado | openai:gpt-6-luna | openai:gpt-6.1-terra |
| --- | --- | --- | --- |
| 1 | 2 sh keratina Nordika x900 | duda: 2 sh keratina Nordica x200 | bien: 2 sh keratina Nordica x 900 |
| 2 | Kapris oxidante 20 vol x900 — (1) | duda: Kapis oxidante 20 vol x100 - (1) | bien: Kapris oxidante 20 vol x 900 - (1) |
| 3 | Kapris tintura 7.1 x3 | duda: tintura 7.1 x3 | duda: tintura 7.1 x3 |
| 4 | media docena masc argan Lumine 250 | bien: media docena masc argan Lumine 250 | bien: media docena masc argan Lumine 250 |
| 5 | Silkara protector térmico (7) | bien: Silkara protector térmico (7) | bien: Silkara potector térmico (7) |
| 6 | 5 Lumine sh nutrición 900 | duda: 5 Lumine sh nutrición 100 | bien: 5 Lumine sh nutrición 900 |
| 7 | Trevia serum puntas x60 (11) | bien: Trevio serum puntas x60 (11) | bien: Trevia serum puntas x 60 (11) |
| 12 | cuatro Silkara sh matizador 300 | bien: cuatro Silkara sh matizados 300 | bien: cuatro Silkare sh matizador 300 |
| 13 | 2 Nordika tintura 5.0 | duda: tintura 5.0 | duda: tintura 5.0 x2 |
| 14 | 12 u Fiorela ampolla reparadora | bien: 12 u Fiorela ampolla reparadora | bien: 12 u Fiorela ampolla reparadora |
| 15 | Belkor oxidante 40 vol 900 x 3 | duda: Belkor oxidante 40 vol P00 x3 | bien: Belkor oxidante 40 vol 900 x 3 |
|  | **sobra** | Kapis crema de peinar rulos x300 - 4 | Kapris crema de peinar rulos x 300 - 4 |

<details><summary>JSON de <code>openai:gpt-6-luna</code></summary>

```json
{
  "legible": true,
  "tipo": "lista_pedido",
  "texto": "Pedido para Norma\n2 sh keratina Nordica x200\nKapis oxidante 20 vol x100 - (1)\nKea Kapis tintura 7.1 x3\nmedia docena masc argan Lumine 250\nSilkara protector térmico (7)\n5 Lumine sh nutrición 100\nTrevio serum puntas x60 (11)\nKapis crema de peinar rulos x300 - 4\ncuatro Silkara sh matizados 300\n2 Nordica Nordika tintura P.0\n12 u Fiorela ampolla reparadora\nBelkor oxidante 40 vol P00 x3",
  "encabezado": {
    "cliente": "Norma",
    "fecha": null,
    "otros": []
  },
  "renglones": [
    {
      "texto": "2 sh keratina Nordica x200",
      "cantidad": 2.0,
      "producto": "sh keratina",
      "marca": "Nordica",
      "presentacion": "x200",
      "cantidad_escrita": "2",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Kapis oxidante 20 vol x100 - (1)",
      "cantidad": 1.0,
      "producto": "oxidante",
      "marca": "Kapis",
      "presentacion": "20 vol x100",
      "cantidad_escrita": "(1)",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Kea Kapis tintura 7.1 x3",
      "cantidad": null,
      "producto": "tintura",
      "marca": "Kapis",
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
      "texto": "5 Lumine sh nutrición 100",
      "cantidad": 5.0,
      "producto": "sh nutrición",
      "marca": "Lumine",
      "presentacion": "100",
      "cantidad_escrita": "5",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Trevio serum puntas x60 (11)",
      "cantidad": 11.0,
      "producto": "serum puntas",
      "marca": "Trevio",
      "presentacion": "x60",
      "cantidad_escrita": "(11)",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Kapis crema de peinar rulos x300 - 4",
      "cantidad": 4.0,
      "producto": "crema de peinar rulos",
      "marca": "Kapis",
      "presentacion": "x300",
      "cantidad_escrita": "4",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "cuatro Silkara sh matizados 300",
      "cantidad": 4.0,
      "producto": "sh matizados",
      "marca": "Silkara",
      "presentacion": "300",
      "cantidad_escrita": "cuatro",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "2 Nordica Nordika tintura P.0",
      "cantidad": 2.0,
      "producto": "tintura",
      "marca": "Nordika",
      "presentacion": null,
      "cantidad_escrita": "2",
      "unidad": null,
      "variantes": [
        {
          "detalle": "",
          "tono": "5.0",
          "cantidad": null,
          "duda": "El tono parece 5.0; también podría leerse P.0."
        }
      ],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "12 u Fiorela ampolla reparadora",
      "cantidad": 12.0,
      "producto": "ampolla reparadora",
      "marca": "Fiorela",
      "presentacion": null,
      "cantidad_escrita": "12",
      "unidad": "unidades",
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Belkor oxidante 40 vol P00 x3",
      "cantidad": 3.0,
      "producto": "oxidante",
      "marca": "Belkor",
      "presentacion": "40 vol P00",
      "cantidad_escrita": "x3",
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
  "texto": "Pedido para Norma\n2 sh keratina Nordica x 900\nKapris oxidante 20 vol x 900 - (1)\nKea Kapris tintura 7.1 x3\nmedia docena masc argan Lumine 250\nSilkara potector térmico (7)\n5 Lumine sh nutrición 900\nTrevia serum puntas x 60 (11)\nKapris crema de peinar rulos x 300 - 4\ncuatro Silkare sh matizador 300\n2 Nordica Nordika tintura 5.0\n12 u Fiorela ampolla reparadora\nBelkor oxidante 40 vol 900 x 3",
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
      "texto": "Silkara potector térmico (7)",
      "cantidad": 7.0,
      "producto": "potector térmico",
      "marca": "Silkara",
      "presentacion": null,
      "cantidad_escrita": "(7)",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "5 Lumine sh nutrición 900",
      "cantidad": 5.0,
      "producto": "sh nutrición",
      "marca": "Lumine",
      "presentacion": "900",
      "cantidad_escrita": "5",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Trevia serum puntas x 60 (11)",
      "cantidad": 11.0,
      "producto": "serum puntas",
      "marca": "Trevia",
      "presentacion": "x 60",
      "cantidad_escrita": "(11)",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Kapris crema de peinar rulos x 300 - 4",
      "cantidad": 4.0,
      "producto": "crema de peinar rulos",
      "marca": "Kapris",
      "presentacion": "x 300",
      "cantidad_escrita": "4",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "cuatro Silkare sh matizador 300",
      "cantidad": 4.0,
      "producto": "sh matizador",
      "marca": "Silkare",
      "presentacion": "300",
      "cantidad_escrita": "cuatro",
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
      "texto": "12 u Fiorela ampolla reparadora",
      "cantidad": 12.0,
      "producto": "ampolla reparadora",
      "marca": "Fiorela",
      "presentacion": null,
      "cantidad_escrita": "12",
      "unidad": "unidades",
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Belkor oxidante 40 vol 900 x 3",
      "cantidad": 3.0,
      "producto": "oxidante 40 vol",
      "marca": "Belkor",
      "presentacion": "900",
      "cantidad_escrita": "x 3",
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

## p11-A

Lista L10, grupo reservado, luz artificial, papel cuaderno rayado, 15 renglones esperados.

| Modelo | S (a) | S (b) | Omitidos | Errores graves | Sobrantes | Dudas | Segundos | Tokens entrada / salida | USD |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| openai:gpt-6-luna | 0.96 | 0.93 | 0 | 1 | 0 | 2 | 19 | 5181 / 3119 | 0.0021 |
| openai:gpt-6.1-terra | 0.96 | 0.93 | 0 | 1 | 0 | 2 | 24 | 5181 / 1978 | 0.0151 |

Lo que leyó cada modelo, en el nivel (b):

| # | Esperado | openai:gpt-6-luna | openai:gpt-6.1-terra |
| --- | --- | --- | --- |
| 1 | 2 sh keratina Nordika x900 | bien: 2 sh keratina Nordika x900 | bien: 2 sh keratina Nordika x 900 |
| 2 | Kapris oxidante 20 vol x900 — (1) | mal (cantidad 4): Kepris oxidante 20 vol x900 - (4) | mal (cantidad 4): Kapris oxidante 20 vol x 900 - (4) |
| 3 | Kapris tintura 7.1 x3 | duda: tintura 7.1 x3 | duda: tintura 7.1 x3 |
| 4 | media docena masc argan Lumine 250 | bien: media docena masc argan Lumine 250 | bien: media docena masc argan Lumine 250 |
| 5 | Silkara protector térmico (7) | bien: Silkara protector térmico (7) | bien: Silkara protector térmico (7) |
| 6 | cuatro Silkara sh matizador 300 | bien: cuatro Silkara sh matizador 300 | bien: cuatro Silkara sh matizador 300 |
| 7 | 2 cajas Silkara ampolla reparadora | bien: 2 cajas Silkara ampolla reparadora | bien: 2 cajas Silkara ampolla reparadora |
| 8 | 3 Kapris acond keratina 900 | bien: 3 kapris acond keratina 900 | bien: 3 kapris acond keratina 900 |
| 9 | 6 ox 40 vol Duomo x900 | bien: 6 ox 40 vol Duomo x900 | bien: 6 ox 40 vol Duomo x 900 |
| 10 | 1 capa de corte Montello | bien: 1 capa de corte Montello | bien: 1 capa de corte Montello |
| 11 | 1 Fiorela sh nutrición 5 L | bien: 1 fiorela sh Nutrición 5L | bien: 1 fiorela sh nutrición 5L |
| 12 | Nordika baño de crema karité 1k x 2 | bien: Nordika baño de crema karité 1k x2 | bien: Nordika baño de crema karité 1k x 2 |
| 13 | Fiorela sh matizador 5 L (1) | bien: Fiorela sh matizador 5L (1) | bien: Fiorela sh matizador 5L (1) |
| 14 | Fiorela coloración 8.1 x 4 | duda: coloración 8.1 x4 | duda: coloración 8.1 x4 |
| 15 | Brisa sh nutrición 900 (5) | bien: Brisa sh nutrición 900 (5) | bien: Brisa sh nutrición 900 (5) |
|  | **sobra** | - | - |

<details><summary>JSON de <code>openai:gpt-6-luna</code></summary>

```json
{
  "legible": true,
  "tipo": "lista_pedido",
  "texto": "PEDIDO PARA NORMA\n2 sh keratina Nordika x900\nKepris oxidante 20 vol x900 - (4)\nkapris tintura 7.1 x 3\nmedia docena masc argan Lumine 250\nSilkara protector térmico (7)\ncuatro Silkara sh matizador 300\n2 cajas Silkara ampolla reparadora\n3 kapris acond keratina 900\n6 ox 40 vol Duomo x900\n1 capa de corte Montello\n1 fiorela sh Nutrición 5L\nNordika baño de crema karité 1k x2\nFiorela sh matizador 5L (1)\nFiorela coloración 8.1 x 4\nBrisa sh nutrición 900 (5)",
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
      "texto": "Kepris oxidante 20 vol x900 - (4)",
      "cantidad": 4.0,
      "producto": "oxidante 20 vol",
      "marca": "Kepris",
      "presentacion": "x900",
      "cantidad_escrita": "(4)",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "kapris tintura 7.1 x 3",
      "cantidad": null,
      "producto": "tintura",
      "marca": "kapris",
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
      "texto": "cuatro Silkara sh matizador 300",
      "cantidad": 4.0,
      "producto": "sh matizador",
      "marca": "Silkara",
      "presentacion": "300",
      "cantidad_escrita": "cuatro",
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
      "texto": "3 kapris acond keratina 900",
      "cantidad": 3.0,
      "producto": "acond keratina",
      "marca": "kapris",
      "presentacion": "900",
      "cantidad_escrita": "3",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "6 ox 40 vol Duomo x900",
      "cantidad": 6.0,
      "producto": "ox 40 vol",
      "marca": "Duomo",
      "presentacion": "x900",
      "cantidad_escrita": "6",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "1 capa de corte Montello",
      "cantidad": 1.0,
      "producto": "capa de corte",
      "marca": "Montello",
      "presentacion": null,
      "cantidad_escrita": "1",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "1 fiorela sh Nutrición 5L",
      "cantidad": 1.0,
      "producto": "sh Nutrición",
      "marca": "fiorela",
      "presentacion": "5L",
      "cantidad_escrita": "1",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Nordika baño de crema karité 1k x2",
      "cantidad": 2.0,
      "producto": "baño de crema karité",
      "marca": "Nordika",
      "presentacion": "1k",
      "cantidad_escrita": "x2",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Fiorela sh matizador 5L (1)",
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
      "texto": "Fiorela coloración 8.1 x 4",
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
      "texto": "Brisa sh nutrición 900 (5)",
      "cantidad": 5.0,
      "producto": "sh nutrición",
      "marca": "Brisa",
      "presentacion": "900",
      "cantidad_escrita": "(5)",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    }
  ],
  "tachados": [],
  "dudas": [
    "La imagen está cortada abajo; podría haber más texto."
  ]
}
```

</details>

<details><summary>JSON de <code>openai:gpt-6.1-terra</code></summary>

```json
{
  "legible": true,
  "tipo": "lista_pedido",
  "texto": "PEDIDO PARA NORMA\n2 sh keratina Nordika x 900\nKapris oxidante 20 vol x 900 - (4)\nkapris tintura 7.1 x 3\nmedia docena masc argan Lumine 250\nSilkara protector térmico (7)\ncuatro Silkарa sh matizador 300\n2 cajas Silkara ampolla reparadora\n3 kapris acond keratina 900\n6 ox 40 vol Duomo x 900\n1 capa de corte Montello\n1 fiorela sh nutrición 5L\nNordika baño de crema karité 1k x 2\nFiorela sh matizador 5L (1)\nFiorela coloración 8.1 x 4\nBrisa sh nutrición 900 (5)",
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
      "texto": "Kapris oxidante 20 vol x 900 - (4)",
      "cantidad": 4.0,
      "producto": "oxidante 20 vol",
      "marca": "Kapris",
      "presentacion": "x 900",
      "cantidad_escrita": "(4)",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "kapris tintura 7.1 x 3",
      "cantidad": null,
      "producto": "tintura",
      "marca": "kapris",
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
      "texto": "cuatro Silkara sh matizador 300",
      "cantidad": 4.0,
      "producto": "sh matizador",
      "marca": "Silkara",
      "presentacion": "300",
      "cantidad_escrita": "cuatro",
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
      "texto": "3 kapris acond keratina 900",
      "cantidad": 3.0,
      "producto": "acond keratina",
      "marca": "kapris",
      "presentacion": "900",
      "cantidad_escrita": "3",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "6 ox 40 vol Duomo x 900",
      "cantidad": 6.0,
      "producto": "ox 40 vol",
      "marca": "Duomo",
      "presentacion": "x 900",
      "cantidad_escrita": "6",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "1 capa de corte Montello",
      "cantidad": 1.0,
      "producto": "capa de corte",
      "marca": "Montello",
      "presentacion": null,
      "cantidad_escrita": "1",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "1 fiorela sh nutrición 5L",
      "cantidad": 1.0,
      "producto": "sh nutrición",
      "marca": "fiorela",
      "presentacion": "5L",
      "cantidad_escrita": "1",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Nordika baño de crema karité 1k x 2",
      "cantidad": 2.0,
      "producto": "baño de crema karité",
      "marca": "Nordika",
      "presentacion": "1k",
      "cantidad_escrita": "x 2",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Fiorela sh matizador 5L (1)",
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
      "texto": "Fiorela coloración 8.1 x 4",
      "cantidad": null,
      "producto": "coloración",
      "marca": "Fiorela",
      "presentacion": null,
      "cantidad_escrita": "x 4",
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
      "texto": "Brisa sh nutrición 900 (5)",
      "cantidad": 5.0,
      "producto": "sh nutrición",
      "marca": "Brisa",
      "presentacion": "900",
      "cantidad_escrita": "(5)",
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

## p12-A

Lista L23, grupo reservado, luz natural, papel cuaderno rayado, 15 renglones esperados.

| Modelo | S (a) | S (b) | Omitidos | Errores graves | Sobrantes | Dudas | Segundos | Tokens entrada / salida | USD |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| openai:gpt-6-luna | 0.50 | 0.64 | 4 | 5 | 4 | 2 | 25 | 4281 / 4003 | 0.0024 |
| openai:gpt-6.1-terra | 0.96 | 0.97 | 0 | 0 | 0 | 2 | 26 | 4281 / 2113 | 0.0148 |

Lo que leyó cada modelo, en el nivel (b):

| # | Esperado | openai:gpt-6-luna | openai:gpt-6.1-terra |
| --- | --- | --- | --- |
| 1 | 2 sh keratina Nordika x900 | bien: 2 sh keratina Nordiko x900 | bien: 2 sh keratina Nordika x900 |
| 2 | Kapris oxidante 20 vol x900 — (1) | omitido | bien: Kapris oxidante 20 vol x900 - (1) |
| 3 | Kapris tintura 7.1 x3 | omitido | duda: Kapris tintura 7.1 x3 |
| 4 | media docena masc argan Lumine 250 | bien: Medio docena masc argan lumina 250 | bien: Media docena masc argan Lumine 250 |
| 5 | Silkara protector térmico (7) | duda: Silkona protector térmica (7) | bien: Silkara protector térmico (7) |
| 6 | 17 sachets decolorante Fiorela | bien: 17 sachets decolorante Fiorela | bien: 17 sachets decolorante Fiorela |
| 7 | 1 decol Belkor 700 | bien: 1 decol Belkon 700 | bien: 1 decol Belkor 700 |
| 8 | Nordika oxidante 20 vol 900 x 4 | duda: Kopis oxidante 20 vol x900 - (1) | bien: Nordika oxidante 20 vol 900 x4 |
| 9 | Belkor tintura 6.0 x2 | omitido | duda: Belkor tintura 6.0 x2 |
| 10 | 5 Nordika protector térmico | bien: 5 Nordiko protector térmico | bien: 5 Nordika protector térmico |
| 11 | 11 Nordika oxidante 20 vol 90 | bien: 11 Nordiko oxidante 20 vol 90 | bien: 11 Nordika oxidante 20 vol 90 |
| 12 | 2 Orkidea sh color 900 | bien: 2 Orkidea sh color 900 | bien: 2 Orkidea sh color 900 |
| 13 | media docena Nordika ox 30 vol x90 | bien: Medio docena Nordiko ox 30 vol x90 | bien: Media docena Nordika ox 30 vol x90 |
| 14 | Trevia ampolla reparadora x15 — 2 cajas | bien: Trevia ampolla reparadora x15 - 2 cajas | bien: Trevia ampolla reparadora x15 - 2 cajas |
| 15 | 6 Silkara crema de peinar rulos | omitido | bien: 6 Silkara crema de peinar rulos |
|  | **sobra** | tinturino 7.1 x3; Nordiko oxidante 20 vol 900 x4; tinturino 6.0 x2; 6 Silkona crema de peinar niños | - |

<details><summary>JSON de <code>openai:gpt-6-luna</code></summary>

```json
{
  "legible": true,
  "tipo": "lista_pedido",
  "texto": "Hoja:\nFecha:\nPedido para Norma\n2 sh keratina Nordiko x900\nKopis oxidante 20 vol x900 - (1)\nKopis tinturino 7.1 x3\nMedio docena masc argan lumina 250\nSilkona protector térmica (7)\n17 sachets decolorante Fiorela\n1 decol Belkon 700\nNordiko oxidante 20 vol 900 x4\nBelkon tinturino 6.0 x2\n5 Nordiko protector térmico\n11 Nordiko oxidante 20 vol 90\n2 Orkidea sh color 900\nMedio docena Nordiko ox 30 vol x90\nTrevia ampolla reparadora x15 - 2 cajas\n6 Silkona crema de peinar niños\nNotas:",
  "encabezado": {
    "cliente": "Norma",
    "fecha": null,
    "otros": []
  },
  "renglones": [
    {
      "texto": "2 sh keratina Nordiko x900",
      "cantidad": 2.0,
      "producto": "sh keratina",
      "marca": "Nordiko",
      "presentacion": "x900",
      "cantidad_escrita": "2",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Kopis oxidante 20 vol x900 - (1)",
      "cantidad": 1.0,
      "producto": "oxidante 20 vol",
      "marca": "Kopis",
      "presentacion": "x900",
      "cantidad_escrita": "(1)",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Kopis tinturino 7.1 x3",
      "cantidad": null,
      "producto": "tinturino",
      "marca": "Kopis",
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
      "texto": "Medio docena masc argan lumina 250",
      "cantidad": 6.0,
      "producto": "masc argan",
      "marca": "lumina",
      "presentacion": "250",
      "cantidad_escrita": "Medio docena",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Silkona protector térmica (7)",
      "cantidad": 7.0,
      "producto": "protector térmica",
      "marca": "Silkona",
      "presentacion": null,
      "cantidad_escrita": "(7)",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "17 sachets decolorante Fiorela",
      "cantidad": 17.0,
      "producto": "sachets decolorante",
      "marca": "Fiorela",
      "presentacion": null,
      "cantidad_escrita": "17",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "1 decol Belkon 700",
      "cantidad": 1.0,
      "producto": "decol",
      "marca": "Belkon",
      "presentacion": "700",
      "cantidad_escrita": "1",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Nordiko oxidante 20 vol 900 x4",
      "cantidad": 4.0,
      "producto": "oxidante 20 vol",
      "marca": "Nordiko",
      "presentacion": "900",
      "cantidad_escrita": "x4",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Belkon tinturino 6.0 x2",
      "cantidad": null,
      "producto": "tinturino",
      "marca": "Belkon",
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
      "texto": "5 Nordiko protector térmico",
      "cantidad": 5.0,
      "producto": "protector térmico",
      "marca": "Nordiko",
      "presentacion": null,
      "cantidad_escrita": "5",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "11 Nordiko oxidante 20 vol 90",
      "cantidad": 11.0,
      "producto": "oxidante 20 vol",
      "marca": "Nordiko",
      "presentacion": "90",
      "cantidad_escrita": "11",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "2 Orkidea sh color 900",
      "cantidad": 2.0,
      "producto": "sh color",
      "marca": "Orkidea",
      "presentacion": "900",
      "cantidad_escrita": "2",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Medio docena Nordiko ox 30 vol x90",
      "cantidad": 6.0,
      "producto": "ox 30 vol",
      "marca": "Nordiko",
      "presentacion": "x90",
      "cantidad_escrita": "Medio docena",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Trevia ampolla reparadora x15 - 2 cajas",
      "cantidad": 2.0,
      "producto": "ampolla reparadora",
      "marca": "Trevia",
      "presentacion": "x15",
      "cantidad_escrita": "2 cajas",
      "unidad": "cajas",
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "6 Silkona crema de peinar niños",
      "cantidad": 6.0,
      "producto": "crema de peinar niños",
      "marca": "Silkona",
      "presentacion": null,
      "cantidad_escrita": "6",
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
  "texto": "Hoja:\nFecha:\nPedido para Norma\n2 sh keratina Nordika x900\nKapris oxidante 20 vol x900 - (1)\nKapris tintura 7.1 x3\nMedia docena masc argan Lumine 250\nSilkara protector térmico (7)\n17 sachets decolorante Fiorela\n1 decol Belkor 700\nNordika oxidante 20 vol 900 x4\nBelkor tintura 6.0 x2\n5 Nordika protector térmico\n11 Nordika oxidante 20 vol 90\n2 Orkidea sh color 900\nMedia docena Nordika ox 30 vol x90\nTrevia ampolla reparadora x15 - 2 cajas\n6 Silkara crema de peinar rulos\nNotas:",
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
      "cantidad": 3.0,
      "producto": "tintura 7.1",
      "marca": "Kapris",
      "presentacion": null,
      "cantidad_escrita": "x3",
      "unidad": null,
      "variantes": [],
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
      "texto": "17 sachets decolorante Fiorela",
      "cantidad": 17.0,
      "producto": "sachets decolorante",
      "marca": "Fiorela",
      "presentacion": null,
      "cantidad_escrita": "17",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "1 decol Belkor 700",
      "cantidad": 1.0,
      "producto": "decol",
      "marca": "Belkor",
      "presentacion": "700",
      "cantidad_escrita": "1",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Nordika oxidante 20 vol 900 x4",
      "cantidad": 4.0,
      "producto": "oxidante 20 vol",
      "marca": "Nordika",
      "presentacion": "900",
      "cantidad_escrita": "x4",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Belkor tintura 6.0 x2",
      "cantidad": 2.0,
      "producto": "tintura 6.0",
      "marca": "Belkor",
      "presentacion": null,
      "cantidad_escrita": "x2",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "5 Nordika protector térmico",
      "cantidad": 5.0,
      "producto": "protector térmico",
      "marca": "Nordika",
      "presentacion": null,
      "cantidad_escrita": "5",
      "unidad": null,
      "variantes": [],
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
      "texto": "2 Orkidea sh color 900",
      "cantidad": 2.0,
      "producto": "sh color",
      "marca": "Orkidea",
      "presentacion": "900",
      "cantidad_escrita": "2",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Media docena Nordika ox 30 vol x90",
      "cantidad": 6.0,
      "producto": "ox 30 vol",
      "marca": "Nordika",
      "presentacion": "x90",
      "cantidad_escrita": "Media docena",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Trevia ampolla reparadora x15 - 2 cajas",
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
      "texto": "6 Silkara crema de peinar rulos",
      "cantidad": 6.0,
      "producto": "crema de peinar rulos",
      "marca": "Silkara",
      "presentacion": null,
      "cantidad_escrita": "6",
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

## p13-A

Lista L15, grupo reservado, luz natural, papel otro, 15 renglones esperados.

| Modelo | S (a) | S (b) | Omitidos | Errores graves | Sobrantes | Dudas | Segundos | Tokens entrada / salida | USD |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| openai:gpt-6-luna | 0.78 | 0.82 | 2 | 2 | 2 | 2 | 20 | 3681 / 3225 | 0.0020 |
| openai:gpt-6.1-terra | 1.00 | 0.99 | 0 | 0 | 0 | 1 | 24 | 3681 / 1988 | 0.0136 |

Lo que leyó cada modelo, en el nivel (b):

| # | Esperado | openai:gpt-6-luna | openai:gpt-6.1-terra |
| --- | --- | --- | --- |
| 1 | 2 sh keratina Nordika x900 | omitido | bien: 2 sh keratina Nordika x900 |
| 2 | Kapris oxidante 20 vol x900 — (1) | duda: Kaprio oxidante 20 vol x400-(1) | bien: Kapris oxidante 20 vol x900 - (1) |
| 3 | Kapris tintura 7.1 x3 | duda: tintura 7.1 x3 | duda: tintura 7.1 x3 |
| 4 | media docena masc argan Lumine 250 | bien: media docena masc argan Lumine 250 | bien: media docena masc argan Lumine 250 |
| 5 | Silkara protector térmico (7) | bien: Silkara protector térmico (7) | bien: Silkara protector térmico (7) |
| 6 | Kapris crema de peinar rulos (1) | bien: Kaprio crema de peinar rulos (1) | bien: Kapris crema de peinar rulos (1) |
| 7 | Trevia masc nutrición 250 — 7 | bien: Trevia masc nutrición 250 - 7 | bien: Trevia masc nutrición 250 - 7 |
| 8 | Belkor protector térmico x250 — 1 | bien: Belkor protector térmico x250 - 1 | bien: Belkor protector térmico x250 - 1 |
| 9 | Kapris sh keratina 900 x 2 | bien: Kaprio sh keratina 900 x2 | bien: Kapris sh keratina 900 x2 |
| 10 | 2 cajas Silkara ampolla reparadora | bien: 2 cajas Silkara ampolla reparadora | bien: 2 cajas Silkara ampolla reparadora |
| 11 | Kapris ox 10 vol x90 — doce | bien: Kaprio ox 10 vol x90 - doce | bien: Kapris ox 10 vol x90 - doce |
| 12 | 1 Kapris sh color 300 | bien: 1 Kaprio sh color 300 | bien: 1 Kapris sh color 300 |
| 13 | Belkor decol sachet — 10 | bien: Belkor decol sachet -10 | bien: Belkor decol sachet - 10 |
| 14 | 8 Orkidea gel fijador | bien: 8 Orkidea gel fijador | bien: 8 Orkidea gel fijador |
| 15 | Duomo coloración 9.1 (1) | omitido | bien: coloración 9.1 x1 |
|  | **sobra** | 2 sh keratina Nadkha x400; coloración 9.1 x1 | - |

<details><summary>JSON de <code>openai:gpt-6-luna</code></summary>

```json
{
  "legible": true,
  "tipo": "lista_pedido",
  "texto": "Pedido pra Norma\n2 sh keratina Nadkha x400\nKaprio oxidante 20 vol x400-(1)\nKaprio tintura 7.1 x3\nmedia docena masc argan Lumine 250\nSilkara protector térmico (7)\nKaprio crema de peinar rulos (1)\nTrevia masc nutrición 250 - 7\nBelkor protector térmico x250 - 1\nKaprio sh keratina [tachado] 900 x2\n2 cajas Silkara ampolla reparadora\nKaprio ox 10 vol x90 - doce\n1 Kaprio sh color 300\nBelkor decol sachet -10\n8 Orkidea gel fijador\nDuocreo coloración 9.1 (1)",
  "encabezado": {
    "cliente": "Norma",
    "fecha": null,
    "otros": []
  },
  "renglones": [
    {
      "texto": "2 sh keratina Nadkha x400",
      "cantidad": 2.0,
      "producto": "sh keratina Nadkha",
      "marca": null,
      "presentacion": "x400",
      "cantidad_escrita": "2",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Kaprio oxidante 20 vol x400-(1)",
      "cantidad": 1.0,
      "producto": "oxidante 20 vol",
      "marca": "Kaprio",
      "presentacion": "x400",
      "cantidad_escrita": "(1)",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Kaprio tintura 7.1 x3",
      "cantidad": null,
      "producto": "tintura",
      "marca": "Kaprio",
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
      "texto": "Kaprio crema de peinar rulos (1)",
      "cantidad": 1.0,
      "producto": "crema de peinar rulos",
      "marca": "Kaprio",
      "presentacion": null,
      "cantidad_escrita": "(1)",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Trevia masc nutrición 250 - 7",
      "cantidad": 7.0,
      "producto": "masc nutrición",
      "marca": "Trevia",
      "presentacion": "250",
      "cantidad_escrita": "7",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Belkor protector térmico x250 - 1",
      "cantidad": 1.0,
      "producto": "protector térmico",
      "marca": "Belkor",
      "presentacion": "x250",
      "cantidad_escrita": "1",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Kaprio sh keratina [tachado] 900 x2",
      "cantidad": 2.0,
      "producto": "sh keratina",
      "marca": "Kaprio",
      "presentacion": "900",
      "cantidad_escrita": "x2",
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
      "texto": "Kaprio ox 10 vol x90 - doce",
      "cantidad": 12.0,
      "producto": "ox 10 vol",
      "marca": "Kaprio",
      "presentacion": "x90",
      "cantidad_escrita": "doce",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "1 Kaprio sh color 300",
      "cantidad": 1.0,
      "producto": "sh color",
      "marca": "Kaprio",
      "presentacion": "300",
      "cantidad_escrita": "1",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Belkor decol sachet -10",
      "cantidad": 10.0,
      "producto": "decol sachet",
      "marca": "Belkor",
      "presentacion": null,
      "cantidad_escrita": "10",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "8 Orkidea gel fijador",
      "cantidad": 8.0,
      "producto": "gel fijador",
      "marca": "Orkidea",
      "presentacion": null,
      "cantidad_escrita": "8",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Duocreo coloración 9.1 (1)",
      "cantidad": 1.0,
      "producto": "coloración",
      "marca": "Duocreo",
      "presentacion": null,
      "cantidad_escrita": "(1)",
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
      "duda": "La primera palabra puede leerse «Duocreo» o «Duocreo»."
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
  "texto": "Pedido para Norma\n2 sh keratina Nordika x900\nKapris oxidante 20 vol x900 - (1)\nKapris tintura 7.1 x3\nmedia docena masc argan Lumine 250\nSilkara protector térmico (7)\nKapris crema de peinar rulos (1)\nTrevia masc nutrición 250 - 7\nBelkor protector térmico x250 - 1\nKapris sh keratina [tachado] 900 x2\n2 cajas Silkara ampolla reparadora\nKapris ox 10 vol x90 - doce\n1 Kapris sh color 300\nBelkor decol sachet - 10\n8 Orkidea gel fijador\nDuomo coloración 9.1 (1)",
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
      "texto": "Kapris crema de peinar rulos (1)",
      "cantidad": 1.0,
      "producto": "crema de peinar rulos",
      "marca": "Kapris",
      "presentacion": null,
      "cantidad_escrita": "(1)",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Trevia masc nutrición 250 - 7",
      "cantidad": 7.0,
      "producto": "masc nutrición",
      "marca": "Trevia",
      "presentacion": "250",
      "cantidad_escrita": "7",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Belkor protector térmico x250 - 1",
      "cantidad": 1.0,
      "producto": "protector térmico",
      "marca": "Belkor",
      "presentacion": "x250",
      "cantidad_escrita": "1",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Kapris sh keratina [tachado] 900 x2",
      "cantidad": 2.0,
      "producto": "sh keratina",
      "marca": "Kapris",
      "presentacion": "900",
      "cantidad_escrita": "x2",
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
      "texto": "Kapris ox 10 vol x90 - doce",
      "cantidad": 12.0,
      "producto": "ox 10 vol",
      "marca": "Kapris",
      "presentacion": "x90",
      "cantidad_escrita": "doce",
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
    },
    {
      "texto": "8 Orkidea gel fijador",
      "cantidad": 8.0,
      "producto": "gel fijador",
      "marca": "Orkidea",
      "presentacion": null,
      "cantidad_escrita": "8",
      "unidad": null,
      "variantes": [],
      "sigue_a": null,
      "duda": null
    },
    {
      "texto": "Duomo coloración 9.1 (1)",
      "cantidad": null,
      "producto": "coloración",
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
    }
  ],
  "tachados": [],
  "dudas": []
}
```

</details>
