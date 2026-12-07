# Práctica 3: Programación Dinámica - Algoritmos Recursivos - Monte Carlo
# Algoritmia y Estructuras de Datos Avanzadas - Curso 2026-2027

import math
import random

# =============================================================================
# I. Alineamiento de Proteínas
# =============================================================================

# I.A Alineamiento Global: Needleman-Wunsch

def needleman_wunsch_matrix(seq1: str, seq2: str, match: int = 2, mismatch: int = -1, gap: int = -1) -> list[list[int]]:
    
    x = len (seq1) + 1
    y = len (seq2) + 1

    if x == 1 or y == 1:
        return [[]]

    
    matrix = [[0 for _ in range(y)] for _ in range(x)]

    matrix [0][0] = 0
    
    #Y posteriormente se rellenan 
    for r in range(1, x):
        matrix[x][0] = x*gap
    for c in range(1, y):
        matrix[0][c] = y*gap

    for r in range (1, x):
        for c in range (1, y):
            if seq2[r - 1] == seq1[c - 1]:
                score_diag = matrix[r - 1][c - 1] + match
            else:
                score_diag = matrix[r - 1][c - 1] + mismatch

            score_up = matrix[r - 1][c] + gap
            score_left = matrix[r][c - 1] + gap

            matrix[r][c] = max(score_up, score_left, score_diag)

    return matrix

def needleman_wunsch_backtracking(matrix: list[list[int]], seq1: str, seq2: str, match: int = 2, mismatch: int = -1, gap: int = -1) -> tuple[str, str, int]:

    i = len(seq2)
    j = len(seq1)
    
    total_score = matrix[i][j]
    
    al_seq1 = []
    al_seq2 = []

    while i > 0 or j > 0:
        if i > 0 and j > 0:
            if seq2[i - 1] == seq1[j - 1]:
                expected_diag = match
            else:
                expected_diag = mismatch
                
            if matrix[i][j] == matrix[i - 1][j - 1] + expected_diag:
                al_seq2.append(seq2[i - 1])
                al_seq1.append(seq1[j - 1])
                i -= 1
                j -= 1
                continue
        
        if i > 0 and matrix[i][j] == matrix[i - 1][j] + gap:
            al_seq2.append(seq2[i - 1])
            al_seq1.append('-')
            i -= 1
        elif j > 0 and matrix[i][j] == matrix[i][j - 1] + gap:
            al_seq2.append('-')
            al_seq1.append(seq1[j - 1])
            j -= 1
        else:
            # Desempate prioritario: diagonal > arriba > izquierda si las condiciones anteriores fallan por solapamiento de valores
            if i > 0 and j > 0:
                al_seq2.append(seq2[i - 1])
                al_seq1.append(seq1[j - 1])
                i -= 1
                j -= 1
            elif i > 0:
                al_seq2.append(seq2[i - 1])
                al_seq1.append('-')
                i -= 1
            else:
                al_seq2.append('-')
                al_seq1.append(seq1[j - 1])
                j -= 1

    al_seq1.reverse()
    al_seq2.reverse()

    return "".join(al_seq1), "".join(al_seq2), total_score

# I.B Alineamiento Local: Smith-Waterman

def smith_waterman_matrix(seq1: str, seq2: str, match: int = 2, mismatch: int = -1, gap: int = -1) -> list[list[int]]:

    x = len (seq1) + 1
    y = len (seq2) + 1

    if x == 1 or y == 1:
        return [[]]
    
        
    matrix = [[0 for _ in range(y)] for _ in range(x)]
    
    matrix [0][0] = 0
        
    #Y posteriormente se rellenan 
    for r in range(1, x):
        matrix[x][0] = 0
    for c in range(1, y):
        matrix[0][c] = 0

    for r in range (1, x):
        for c in range (1, y):
            if seq2[r - 1] == seq1[c - 1]:
                score_diag = matrix[r - 1][c - 1] + match
            else:
                score_diag = matrix[r - 1][c - 1] + mismatch
        
            score_up = matrix[r - 1][c] + gap
            score_left = matrix[r][c - 1] + gap
        
            matrix[r][c] = max(0, score_up, score_left, score_diag)
        
    return matrix

