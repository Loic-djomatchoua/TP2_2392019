# 1- Nebula Strike 

  Ce jeu me rappelle mon enfance, c'est ainsi que m'est venu l'idée de le choisir, car il était disponible un peu partout autour de nous dans les salles d'arcade et sur les téléphones mobiles. Nebula Strike est un jeu d'arcade dans lequel un vaisseau se charge de tuer les ennemis aliens en face de lui. Ceci est la version de base , mais j'ai effectué certaines modifications pour le rendre un peu plus interessant à jouer. Le vaisseau se charge de tuer les aliens et les aliens projettent aussi des missiles pour rendre le jeu un peu plus complexe pour le joueur. Dans un premier temps, pour tuer les aliens , il faut que le joueur clique sur le bouton "Enter" pour tirer des missiles sans délai.

## 2-Fonctionnalités principales :

 | Fonctionnalité | Détail                                                                                                                |
| -------------- | --------------------------------------------------------------------------------------------------------------------- |
| Déplacement    | Flèches dans les 4 directions, vitesse de 5 px par image, bloqué aux bords de l'écran.                                |
| Tir            | Touche Entrée, un missile jaune monte à 10 px par image depuis le nez du vaisseau. Il n'y a pas de limite de cadence. |
| Vies           | 4 vies (Sante), affichées sous forme de cœurs rouges. Les cœurs perdus restent visibles en gris.                      |
| Dégâts         | Chaque missile ennemi retire une vie. Le contact avec un ennemi, boss compris, est mortel.                            |

   *Ennemis*
les aliens : leurs placements sont definis sous forme de grille espacée (couvrant 12 et 15 px) la moitié haute de l'écran
les sentinelles :3 unités en y = 320, avec des ecarts de 100, 120 et 160 px
boss:  apparait en haut au centre lorsque le score de 60 est atteint.

## 3- Structure du projet

