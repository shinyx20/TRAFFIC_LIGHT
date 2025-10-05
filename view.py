import tkinter as tk

class TrafficLightView:

    def __init__(self, root):
        self.root = root
        self.root.title("🚦 Feu tricolore")
        self.root.geometry("500x700")
        self.root.configure(bg="#0f0f1e")

        # ==== Cadre des feux ====
        self.light_frame = tk.Frame(
            root, 
            width=160, 
            height=380, 
            bg="#2a2a3e",
            relief=tk.RAISED,
            borderwidth=6
        )
        self.light_frame.pack(pady=20)
        self.light_frame.pack_propagate(False)

        self.canvas = tk.Canvas(
            self.light_frame, 
            width=140, 
            height=380, 
            bg="#3a3a4e", 
            highlightthickness=0
        )
        self.canvas.pack(expand=True)

        self.lights = {
            "rouge": self.canvas.create_oval(30, 30, 110, 110, fill="#330000", outline="#ff0000", width=3),
            "orange": self.canvas.create_oval(30, 150, 110, 230, fill="#332200", outline="#ff8800", width=3),
            "vert": self.canvas.create_oval(30, 270, 110, 350, fill="#003300", outline="#00ff00", width=3)
        }

        # ==== Texte pour choisir la dure ====
        self.label = tk.Label(
            root, 
            text="⏱  Choisir la durée (secondes) :",
            font=("Arial", 13, "bold"),
            bg="#0f0f1e", 
            fg="#00ddff"
        )
        self.label.pack(pady=10)

        
        self.listbox = tk.Listbox(root, height=4, font=("Arial", 12))
        self.listbox.insert(tk.END, 3)
        self.listbox.insert(tk.END, 5)
        self.listbox.insert(tk.END, 7)
        self.listbox.insert(tk.END, 10)
        self.listbox.pack(padx=10, pady=5)

        self.button_frame = tk.Frame(root, bg="#0f0f1e")
        self.button_frame.pack(pady=20)

        self.start_button = tk.Button(
            self.button_frame,
            text="▶  Démarrer",
            font=("Arial", 12, "bold"),
            bg="#00ff88",
            fg="#000000",
            width=12,
            height=2,
            relief=tk.RAISED,
            borderwidth=4,
            cursor="hand2"
        )
        self.start_button.pack(side=tk.LEFT, padx=8)

        self.stop_button = tk.Button(
            self.button_frame,
            text="⬛  Arrêter",
            font=("Arial", 12, "bold"),
            bg="#ff4444",
            fg="white",
            width=12,
            height=2,
            relief=tk.RAISED,
            borderwidth=4,
            cursor="hand2"
        )
        self.stop_button.pack(side=tk.LEFT, padx=8)

        self.status_label = tk.Label(
            root,
            text="● En attente",
            font=("Arial", 10, "italic"),
            bg="#0f0f1e",
            fg="#888888"
        )
        self.status_label.pack(pady=10)

    def update_light(self, color):
        """Allume un feu et eteint les autres"""
        
        if color == "rouge":
            self.canvas.itemconfig(self.lights["rouge"], fill="#ff0000", width=5)
            self.canvas.itemconfig(self.lights["orange"], fill="#332200", width=3)
            self.canvas.itemconfig(self.lights["vert"], fill="#003300", width=3)
            self.status_label.config(text="● 🔴 STOP", fg="#ff4444")
            
        elif color == "orange":
            self.canvas.itemconfig(self.lights["rouge"], fill="#330000", width=3)
            self.canvas.itemconfig(self.lights["orange"], fill="#ff8800", width=5)
            self.canvas.itemconfig(self.lights["vert"], fill="#003300", width=3)
            self.status_label.config(text="● 🟡 ATTENTION", fg="#ff8800")
            
        elif color == "vert":
            self.canvas.itemconfig(self.lights["rouge"], fill="#330000", width=3)
            self.canvas.itemconfig(self.lights["orange"], fill="#332200", width=3)
            self.canvas.itemconfig(self.lights["vert"], fill="#00ff00", width=5)
            self.status_label.config(text="● 🟢 PASSEZ", fg="#00ff88")

    def get_selected_duration(self):
        """Récupère la duree choisie dans la liste"""
        selection = self.listbox.curselection()
        if selection:
            seconds = int(self.listbox.get(selection))
            return seconds * 1000
        return None