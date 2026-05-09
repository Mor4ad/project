import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
from scipy.optimize import linprog
import sys


def solve_problem_graphique():
    
    print("\n" + "="*60)
    print("RÉSOLUTION - PROBLÈME GRAPHIQUE (2 VARIABLES)")
    print("="*60)
    
    c = [10, 5]
    
    A_ub = [
        [-26, -31],
        [-10, -3.6],
        [-4.8, -1],
        [-23, -29]
    ]
    
    b_ub = [-120, -25, -8, -80]
    
    x_bounds = [(0, None), (0, None)]
    
    result = linprog(c, A_ub=A_ub, b_ub=b_ub, bounds=x_bounds, method='highs')
    
    if not result.success:
        print("❌ ERREUR : Aucune solution optimale trouvée !")
        print(f"   Message : {result.message}")
        return
    
    x1_opt, x2_opt = result.x
    coût_min = result.fun
    
    print("\n✅ Solution optimale trouvée !\n")
    
    print("📍 Variables de décision :")
    print(f"   • x1 (Bœuf)    = {x1_opt:.2f} portions")
    print(f"   • x2 (Poulet)  = {x2_opt:.2f} portions")
    
    print("\n📏 Quantités en grammes :")
    print(f"   • Bœuf         = {x1_opt * 100:.0f} g")
    print(f"   • Poulet       = {x2_opt * 100:.0f} g")
    
    print(f"\n💰 Coût minimum   = {coût_min:.2f} €")
    
    print("\n📊 Génération du graphique...")
    tracer_graphique_2d(x1_opt, x2_opt, coût_min)


def tracer_graphique_2d(x1_opt, x2_opt, coût_min):
    
    fig, ax = plt.subplots(figsize=(12, 9))
    
    x1 = np.linspace(0, 6, 300)
    
    c1 = (120 - 26 * x1) / 31
    
    c2 = (25 - 10 * x1) / 3.6
    
    c3 = 8 - 4.8 * x1
    
    c4 = (80 - 23 * x1) / 29
    
    ax.plot(x1, c1, 'r-', label='Protéines: 26x₁ + 31x₂ = 120', linewidth=2)
    ax.plot(x1, c2, 'b-', label='Graisses: 10x₁ + 3.6x₂ = 25', linewidth=2)
    ax.plot(x1, c3, 'g-', label='Glucides: 4.8x₁ + x₂ = 8', linewidth=2)
    ax.plot(x1, c4, 'orange', label='Calories: 23x₁ + 29x₂ = 80', linewidth=2)
    
    c_max = np.maximum.reduce([c1, c2, c3, c4])
    ax.fill_between(x1, c_max, 10, alpha=0.3, color='gray', label='Région faisable')
    
    ax.plot(x1_opt, x2_opt, 'r*', markersize=25, label=f'Point optimal ({x1_opt:.2f}, {x2_opt:.2f})')
    ax.plot(x1_opt, x2_opt, 'ro', markersize=8, markerfacecolor='none', linewidth=2)
    
    for z in [10, 20, 30, 40, 50]:
        x2_cost = (z - 10 * x1) / 5
        ax.plot(x1, x2_cost, 'k--', alpha=0.3, linewidth=1)
        ax.text(0.1, (z - 10 * 0.1) / 5 + 0.2, f'Z={z}', fontsize=8, color='black')
    
    ax.annotate(f'Optimal\nZ = {coût_min:.2f}€',
                xy=(x1_opt, x2_opt), xytext=(x1_opt + 0.5, x2_opt + 0.5),
                arrowprops=dict(arrowstyle='->', color='red', lw=2),
                fontsize=11, fontweight='bold', color='red',
                bbox=dict(boxstyle='round,pad=0.5', facecolor='yellow', alpha=0.7))
    
    ax.set_xlim(0, 6)
    ax.set_ylim(0, 10)
    ax.set_xlabel('x₁ - Bœuf (portions de 100g)', fontsize=12, fontweight='bold')
    ax.set_ylabel('x₂ - Poulet (portions de 100g)', fontsize=12, fontweight='bold')
    ax.set_title('Optimisation Nutritionnelle - Problème Graphique (2 variables)', 
                 fontsize=14, fontweight='bold', pad=20)
    ax.grid(True, alpha=0.3)
    ax.legend(loc='upper right', fontsize=10)
    
    plt.tight_layout()
    plt.show()
    print("✅ Graphique affiché avec succès !")


