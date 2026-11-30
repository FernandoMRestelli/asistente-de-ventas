# Registros del benchmark de pedidos escritos a mano

Un archivo por corrida, generado con

```bash
python -m internal.evaluar_manuscritos puntuar <corrida> --precio <proveedor:modelo>=ENTRADA,SALIDA \
  --registro docs/benchmark-manuscritos/<corrida>.md
```

Cada registro tiene, por modelo, el puntaje y lo que gastó, y por foto, cada renglón esperado al lado de lo que leyó
cada modelo y el JSON completo que devolvió (RF-161 de la [spec](../spec/benchmark-manuscritos.md)). Las fotos no se
versionan: viven en `data/benchmark_manuscritos/imagenes/`. Los resultados y lo que muestran están en el
[diseño del benchmark](../benchmark-pedidos-manuscritos.md), §11 en adelante.

| Corrida | Fotos | Modelos |
|---|---|---|
| [2026-11-30-tres-modelos](2026-11-30-tres-modelos.md) | 3 de desarrollo | Qwen3-VL 2B, `gpt-6-luna`, `gpt-6.1-terra` |
| [2026-11-30-desarrollo-8](2026-11-30-desarrollo-8.md) | 8 de desarrollo | Qwen3-VL 2B, Qwen3.5 4B, Qwen3.5 9B en 4 bits (MLX), `gpt-6-luna`, `gpt-6.1-terra` |
