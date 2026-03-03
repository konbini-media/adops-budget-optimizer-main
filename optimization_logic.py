# optimization_logic.py
from scipy.optimize import linprog
import numpy as np


def run_linear_optimization(
    # Coefficient pour la variable x dans la fonction objectif (CPM avec objectif de clics)
    c_val_x: float,
    # Coefficient pour la variable y dans la fonction objectif (CPM avec objectif d'impressions)
    c_val_y: float,
    a_row1_col1: float,  # Coefficient A[0,0] de la matrice de contraintes
    a_row1_col2: float,  # Coefficient A[0,1] de la matrice de contraintes
    b_val1: float,      # Valeur b[0] de la contrainte 1
    a_row2_col1: float,  # Coefficient A[1,0] de la matrice de contraintes
    a_row2_col2: float,  # Coefficient A[1,1] de la matrice de contraintes
    b_val2: float       # Valeur b[1] de la contrainte 2
) -> dict:
    """
    Exécute un problème d'optimisation linéaire avec les paramètres fournis.

    La fonction objectif est de minimiser : c_val_x * x + c_val_y * y
    Sous les contraintes :
    a_row1_col1 * x + a_row1_col2 * y <= b_val1
    a_row2_col1 * x + a_row2_col2 * y <= b_val2
    x >= 0, y >= 0

    Args:
        c_val_x (float): Coefficient de x dans la fonction objectif (CPM avec objectif de clics).
        c_val_y (float): Coefficient de y dans la fonction objectif (CPM avec objectif d'impressions).
        a_row1_col1 (float): Coefficient A[0,0] de la matrice de contraintes.
        a_row1_col2 (float): Coefficient A[0,1] de la matrice de contraintes.
        b_val1 (float): Valeur b[0] de la contrainte 1.
        a_row2_col1 (float): Coefficient A[1,0] de la matrice de contraintes.
        a_row2_col2 (float): Coefficient A[1,1] de la matrice de contraintes.
        b_val2 (float): Valeur b[1] de la contrainte 2.

    Returns:
        dict: Dictionnaire contenant les résultats de linprog (succès, x, fun, message).
    """
    # Vecteur des coefficients de la fonction objectif
    c = [c_val_x, c_val_y]

    # Matrice des coefficients des contraintes (A_ub)
    A = [
        [a_row1_col1, a_row1_col2],
        [a_row2_col1, a_row2_col2]
    ]

    # Vecteur des limites des contraintes (b_ub)
    b = [b_val1, b_val2]

    # Bornes des variables : x >= 0, y >= 0
    x_bounds = (0, None)
    y_bounds = (0, None)

    try:
        # Résolution du problème d'optimisation linéaire
        res = linprog(c, A_ub=A, b_ub=b, bounds=[
                      x_bounds, y_bounds], method='highs')

        # Retourne un dictionnaire avec les informations pertinentes
        return {
            "success": res.success,
            # Convertir en liste pour l'affichage
            "x": res.x.tolist() if res.success else [0, 0],
            "fun": res.fun,
            "message": res.message
        }
    except Exception as e:
        # Gérer les erreurs potentielles lors de l'exécution de linprog
        return {
            "success": False,
            "x": [0, 0],
            "fun": 0.0,
            "message": f"Erreur lors du calcul : {str(e)}"
        }
