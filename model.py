# model.py

class TrafficLightModel:
    """Classe qui gère la logique des feux tricolores : séquence + durée"""

    def __init__(self):
        # Les états des feux (ordre fixe)
        self._states = ["rouge", "vert", "orange"]
        self._current_index = 0
        self._duration = 3000  # durée par défaut en millisecondes

    def get_current_state(self):
        """
        Retourne l'état courant 
    
        """
        return self._states[self._current_index]

    def next_state(self):
        """
        Passe à l'etat suivant 
       
        """
        self._current_index = (self._current_index + 1) % len(self._states)
        return self._states[self._current_index]

    def set_duration(self, duration_ms):
        """
        Change la duree d'affichage de chaque etat.
       
        """
        if duration_ms > 0:
            self._duration = duration_ms

    def get_duration(self):
        """
        Retourne la duree actuelle 
       
        """
        return self._duration