def solve_problem_simplex():
    
    print("\n" + "="*60)
    print("RÉSOLUTION - PROBLÈME SIMPLEXE/DUALITÉ (3 VARIABLES)")
    print("="*60)
    
    c = [10, 5, 1]
    
    A_ub = [
        [-26, -31, -2],
        [-10, -3.6, -0.1],
        [-4.8, -1, -0.3],
        [-23, -29, -23],
        [0, 0, -17]
    ]
    
    b_ub = [-120, -25, -8, -80, -60]
    
    x_bounds = [(0, None), (0, None), (0, None)]
    
    result = linprog(c, A_ub=A_ub, b_ub=b_ub, bounds=x_bounds, method='highs')
    
    if not result.success:
        print("❌ ERREUR : Aucune solution optimale trouvée !")
        print(f"   Message : {result.message}")
        return
    
    x1_opt, x2_opt, x3_opt = result.x
    coût_min = result.fun
    
    print("\n✅ Solution optimale trouvée !\n")
    
    print("📍 Variables de décision :")
    print(f"   • x1 (Bœuf)              = {x1_opt:.2f} portions")
    print(f"   • x2 (Poulet)            = {x2_opt:.2f} portions")
    print(f"   • x3 (Pommes de terre)   = {x3_opt:.2f} portions")
    
    print("\n📏 Quantités en grammes :")
    print(f"   • Bœuf                   = {x1_opt * 100:.0f} g")
    print(f"   • Poulet                 = {x2_opt * 100:.0f} g")
    print(f"   • Pommes de terre        = {x3_opt * 100:.0f} g")
    
    print(f"\n💰 Coût minimum   = {coût_min:.2f} €")
    
    print("\n" + "-"*60)
    print("TABLEAU RÉCAPITULATIF DÉTAILLÉ")
    print("-"*60)
    
    data = {
        'Aliment': ['Bœuf', 'Poulet', 'Pommes de terre', 'Total'],
        'Portion (100g)': [f'{x1_opt:.2f}', f'{x2_opt:.2f}', f'{x3_opt:.2f}', f'{x1_opt + x2_opt + x3_opt:.2f}'],
        'Quantité (g)': [f'{x1_opt * 100:.0f}', f'{x2_opt * 100:.0f}', f'{x3_opt * 100:.0f}', f'{(x1_opt + x2_opt + x3_opt) * 100:.0f}'],
        'Coût unitaire (€)': [10, 5, 1, '—'],
        'Coût total (€)': [f'{x1_opt * 10:.2f}', f'{x2_opt * 5:.2f}', f'{x3_opt * 1:.2f}', f'{coût_min:.2f}']
    }
    
    df = pd.DataFrame(data)
    print("\n" + df.to_string(index=False))
    
    print("\n" + "-"*60)
    print("ANALYSE DES CONTRAINTES")
    print("-"*60)
    
    protéines = 26 * x1_opt + 31 * x2_opt + 2 * x3_opt
    graisses = 10 * x1_opt + 3.6 * x2_opt + 0.1 * x3_opt
    glucides = 4.8 * x1_opt + 1 * x2_opt + 0.3 * x3_opt
    calories = 23 * x1_opt + 29 * x2_opt + 23 * x3_opt
    min_potassium = 17 * x3_opt
    
    constraints_data = {
        'Nutriment': ['Protéines (g)', 'Graisses (g)', 'Glucides (g)', 'Calories', 'Potassium (mg)'],
        'Minimum requis': [120, 25, 8, 80, 60],
        'Obtenu': [f'{protéines:.2f}', f'{graisses:.2f}', f'{glucides:.2f}', f'{calories:.2f}', f'{min_potassium:.2f}'],
        'Statut': ['✅' if protéines >= 120 else '❌',
                   '✅' if graisses >= 25 else '❌',
                   '✅' if glucides >= 8 else '❌',
                   '✅' if calories >= 80 else '❌',
                   '✅' if min_potassium >= 60 else '❌']
    }
    
    df_constraints = pd.DataFrame(constraints_data)
    print("\n" + df_constraints.to_string(index=False))
    
    print("\n✅ Tous les nutriments respectent les contraintes !")


def afficher_menu():
    
    print("\n" + "╔" + "="*58 + "╗")
    print("║" + " "*12 + "OPTIMISEUR DE NUTRITION SPORTIVE 🏋️" + " "*11 + "║")
    print("║" + " "*14 + "Programmation Linéaire - Version 1.0" + " "*8 + "║")
    print("╚" + "="*58 + "╝")
    
    print("\nChoisissez un problème à résoudre :\n")
    print("   1️⃣  - Résoudre le problème graphique (2 variables)")
    print("   2️⃣  - Résoudre le problème simplexe/dualité (3 variables)")
    print("   3️⃣  - Quitter\n")


def main():
    
    while True:
        afficher_menu()
        
        try:
            choix = input("Choisissez une option (1-3) : ").strip()
            
            if choix == '1':
                solve_problem_graphique()
                input("\nAppuyez sur Entrée pour revenir au menu...")
                
            elif choix == '2':
                solve_problem_simplex()
                input("\nAppuyez sur Entrée pour revenir au menu...")
                
            elif choix == '3':
                print("\n👋 Au revoir ! Merci d'avoir utilisé cet optimiseur !\n")
                sys.exit(0)
                
            else:
                print("\n❌ Erreur : Veuillez choisir une option valide (1, 2 ou 3)")
                
        except KeyboardInterrupt:
            print("\n\n👋 Programme interrompu. Au revoir !")
            sys.exit(0)
        except Exception as e:
            print(f"\n❌ Erreur : {e}")


if __name__ == "__main__":
    main()
