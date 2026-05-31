import tkinter as tk
import random
import math

class LegendaryApp:
    def __init__(self, root):
        self.root = root
        self.root.title("The Digital Realm of Sri Hayagreeva Acha")
        self.root.geometry("600x500")
        self.root.configure(bg="#0f172a") # Sleek dark mode background

        # --- The Canvas (Our Digital Playground) ---
        self.canvas = tk.Canvas(root, bg="#0f172a", highlightthickness=0)
        self.canvas.pack(fill=tk.BOTH, expand=True)

        # --- The Text Elements ---
        # Title with a futuristic color
        self.title_text = self.canvas.create_text(
            300, 150, 
            text="Sri Hayagreeva Acha", 
            font=("Segoe UI", 28, "bold"), 
            fill="#a78bfa"
        )
        
        self.subtitle_text = self.canvas.create_text(
            300, 200, 
            text="Python Code Conjurer & 8th Grade Overlord", 
            font=("Segoe UI", 14, "italic"), 
            fill="#94a3b8"
        )

        self.funny_text = self.canvas.create_text(
            300, 380, 
            text="Warning: Code runs on 100% pure optimism.\nIf IndentationError occurs, do not panic.\nCheck your spaces.", 
            font=("Consolas", 10), 
            fill="#cbd5e1",
            justify=tk.CENTER
        )

        # --- Particle Setup ---
        self.particles = []
        self.colors = ["#f472b6", "#38bdf8", "#4ade80", "#fbbf24", "#a78bfa"]
        
        # Spawn 15 chaotic glowing particles
        for _ in range(15):
            x = random.randint(50, 550)
            y = random.randint(230, 330)
            radius = random.randint(5, 12)
            
            # Create the visual circle on canvas
            color = random.choice(self.colors)
            shape = self.canvas.create_oval(x-radius, y-radius, x+radius, y+radius, fill=color, outline="")
            
            # Particle physics properties (velocity)
            dx = random.choice([-3, -2, 2, 3])
            dy = random.choice([-3, -2, 2, 3])
            
            self.particles.append({"shape": shape, "dx": dx, "dy": dy, "radius": radius})

        # --- Animation Variables ---
        self.animation_step = 0
        
        # Start the infinite loop
        self.animate()

    def animate(self):
        self.animation_step += 0.05
        
        # 1. Floating Text Animation (Using Trigonometry!)
        # math.sin creates a smooth up-and-down wave pattern
        offset = math.sin(self.animation_step) * 0.5
        self.canvas.move(self.title_text, 0, offset)
        self.canvas.move(self.subtitle_text, 0, offset)

        # 2. Particle Physics & Collision Loop
        canvas_width = self.canvas.winfo_width()
        canvas_height = self.canvas.winfo_height()

        # Only animate particles if the window has fully loaded and given us dimensions
        if canvas_width > 100: 
            for p in self.particles:
                # Move the particle
                self.canvas.move(p["shape"], p["dx"], p["dy"])
                
                # Get current coordinates of the particle
                x1, y1, x2, y2 = self.canvas.coords(p["shape"])
                
                # Bounce off Left or Right walls
                if x1 <= 0 or x2 >= canvas_width:
                    p["dx"] = -p["dx"]
                    
                # Bounce off Top or Bottom walls
                if y1 <= 0 or y2 >= canvas_height:
                    p["dy"] = -p["dy"]

        # 3. The "Infinite" Loop Callback
        # This tells Tkinter to run this 'animate' function again in 16 milliseconds (~60 Frames Per Second)
        self.root.after(16, self.animate)

# --- Run the Application ---
if __name__ == "__main__":
    window = tk.Tk()
    app = LegendaryApp(window)
    window.mainloop()
