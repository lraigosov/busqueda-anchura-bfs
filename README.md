# BFS/DFS en rejilla – CLI

CLI minimalista para comprobar rutas en una matriz binaria mediante BFS o DFS. Dos versiones: simple (sí/no) y avanzada (bool/distancia/ruta).

## Reto (créditos SOAINT)

![SOAINT DEV Challenges](assets/soaint-dev-challenge.png)

Crédito del reto: **SOAINT – DEV Challenges**.

> 🚀 ¿Te atreves a resolver estos retos de código nivel crack?
>
> Resuélvelo en tu lenguaje favorito, etiqueta a 2 colegas y compite por la mejor solución.
>
> 🧭 A veces el camino está bloqueado, pero existe.
> El reto: recorrer una matriz y validar si hay salida.
> Algoritmos de búsqueda: BFS o DFS, tú eliges. 🧠

## Uso rápido

```bash
# Versión simple (sí/no)
python BFS.py --version simple

# Versión avanzada (por defecto)
python BFS.py --version advanced --mode path

# Usar DFS en lugar de BFS
python BFS.py --algo dfs --version advanced --mode bool
```

Sin `--input` se usa un ejemplo integrado.

## Opciones principales

- `-v, --version`: `simple` | `advanced` (default: `advanced`).
- `-a, --algo`: `bfs` (default) | `dfs`.
- `-i, --input`: archivo de matriz `.json` (lista de listas) o `.txt/.csv` (números separados por espacios o comas).
- `-s, --start`: inicio `r c` o `r,c` (default `0 0`).
- `-e, --end`: destino `r c` o `r,c` (default última celda).
- `-n, --neighbors`: `4` (N,S,E,O) o `8` (con diagonales).
- `-m, --mode` (solo advanced): `bool` | `distance` | `path`.
- `-p, --passable`: valor de celda transitable (default `1`).

## Ejemplos

```bash
# Bool rápido con ejemplo integrado (BFS por defecto)
python BFS.py --version simple

# Distancia mínima en pasos (BFS)
python BFS.py --version advanced --mode distance

# Ruta completa con diagonales y archivo JSON (BFS)
python BFS.py -i matriz.json -n 8 --version advanced --mode path

# DFS: existencia/ruta (no mínima garantizada)
python BFS.py --algo dfs --version simple
python BFS.py --algo dfs --version advanced --mode path

# Punto de inicio/destino personalizados
python BFS.py -s 0,0 -e 4,7 --version advanced -m bool
```

## Formato de entrada (texto)

```
1, 1, 0, 1
0, 1, 1, 1
0, 0, 1, 0
```

## Flujo (mermaid)

```mermaid
flowchart TD
  A["Entrada: grid + flags CLI"] --> B["Validación y parsing"]
  B --> X{Algoritmo}
  X -- bfs --> C{Versión}
  X -- dfs --> C
  C -- simple --> D["Salida: bool"]
  C -- advanced --> G{Modo}
  G -- bool --> D
  G -- distance --> H["Pasos (mínimos solo con BFS)"]
  G -- path --> I["Ruta (mínima solo con BFS)"]
```

## ¿Por qué BFS es lo más acertado?
- Ruta mínima: en rejillas no ponderadas, garantiza el menor número de pasos.
- Salidas útiles: calcular `distance` y reconstruir `path` es directo.
- Estable en Python: evita límites de recursión frecuentes en DFS recursivo.
- Misma complejidad asintótica que DFS en el peor caso (O(N·M)).
- Nota: con `--algo dfs`, la distancia/ruta encontradas no son necesariamente mínimas (se mostrará un aviso).

## Notas
- La distancia es el número de movimientos (aristas).
- Si inicio o destino no son transitables: `False`, `-1` o `[]` según el modo.
- Con DFS + modo distance/path aparece aviso en stderr sobre no optimalidad.