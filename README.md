# 1- Nebula Strike 

  Ce jeu me rappelle mon enfance, c'est ainsi que m'est venu l'idée de le choisir, car il était disponible un peu partout autour de nous dans les salles d'arcade et sur les téléphones mobiles. Nebula Strike est un jeu d'arcade dans lequel un vaisseau se charge de tuer les ennemis aliens en face de lui. Ceci est la version de base , mais j'ai effectué certaines modifications pour le rendre un peu plus interessant à jouer. Le vaisseau se charge de tuer les aliens et les aliens projettent aussi des missiles pour rendre le jeu un peu plus complexe pour le joueur. Dans un premier temps, pour tuer les aliens , il faut que le joueur clique sur le bouton "Enter" pour tirer des missiles sans délai.

## 2-Fonctionnalités principales :

 

## 3- Structure du projet

```text
nebula Strike
├── pyproject.toml
├── readme.md
├── .gitignore
├── src/
│   └── projet_jeu_arcade/
│       ├── __init__.py
│       ├── main.py
│       ├── core/
│       │   ├── jeu.py
│       │   ├── etat_jeu.py
│       │   ├── evenements.py
│       │   ├── entites/
│       │   │   ├── joueur.py
│       │   │   ├── ennemi.py
│       │   │   ├── projectile.py
│       │   │   └── bonus.py
│       │   ├── armes/
│       │   │   ├── arme.py
│       │   │   ├── laser.py
│       │   │   ├── missile.py
│       │   │   └── tir_en_eventail.py
│       │   ├── vagues/
│       │   │   ├── vague.py
│       │   │   └── fabrique_de_vagues.py
│       │   └── services/
│       │       ├── service_collisions.py
│       │       ├── service_score.py
│       │       └── service_sauvegarde.py
│       ├── interface/
│       │   ├── rendu_pygame.py
│       │   ├── gestionnaire_entrees.py
│       │   ├── scenes/
│       │   │   ├── scene_menu.py
│       │   │   ├── scene_jeu.py
│       │   │   ├── scene_pause.py
│       │   │   └── scene_fin_de_partie.py
│       │   └── ressources/
│       ├── configuration/
│       │   └── parametres.py
│       └── persistance/
│           ├── depot_scores.py
│           └── depot_scores_json.py
└── tests/
    ├── test_joueur.py
    ├── test_service_collisions.py
    ├── test_armes.py
    ├── test_fabrique_de_vagues.py
    └── test_service_score.py