```text
TP2_2392019/
├── main.py                 
├── jeu.py                   
├── configuration.py         
├── ressources.py           
├── evenements.py           
├── entite.py                
├── sante.py                 
├── minuteur.py              
├── deplacement.py          
├── missile.py               
├── motifs_tir.py            
├── vaisseau.py             
├── ennemis.py               
├── boss.py                 
├── fabrique_ennemis.py     
├── interface.py            
├── image/
│   ├── alien1.png          
│   ├── alien2.png           
│   └── boss.png             
├── pyproject.toml
├── README.md
└── LICENSE
````

# documentation d'installation 

# Nebula Strike : guide d'installation

## Prérequis

- **Python 3.10 ou plus récent** (développé avec Python 3.12 à 3.13).
- **pip**, ou **uv** si vous l'utilisez déjà.
- Un environnement graphique, car le jeu ouvre une fenêtre de 800×600.
- Les images du jeu : `alien1.png`, `alien2.png` et, facultatif, `boss.png`.

## 1. Récupérer le projet

Recuperer le projet via le lien hhtps sur GitHub au nom de TP2_2392019

Une fois avoir accès au projet, vous pourriez suivre les prochaines étapes:

## 2. Créer l'environnement et installer les dépendances

### Sur le terminal 

Entrer la commande 
uv add pygame pout télécharger le package Pygame
et ensuite entrer la commande 
uv add pytest pour télécharger le package pytest qui vous permettra de faire des tests unitaires


Une fois dans les installations des dépendances terminées, vous pourriez cliquer sur Run pour faire demarrer le projet ou simplement taper sur le clavier du terminal: 
uv run python main.py

# DOCUMENTATION UTILISATEUR 
# Nebula Strike : documentation utilisateur 

## 1. Présentation

**Nebula Strike** est un jeu de tir spatial en 2D (fenêtre de 800×600, 60 images par seconde). Le joueur pilote un vaisseau face à une flotte d'aliens, à des sentinelles qui le visent, puis à un boss à phases.

Objectifs techniques du projet :

- Séparer strictement la logique métier (modèle) de l'affichage (vue).
- Appliquer la programmation orientée objet et des patrons de conception pertinents.
- Rendre le modèle entièrement testable sans fenêtre ni moteur de rendu.

---

## 2. Guide utilisateur

### 2.1 Commandes

| Action | Touche |
|---|---|
| Se déplacer | Flèches ←, →, ↑, ↓ |
| Tirer un missile | Entrée |
| Quitter | Fermer la fenêtre |

Le vaisseau reste dans l'écran. Il n'y a pas de limite de cadence de tir.

### 2.2 Interface

| Élément | Emplacement | Signification |
|---|---|---|
| Score | Haut gauche | Points cumulés |
| Cœurs | Sous le score | Vies restantes (rouge) et vies perdues (gris) |
| Barre rouge | Haut centre | Vie du boss, visible uniquement pendant le combat final |
| Message central | Centre | « VICTOIRE » ou « DEFAITE » en fin de partie |

### 2.3 Règles du jeu

- Le vaisseau commence avec **4 vies**.
- Chaque missile ennemi qui le touche retire **une vie**.
- Le **contact direct** avec un ennemi, boss compris, est **mortel**.
- Chaque alien ou sentinelle détruit rapporte **4 points**.
- Quand le score atteint **60 points**, tous les aliens, les sentinelles et leurs missiles disparaissent, puis le **boss** apparaît (une seule fois).
- **Victoire** : le boss est détruit. **Défaite** : le vaisseau n'a plus de vie.
- Après la fin de la partie, les commandes sont ignorées. Fermez la fenêtre pour quitter.

Il suffit de détruire 15 ennemis pour déclencher le boss : il n'est pas nécessaire d'éliminer toute la flotte.

### 2.4 Les ennemis

| Ennemi | Nombre | Placement | Mouvement | Tir |
|---|---|---|---|---|
| Alien | 50 (10 colonnes × 5 lignes) | Grille espacée dans la moitié haute de l'écran | Statique | Missile droit vers le bas. Premier tir décalé de `numéro × 10 s` (numéro de 0 à 7), puis un tir toutes les 80 s. |
| Sentinelle | 3 | x = 100, 220 et 380, y = 320 | Va-et-vient horizontal (3 px par image) | Un tir toutes les 5 s, uniquement si le vaisseau est dans sa **vision**. Portées : 200, 300 et 400 px. Premier tir décalé de `numéro × 10 s`. |
| Boss | 1 | Haut, centré | Va-et-vient horizontal (3 px par image) | Motifs multiples (voir ci-dessous) |

Un alien ou une sentinelle meurt au premier missile reçu. Chaque missile du joueur détruit au plus un ennemi.

### 2.5 Le boss

Le boss a **30 points de vie** : chaque missile du joueur lui en retire un. Il ne rapporte aucun point, mais sa destruction fait gagner la partie.

Il passe par trois phases selon sa vie restante :

| Phase | Vie restante | Cadence | Motifs disponibles |
|---|---|---|---|
| 1 | Plus de 66 % | Un tir toutes les 1,4 s | Triple, éventail |
| 2 | Entre 33 % et 66 % | Un tir toutes les 1,1 s | + rafale |
| 3 | 33 % ou moins | Un tir toutes les 0,8 s | + cercle |

À chaque tir, il choisit un motif au hasard parmi ceux de sa phase. Son premier tir part 1,5 s après son apparition.

| Motif | Description |
|---|---|
| Triple | 3 missiles parallèles vers le bas (décalés de −70, 0 et +70 px) |
| Éventail | 5 missiles en angle de 50° à 130° |
| Rafale | 5 tirs visés sur le vaisseau, espacés de 120 ms |
| Cercle | 12 missiles dans toutes les directions, depuis le centre du boss |

### 2.6 Conseils

- Les sentinelles ne tirent que dans leur zone de vision : un joueur éloigné ne risque rien d'elles.
- Le cercle de la phase 3 est le motif le plus dangereux : restez mobile.
- Un missile ennemi peut être évité, mais le contact avec un ennemi ne se rattrape pas.

---