def smith_waterman_backtracking(matrix: list[list[int]], seq1: str, seq2: str, match: int = 2, mismatch: int = -1, gap: int = -1) -> tuple[str, str, int]:
    
    n = len(matrix)
    m = len(matrix[0])
    
    # Encontrar el primer valor máximo absoluto en toda la matriz
    max_val = -1
    max_i, max_j = 0, 0
    
    for i in range(n):
        for j in range(m):
            if matrix[i][j] > max_val:
                max_val = matrix[i][j]
                max_i, max_j = i, j

    i, j = max_i, max_j
    max_score = max_val
    
    al_seq1 = []
    al_seq2 = []

    # El backtracking se detiene al alcanzar una celda con valor 0
    while i > 0 and j > 0 and matrix[i][j] > 0:
        if seq2[i - 1] == seq1[j - 1]:
            expected_diag = match
        else:
            expected_diag = mismatch
            
        if matrix[i][j] == matrix[i - 1][j - 1] + expected_diag:
            al_seq2.append(seq2[i - 1])
            al_seq1.append(seq1[j - 1])
            i -= 1
            j -= 1
        elif matrix[i][j] == matrix[i - 1][j] + gap:
            al_seq2.append(seq2[i - 1])
            al_seq1.append('-')
            i -= 1
        elif matrix[i][j] == matrix[i][j - 1] + gap:
            al_seq2.append('-')
            al_seq1.append(seq1[j - 1])
            j -= 1
        else:
            break

    al_seq1.reverse()
    al_seq2.reverse()

    return "".join(al_seq1), "".join(al_seq2), max_score

# =============================================================================
# II. Optimización de Rutas en una Cuadrícula
# =============================================================================

# II.A Recursividad Ingenua (Enfoque de Fuerza Bruta)

def min_path_recursive(grid: list[list[int]], i: int, j: int) -> int:
    # Caso base 1: celda de inicio (0, 0)
    if i == 0 and j == 0:
        return grid[0][0]
    
    # Caso base 2: borde superior (solo se puede venir desde la izquierda)
    if i == 0:
        return grid[i][j] + min_path_recursive(grid, i, j - 1)
    
    # Caso base 3: borde izquierdo (solo se puede venir desde arriba)
    if j == 0:
        return grid[i][j] + min_path_recursive(grid, i - 1, j)
    
    # Caso general: elegimos el camino más barato entre venir de arriba o de la izquierda
    coste_arriba = min_path_recursive(grid, i - 1, j)
    coste_izquierda = min_path_recursive(grid, i, j - 1)
    
    return grid[i][j] + min(coste_arriba, coste_izquierda)

# II.B Programación Dinámica (Enfoque Bottom-Up)

def min_path_dp(grid: list[list[int]]) -> tuple[int, list[list[int]]]:
    N = len(grid)
    M = len(grid[0])
    
    # 1. Creamos una matriz N x M rellena de ceros
    dp = [[0 for _ in range(M)] for _ in range(N)]
    
    # 2. Caso base: esquina superior izquierda
    dp[0][0] = grid[0][0]
    
    # 3a. Rellenamos la primera fila (solo se puede venir desde la izquierda)
    for j in range(1, M):
        dp[0][j] = dp[0][j - 1] + grid[0][j]
        
    # 3b. Rellenamos la primera columna (solo se puede venir desde arriba)
    for i in range(1, N):
        dp[i][0] = dp[i - 1][0] + grid[i][0]
        
    # 4. Rellenamos el resto de la matriz fila por fila
    for i in range(1, N):
        for j in range(1, M):
            dp[i][j] = grid[i][j] + min(dp[i - 1][j], dp[i][j - 1])
            
    # Devolvemos el coste mínimo final (esquina inferior derecha) y la tabla dp completa
    return dp[N - 1][M - 1], dp

