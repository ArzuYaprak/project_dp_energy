import json
import os
import random
from typing import List

INF = 10**9
SEED = 42

SIZES = {
    "small": 100,
    "medium": 300,
    "large": 800,
}

DENSITIES = {
    "sparse": 0.10,
    "medium": 0.30,
    "dense": 0.70,
}


def generate_matrix(n: int, edge_probability: float, min_weight: int = 1, max_weight: int = 20) -> List[List[int]]:
    """
    n x n boyutunda, yönlü ve pozitif ağırlıklı bir grafı
    komşuluk matrisi olarak üretir.

    Kurallar:
    - diagonal = 0
    - kenar varsa: [min_weight, max_weight] aralığında pozitif tamsayı
    - kenar yoksa: INF
    """
    matrix = []

    for i in range(n):
        row = []
        for j in range(n):
            if i == j:
                row.append(0)
            else:
                if random.random() < edge_probability:
                    row.append(random.randint(min_weight, max_weight))
                else:
                    row.append(INF)
        matrix.append(row)

    return matrix


def save_matrix(matrix: List[List[int]], filename: str) -> None:
    path = os.path.join(os.path.dirname(__file__), filename)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(matrix, f)


def main() -> None:
    random.seed(SEED)

    for size_name, n in SIZES.items():
        for density_name, prob in DENSITIES.items():
            filename = f"graph_{size_name}_{density_name}.json"
            matrix = generate_matrix(n, prob)
            save_matrix(matrix, filename)
            print(f"{filename} oluşturuldu. (n={n}, density={density_name}, p={prob})")


if __name__ == "__main__":
    main()