from collections import deque
from typing import List, Sequence, Tuple, Optional, Literal, Union
import argparse
import json

Resultado = Union[bool, int, List[Tuple[int, int]]]

def _validar_grid(grid: Sequence[Sequence[int]]) -> Tuple[int, int]:
    """Valida que "grid" sea rectangular y no vacío, retornando (filas, cols)."""
    if not grid or not grid[0]:
        raise ValueError("La matriz está vacía o mal formada.")
    cols = len(grid[0])
    for fila in grid:
        if len(fila) != cols:
            raise ValueError("La matriz no es rectangular.")
    return len(grid), cols


# ============================================================================
# VERSIÓN SIMPLE: Solo verifica existencia de ruta (sí/no)
# ============================================================================

def bfs_simple(
    grid: Sequence[Sequence[int]],
    start: Tuple[int, int] = (0, 0),
    goal: Optional[Tuple[int, int]] = None,
    neighbors: Literal[4, 8] = 4,
    passable_value: int = 1,
) -> bool:
    """
    BFS minimalista: solo retorna True/False si existe ruta.
    
    - neighbors: 4 (N,S,E,O) o 8 (incluye diagonales)
    - passable_value: valor que indica celda transitable
    """
    filas, cols = _validar_grid(grid)
    
    goal = goal if goal is not None else (filas - 1, cols - 1)
    sr, sc = start
    gr, gc = goal
    
    # Validaciones básicas
    if not (0 <= sr < filas and 0 <= sc < cols):
        raise ValueError("Coordenadas de inicio fuera de rango.")
    if not (0 <= gr < filas and 0 <= gc < cols):
        raise ValueError("Coordenadas de destino fuera de rango.")
    
    if grid[sr][sc] != passable_value or grid[gr][gc] != passable_value:
        return False
    
    # Direcciones según "neighbors"
    if neighbors == 8:
        direcciones = [(1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (1, -1), (-1, 1), (-1, -1)]
    else:
        direcciones = [(1, 0), (-1, 0), (0, 1), (0, -1)]
    
    visitado = set()
    q = deque([(sr, sc)])
    visitado.add((sr, sc))
    
    while q:
        r, c = q.popleft()
        if (r, c) == (gr, gc):
            return True
        
        for dr, dc in direcciones:
            nr, nc = r + dr, c + dc
            if (0 <= nr < filas and 0 <= nc < cols and 
                (nr, nc) not in visitado and 
                grid[nr][nc] == passable_value):
                visitado.add((nr, nc))
                q.append((nr, nc))
    
    return False


# ============================================================================
# DFS SIMPLE: Solo existencia de ruta (sí/no)
# ============================================================================

def dfs_simple(
    grid: Sequence[Sequence[int]],
    start: Tuple[int, int] = (0, 0),
    goal: Optional[Tuple[int, int]] = None,
    neighbors: Literal[4, 8] = 4,
    passable_value: int = 1,
) -> bool:
    """
    DFS iterativo minimalista: retorna True/False si existe ruta.
    No garantiza la ruta mínima.
    """
    filas, cols = _validar_grid(grid)

    goal = goal if goal is not None else (filas - 1, cols - 1)
    sr, sc = start
    gr, gc = goal

    if not (0 <= sr < filas and 0 <= sc < cols):
        raise ValueError("Coordenadas de inicio fuera de rango.")
    if not (0 <= gr < filas and 0 <= gc < cols):
        raise ValueError("Coordenadas de destino fuera de rango.")

    if grid[sr][sc] != passable_value or grid[gr][gc] != passable_value:
        return False

    if neighbors == 8:
        direcciones = [(1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (1, -1), (-1, 1), (-1, -1)]
    else:
        direcciones = [(1, 0), (-1, 0), (0, 1), (0, -1)]

    visitado = set([(sr, sc)])
    stack: List[Tuple[int, int]] = [(sr, sc)]

    while stack:
        r, c = stack.pop()
        if (r, c) == (gr, gc):
            return True
        for dr, dc in direcciones:
            nr, nc = r + dr, c + dc
            if (
                0 <= nr < filas and 0 <= nc < cols and
                (nr, nc) not in visitado and
                grid[nr][nc] == passable_value
            ):
                visitado.add((nr, nc))
                stack.append((nr, nc))
    return False


# ============================================================================
# VERSIÓN AVANZADA: Múltiples modos (bool, distancia, ruta)
# ============================================================================


def bfs(
    grid: Sequence[Sequence[int]],
    start: Tuple[int, int] = (0, 0),
    goal: Optional[Tuple[int, int]] = None,
    neighbors: Literal[4, 8] = 4,
    return_mode: Literal["bool", "distance", "path"] = "bool",
    passable_value: int = 1,
) -> Resultado:
    """
    BFS avanzado en una rejilla para comprobar/obtener ruta entre "start" y "goal".

    - neighbors: 4 (N,S,E,O) o 8 (incluye diagonales)
    - return_mode: "bool" (existe ruta), "distance" (nº de pasos), "path" (lista de coordenadas)
    - passable_value: valor que indica celda transitable
    """
    filas, cols = _validar_grid(grid)

    goal = goal if goal is not None else (filas - 1, cols - 1)
    sr, sc = start
    gr, gc = goal

    if not (0 <= sr < filas and 0 <= sc < cols):
        raise ValueError("Coordenadas de inicio fuera de rango.")
    if not (0 <= gr < filas and 0 <= gc < cols):
        raise ValueError("Coordenadas de destino fuera de rango.")

    if grid[sr][sc] != passable_value or grid[gr][gc] != passable_value:
        if return_mode == "bool":
            return False
        return [] if return_mode == "path" else -1

    # Direcciones según "neighbors"
    if neighbors == 8:
        direcciones: List[Tuple[int, int]] = [
            (1, 0), (-1, 0), (0, 1), (0, -1),  # 4-neigh
            (1, 1), (1, -1), (-1, 1), (-1, -1)  # diagonales
        ]
    else:
        direcciones = [(1, 0), (-1, 0), (0, 1), (0, -1)]

    q = deque([(sr, sc)])
    visitado = [[False] * cols for _ in range(filas)]
    visitado[sr][sc] = True
    previo: List[List[Optional[Tuple[int, int]]]] = [[None] * cols for _ in range(filas)]

    while q:
        r, c = q.popleft()
        if (r, c) == (gr, gc):
            if return_mode == "bool":
                return True
            # reconstruir ruta
            ruta: List[Tuple[int, int]] = []
            cur = (r, c)
            while cur is not None:
                ruta.append(cur)
                pr = previo[cur[0]][cur[1]]
                cur = pr
            ruta.reverse()
            if return_mode == "path":
                return ruta
            # distancia en nº de pasos (movimientos)
            return max(0, len(ruta) - 1)

        for dr, dc in direcciones:
            nr, nc = r + dr, c + dc
            if 0 <= nr < filas and 0 <= nc < cols:
                if not visitado[nr][nc] and grid[nr][nc] == passable_value:
                    visitado[nr][nc] = True
                    previo[nr][nc] = (r, c)
                    q.append((nr, nc))

    # No encontrada
    if return_mode == "bool":
        return False
    return [] if return_mode == "path" else -1


# ============================================================================
# DFS AVANZADO: admite bool, distance y path (no mínimos garantizados)
# ============================================================================

def dfs(
    grid: Sequence[Sequence[int]],
    start: Tuple[int, int] = (0, 0),
    goal: Optional[Tuple[int, int]] = None,
    neighbors: Literal[4, 8] = 4,
    return_mode: Literal["bool", "distance", "path"] = "bool",
    passable_value: int = 1,
) -> Resultado:
    """
    DFS iterativo en rejilla. Para `distance` y `path` devuelve una ruta encontrada,
    pero no garantiza que sea la mínima.
    """
    filas, cols = _validar_grid(grid)

    goal = goal if goal is not None else (filas - 1, cols - 1)
    sr, sc = start
    gr, gc = goal

    if not (0 <= sr < filas and 0 <= sc < cols):
        raise ValueError("Coordenadas de inicio fuera de rango.")
    if not (0 <= gr < filas and 0 <= gc < cols):
        raise ValueError("Coordenadas de destino fuera de rango.")

    if grid[sr][sc] != passable_value or grid[gr][gc] != passable_value:
        if return_mode == "bool":
            return False
        return [] if return_mode == "path" else -1

    if neighbors == 8:
        direcciones: List[Tuple[int, int]] = [
            (1, 0), (-1, 0), (0, 1), (0, -1),
            (1, 1), (1, -1), (-1, 1), (-1, -1)
        ]
    else:
        direcciones = [(1, 0), (-1, 0), (0, 1), (0, -1)]

    visitado = [[False] * cols for _ in range(filas)]
    previo: List[List[Optional[Tuple[int, int]]]] = [[None] * cols for _ in range(filas)]
    stack: List[Tuple[int, int]] = [(sr, sc)]
    visitado[sr][sc] = True

    while stack:
        r, c = stack.pop()
        if (r, c) == (gr, gc):
            if return_mode == "bool":
                return True
            ruta: List[Tuple[int, int]] = []
            cur: Optional[Tuple[int, int]] = (r, c)
            while cur is not None:
                ruta.append(cur)
                cur = previo[cur[0]][cur[1]]
            ruta.reverse()
            if return_mode == "path":
                return ruta
            return max(0, len(ruta) - 1)

        for dr, dc in direcciones:
            nr, nc = r + dr, c + dc
            if 0 <= nr < filas and 0 <= nc < cols:
                if not visitado[nr][nc] and grid[nr][nc] == passable_value:
                    visitado[nr][nc] = True
                    previo[nr][nc] = (r, c)
                    stack.append((nr, nc))

    if return_mode == "bool":
        return False
    return [] if return_mode == "path" else -1


def ruta_posible(
    grid: Sequence[Sequence[int]],
    neighbors: Literal[4, 8] = 4,
    passable_value: int = 1,
) -> bool:
    """
    Compatibilidad con la versión original: ruta desde (0,0) a (fin) en 4/8 direcciones.
    """
    return bool(
        bfs(
            grid,
            start=(0, 0),
            goal=None,
            neighbors=neighbors,
            return_mode="bool",
            passable_value=passable_value,
        )
    )


def cargar_matriz(path: Optional[str]) -> List[List[int]]:
    """
    Carga una matriz desde JSON (.json) o texto (.txt/.csv) con números separados.
    Si path es None, retorna un ejemplo por defecto.
    """
    if not path:
        return [
            [1, 1, 0],
            [0, 1, 1],
            [0, 0, 1],
        ]

    if path.lower().endswith(".json"):
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)

    # Texto plano: cada línea es una fila, números separados por espacios o comas
    matriz: List[List[int]] = []
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            # admite espacios o comas
            tokens = [t for t in line.replace(",", " ").split() if t]
            matriz.append([int(t) for t in tokens])
    return matriz


def parse_coords(text: str) -> Tuple[int, int]:
    parts = text.replace(",", " ").split()
    if len(parts) != 2:
        raise argparse.ArgumentTypeError("Coordenadas deben ser dos enteros: 'r c' o 'r,c'.")
    try:
        return int(parts[0]), int(parts[1])
    except ValueError:
        raise argparse.ArgumentTypeError("Coordenadas inválidas (no enteros).")


def main():
    parser = argparse.ArgumentParser(
        description="BFS/DFS en rejilla: elige algoritmo y versión."
    )
    parser.add_argument(
        "-v", "--version", choices=["simple", "advanced"], default="advanced",
        help="Versión: 'simple' (solo sí/no) o 'advanced' (bool/distancia/ruta)"
    )
    parser.add_argument(
        "-a", "--algo", choices=["bfs", "dfs"], default="bfs",
        help="Algoritmo de búsqueda: bfs (mínimo garantizado) o dfs"
    )
    parser.add_argument(
        "-i", "--input", help="Ruta a archivo de matriz (.json, .txt, .csv)", default=None
    )
    parser.add_argument(
        "-s", "--start", type=parse_coords, default=(0, 0), help="Inicio 'r c' o 'r,c'"
    )
    parser.add_argument(
        "-e", "--end", type=parse_coords, default=None, help="Destino 'r c' o 'r,c' (por defecto: última celda)"
    )
    parser.add_argument(
        "-n", "--neighbors", type=int, choices=[4, 8], default=4, help="Vecindad: 4 u 8"
    )
    parser.add_argument(
        "-m", "--mode", choices=["bool", "distance", "path"], default="bool",
        help="Salida (solo para versión advanced): bool, distancia o ruta"
    )
    parser.add_argument(
        "-p", "--passable", type=int, default=1, help="Valor de celda transitable (por defecto 1)"
    )

    args = parser.parse_args()
    grid = cargar_matriz(args.input)
    
    if args.version == "simple":
        # Versión simple: solo retorna bool
        if args.algo == "bfs":
            resultado = bfs_simple(
                grid,
                start=args.start,
                goal=args.end,
                neighbors=args.neighbors,  # type: ignore[arg-type]
                passable_value=args.passable,
            )
        else:
            resultado = dfs_simple(
                grid,
                start=args.start,
                goal=args.end,
                neighbors=args.neighbors,  # type: ignore[arg-type]
                passable_value=args.passable,
            )
        print(resultado)
    else:
        # Versión avanzada: flexible
        if args.algo == "bfs":
            resultado = bfs(
                grid,
                start=args.start,
                goal=args.end,
                neighbors=args.neighbors,  # type: ignore[arg-type]
                return_mode=args.mode,      # type: ignore[arg-type]
                passable_value=args.passable,
            )
        else:
            resultado = dfs(
                grid,
                start=args.start,
                goal=args.end,
                neighbors=args.neighbors,  # type: ignore[arg-type]
                return_mode=args.mode,      # type: ignore[arg-type]
                passable_value=args.passable,
            )
        
        # Aviso si DFS y mode es distance/path
        if args.algo == "dfs" and args.mode in ["distance", "path"]:
            print("[DFS] ⚠️ La ruta/distancia encontrada NO es necesariamente mínima.", file=__import__("sys").stderr)
        
        if args.mode == "bool":
            print(bool(resultado))
        elif args.mode == "distance":
            print(int(resultado))
        else:
            # path
            ruta: List[Tuple[int, int]] = list(resultado) if resultado else []
            print(ruta)


if __name__ == "__main__":
    main()
