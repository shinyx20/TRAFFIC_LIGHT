Rapport de Projet : Simulation de Feu Tricolore
1. Présentation du Projet
Ce projet consiste en une application de simulation d'un feu tricolore développée en Python avec l'interface graphique Tkinter.
 L'utilisateur peut démarrer et arrêter le cycle des feux, ainsi que choisir la durée d'affichage de chaque état (rouge, vert, orange).
3. Architecture Logicielle : Modèle MVC
-- model.py
Gère la logique du feu tricolore : séquence des états, état actuel et durée configurable.
Permet de récupérer l’état, passer au suivant et ajuster la durée du cycle.

-- view.py

Affiche l’interface graphique avec les feux, la durée et les boutons de contrôle.
Met à jour visuellement le feu actif via la méthode update_light().

-- controller.py

Fait le lien entre modèle et vue en gérant les actions utilisateur.
Orchestre la mise à jour et le passage automatique entre les états.

3.utilisation dInterruption TIMER :
Le projet utilise threading.Timer pour simuler le comportement d'une interruption matérielle.
Cette approche permet d'exécuter la fonction update_traffic_light() de manière périodique sans bloquer l'interface graphique. 
Chaque timer déclenche automatiquement la transition vers le prochain état après la durée configurée (convertie de millisecondes en secondes).

4. Fonctionnalités Principales:

--- Cycle automatique : changement des feux selon la séquence rouge → vert → orange.

--- Durée personnalisable : choix entre 3, 5, 7 ou 10 secondes par état.

--- Contrôles interactifs : boutons permettant de démarrer ou d’arrêter la simulation à tout moment.

--- Indication visuelle : message affichant le statut actuel (STOP, ATTENTION, PASSEZ).

