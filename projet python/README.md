# Nutrition LP Optimizer 🏋️

Une application Python complète pour optimiser les besoins alimentaires journaliers d'un athlète en minimisant le coût total à l'aide de la **programmation linéaire**.

## 📋 Vue d'ensemble

Ce projet résout deux problèmes d'optimisation :

### **Problème 1 : Méthode Graphique (2 variables)**
- Optimise la sélection entre **bœuf** et **poulet**
- Utilise la méthode graphique pour visualiser la région faisable
- Idéal pour comprendre les concepts de base de la PL

### **Problème 2 : Méthode du Simplexe (3 variables)**
- Optimise la sélection entre **bœuf**, **poulet** et **pommes de terre**
- Plus réaliste et flexible
- Génère un tableau récapitulatif détaillé

## 🎯 Objectif

Minimiser le coût total d'une alimentation quotidienne d'un athlète tout en respectant les contraintes nutritionnelles :
- Protéines
- Graisses
- Glucides
- Autres nutriments

## 🚀 Installation

### Prérequis
- Python 3.8+
- pip (gestionnaire de paquets Python)

### Étapes

1. **Cloner ou télécharger le projet**
```bash
cd nutrition_lp_optimizer
```

2. **Installer les dépendances**
```bash
pip install -r requirements.txt
```

3. **Lancer l'application**
```bash
python main.py
```

## 📦 Technologies utilisées

- **scipy.optimize.linprog** : Résolution de problèmes de programmation linéaire
- **matplotlib** : Visualisation graphique des contraintes et solutions
- **numpy** : Calculs numériques
- **pandas** : Gestion et affichage des données tabulaires

## 📁 Structure du projet

```
nutrition_lp_optimizer/
├── main.py              # Point d'entrée - Menu console
├── requirements.txt     # Dépendances du projet
└── README.md           # Documentation (ce fichier)
```

## 🔧 Utilisation

Au lancement, vous verrez un menu avec 3 options :

```
╔════════════════════════════════════════╗
║  OPTIMISEUR DE NUTRITION SPORTIVE 🏋️   ║
╚════════════════════════════════════════╝

1️⃣  - Résoudre le problème graphique (2 variables)
2️⃣  - Résoudre le problème simplexe/dualité (3 variables)
3️⃣  - Quitter

Choisissez une option (1-3) : 
```

### Option 1 : Problème Graphique (2 variables)

Résout l'optimisation avec :
- **x1** = Bœuf (portions de 100g)
- **x2** = Poulet (portions de 100g)

**Résultat** : 
- Valeurs optimales (x1, x2)
- Quantités en grammes
- Coût minimal
- Graphique avec contraintes et point optimal

### Option 2 : Problème du Simplexe (3 variables)

Résout l'optimisation avec :
- **x1** = Bœuf (portions de 100g)
- **x2** = Poulet (portions de 100g)
- **x3** = Pommes de terre (portions de 100g)

**Résultat** :
- Valeurs optimales (x1, x2, x3)
- Quantités en grammes
- Coût minimal
- Tableau récapitulatif pandas

## 📊 Exemple de résultat

### Problème Graphique
```
╔═══════════════════════════════════════════════════╗
║         RÉSULTAT - PROBLÈME GRAPHIQUE 📈          ║
╚═══════════════════════════════════════════════════╝

✅ Solution optimale trouvée !

📍 Variables de décision :
   • x1 (Bœuf)    = 1.23 portions
   • x2 (Poulet)  = 2.45 portions

📏 Quantités en grammes :
   • Bœuf         = 123 g
   • Poulet       = 245 g

💰 Coût minimum   = 24.35 €
```

### Problème du Simplexe
```
╔═══════════════════════════════════════════════════╗
║       RÉSULTAT - PROBLÈME SIMPLEXE/DUALITÉ 📊     ║
╚═══════════════════════════════════════════════════╝

✅ Solution optimale trouvée !

📍 Variables de décision :
   • x1 (Bœuf)             = 0.85 portions
   • x2 (Poulet)           = 1.92 portions
   • x3 (Pommes de terre)  = 3.53 portions

📏 Quantités en grammes :
   • Bœuf                  = 85 g
   • Poulet                = 192 g
   • Pommes de terre       = 353 g

💰 Coût minimum   = 18.92 €
```

## 📈 Graphiques

Le programme génère un graphique matplotlib montrant :

### Problème Graphique (2D)
- Chaque contrainte représentée par une droite
- La région faisable (solution grise)
- Le point optimal (marqué en rouge)
- Les gradients pour la fonction objectif

### Explication des contraintes

**Exemple - Contrainte 1 : 26x1 + 31x2 ≥ 120**
- Cela représente les **protéines** minimum requises
- 26g de protéines par portion de bœuf
- 31g de protéines par portion de poulet
- Au minimum 120g de protéines par jour

## 💡 Concepts clés

### Programmation Linéaire (PL)
- **Variables de décision** : x1, x2, x3 (quantités à choisir)
- **Fonction objectif** : Minimiser le coût = 10x1 + 5x2 + 1x3
- **Contraintes** : Inégalités linéaires (nutriments minimum)

### Méthode du Simplexe
- Algorithme itératif pour résoudre les PL
- Fonctionne avec 2, 3, 4 ou plus de variables
- Complexité : O(m × n²) en moyenne

### Dualité en PL
- Chaque problème primal a un problème dual associé
- Les solutions optimales sont liées (valeur objectif identique)
- Utile pour l'analyse de sensibilité

## 🎓 Cas d'utilisation pédagogique

Ce projet est parfait pour :
- **Étudiants en Mathématiques** : Visualiser les concepts de PL
- **Étudiants en Informatique** : Comprendre les algorithmes d'optimisation
- **Étudiants en Gestion** : Optimisation des ressources/coûts
- **Étudiants en Nutrition** : Planification diététique optimale

## 📚 Ressources complémentaires

- [Scipy.optimize.linprog documentation](https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.linprog.html)
- [Introduction à la Programmation Linéaire](https://fr.wikipedia.org/wiki/Programmation_lin%C3%A9aire)
- [Méthode du Simplexe](https://fr.wikipedia.org/wiki/M%C3%A9thode_du_simplexe)

## 🤝 Contribution

Les améliorations sont bienvenues ! Vous pouvez :
- Ajouter de nouvelles contraintes nutritionnelles
- Implémenter de nouveaux aliments
- Améliorer les visualisations graphiques
- Ajouter des analyses de sensibilité

## 📝 Licence

Ce projet est libre d'utilisation à des fins éducatives.

## ✍️ Auteur

Créé comme un projet d'enseignement en optimisation linéaire et programmation Python.

---

**Bon apprentissage ! 🚀**