# II.C Reconstrucción de la Ruta Óptima

def get_optimal_path(grid: list[list[int]]) -> tuple[int, list[tuple[int, int]]]:
    # 1. Llamamos a la función del apartado II.B para obtener el coste mínimo y la matriz dp
    min_cost, dp = min_path_dp(grid)
    
    N = len(grid)
    M = len(grid[0])
    
    # 2. Empezamos desde la esquina inferior derecha (destino)
    i = N - 1
    j = M - 1
    path = [(i, j)]
    
    # 3. Retrocedemos hasta llegar al origen (0, 0)
    while i > 0 or j > 0:
        if i == 0:
            # En el borde superior, solo pudimos venir de la izquierda
            j -= 1
        elif j == 0:
            # En el borde izquierdo, solo pudimos venir de arriba
            i -= 1
        else:
            # En el interior, retrocedemos hacia el vecino con menor coste acumulado en dp
            if dp[i - 1][j] < dp[i][j - 1]:
                i -= 1
            else:
                j -= 1
        
        path.append((i, j))
        
    # 4. Invertimos la lista para que vaya desde (0, 0) hasta (N - 1, M - 1)
    path.reverse()
    
    return min_cost, path

# =============================================================================
# III. Simulación de Movimiento y Difusión mediante Caminata Aleatoria (Random Walk)
# =============================================================================

# III.A El comportamiento de una partícula individual

def simulate_single_walk(steps: int) -> tuple[float, float, float]:

    if steps == 0:
        return (0.0, 0.0, 0.0)

    x = 0.0
    y = 0.0

    for i in range(steps):
        theta = random.uniform(0, 2 * math.pi)
        x += math.cos(theta)
        y += math.sin(theta)

    distance = math.sqrt(math.pow(x,2) + math.pow(y,2))

    return x, y, distance

# III.B El enfoque de Monte Carlo y la Ley de Difusión

def monte_carlo_diffusion_simulation(num_particles: int, num_steps: int) -> float:

    if num_particles == 0:
        return 0.0

    sum_steps = 0.0
    for i in range (num_particles):
        _, _, steps = simulate_single_walk(num_steps)
        sum_steps += pow(steps,2)

    total = sum_steps/num_particles
    return total

# III.C Confinamiento y barreras absorbentes

def simulate_particle_with_barrier(steps: int, max_radius: float) -> bool:
    # 1. Posición inicial en el origen (0.0, 0.0)
    x = 0.0
    y = 0.0
    
    # 2. Simulamos paso a paso hasta el límite de pasos permitido
    for _ in range(steps):
        # Elegimos un ángulo aleatorio en [0, 2*pi) como pide el enunciado
        theta = random.uniform(0, 2 * math.pi)
        
        # Actualizamos las coordenadas (paso de longitud 1)
        x += math.cos(theta)
        y += math.sin(theta)
        
        # Calculamos la distancia euclidiana actual al origen (0, 0)
        distance = math.sqrt(x**2 + y**2)
        
        # Comprobamos si en este paso ha cruzado la barrera
        if distance > max_radius:
            return True
            
    # 3. Si completa todos los pasos sin superar max_radius, no ha escapado
    return False

def calculate_escape_probability(num_particles: int, num_steps: int, max_radius: float) -> float:
    # Protección por si se llamara con 0 partículas (evita división por cero)
    if num_particles <= 0:
        return 0.0
        
    # 1. Inicializamos un contador a 0 para ir sumando las partículas que logren salir
    escaped_count = 0
    
    # 2. Repetimos el experimento independiente para cada partícula
    for _ in range(num_particles):
        # Llamamos a la función del apartado III.C.1
        if simulate_particle_with_barrier(num_steps, max_radius):
            escaped_count += 1
            
    # 3. Calculamos la proporción (probabilidad entre 0.0 y 1.0)
    return escaped_count / num_particles