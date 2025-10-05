import tkinter as tk
import threading
from model import TrafficLightModel
from view import TrafficLightView


class TrafficLightController:
    """
    threading.Timer (simule une interruption)
    """

    def __init__(self, root):
        self.model = TrafficLightModel()
        self.view = TrafficLightView(root)
        self._running = False
        self._timer = None

        # Lier les boutons
        self.view.start_button.config(command=self.start)
        self.view.stop_button.config(command=self.stop)

    def start(self):
        """start"""
        if self._running:
            return
        self._running = True

        duration = self.view.get_selected_duration()
        if duration is not None:
            self.model.set_duration(duration)

        self.update_traffic_light()

    def stop(self):
        """stop"""
        self._running = False
        if self._timer:
            self._timer.cancel()
            self._timer = None

    def update_traffic_light(self):
        """mise a jour du feu"""
        if not self._running:
            return

        current_state = self.model.get_current_state()
        self.view.update_light(current_state)

        
        self.model.next_state()

        # Relancer  avec interruption timer
        duration_sec = self.model.get_duration() / 1000  # conversion ms → s
        self._timer = threading.Timer(duration_sec, self.update_traffic_light)
        self._timer.start()


if __name__ == "__main__":
    root = tk.Tk()
    app = TrafficLightController(root)
    root.mainloop()
