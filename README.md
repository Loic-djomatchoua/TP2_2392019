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