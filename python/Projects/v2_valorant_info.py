import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageTk

# =================== Data Classes ===================

class ValorantAgent:
    def __init__(self, name, age, category, country, abilities, description, image_path=None):
        self.name = name
        self.age = age
        self.category = category
        self.country = country
        self.abilities = abilities
        self.description = description
        self.image_path = image_path

    def get_info(self):
        info = f"--- Agent Information ---\n"
        info += f"Name       : {self.name}\n"
        info += f"Age        : {self.age}\n"
        info += f"Role       : {self.category}\n"
        info += f"Origin     : {self.country}\n"
        info += f"Abilities  : {', '.join(self.abilities)}\n"
        info += f"Description: {self.description}\n"
        return info

class ValorantDatabase:
    def __init__(self):
        self.agents = self._load_agents()

    def _load_agents(self):
        # Only a few for demo, expand as needed
        return {
            "Brimstone": ValorantAgent(
                "Brimstone", 45, "Controller", "Baltimore, USA",
                ["Incendiary", "Stim Beacon", "Sky Smoke", "Orbital Strike"],
                "Tactical commander providing precise smoke and fire support.",
                image_path="images/Brimstone.jpeg"
            ),
            "Phoenix": ValorantAgent(
                "Phoenix", 25, "Duelist", "London, UK",
                ["Hot Hands", "Curveball", "Blaze", "Run It Back"],
                "A self-sustaining duelist who uses fire to blind, heal, and control space.",
                image_path="images/Phoenix.jpeg"
            ),
            "Sage": ValorantAgent(
                "Sage", 27, "Sentinel", "Shanghai, China",
                ["Barrier Orb", "Slow Orb", "Healing Orb", "Resurrection"],
                "A healer who ensures safety and sustainability for her team.",
                image_path="images/Sage.jpeg"
            ),
            "Jett": ValorantAgent(
                "Jett", 20, "Duelist", "Seoul, South Korea",
                ["Cloudburst", "Updraft", "Tailwind", "Blade Storm"],
                "A hyper-agile fighter who outmaneuvers enemies with incredible speed.",
                image_path="images/Jett.jpeg"
            ),
            "Reyna": ValorantAgent(
                "Reyna", 25, "Duelist", "Mexico",
                ["Leer", "Devour", "Dismiss", "Empress"],
                "Feeds off the souls of her enemies, becoming stronger after each kill.",
                image_path="images/Reyna.jpeg"
            ),
            # Add more agents as needed...
        }

    def get_agent(self, name):
        return self.agents.get(name, None)

# =================== GUI ===================

def run_gui():
    db = ValorantDatabase()

    root = tk.Tk()
    root.title("Valorant Agent Viewer")
    root.geometry("750x600")

    # ---------- Search / Select Agent ----------
    ttk.Label(root, text="Select an Agent:", font=("Arial", 12)).pack(pady=10)

    selected = tk.StringVar()
    combo = ttk.Combobox(root, textvariable=selected, values=list(db.agents.keys()), state="readonly")
    combo.pack(pady=5)

    # ---------- Image & Info ----------
    image_label = ttk.Label(root)
    image_label.pack(pady=10)

    text_area = tk.Text(root, width=90, height=15, font=("Courier", 10), state="disabled")
    text_area.pack(pady=10)

    # ---------- Show Details ----------
    def show_info():
        name = selected.get()
        agent = db.get_agent(name)

        text_area.config(state="normal")
        text_area.delete("1.0", tk.END)

        if agent:
            text_area.insert(tk.END, agent.get_info())

            if agent.image_path:
                try:
                    img = Image.open(agent.image_path).resize((220, 220))
                    photo = ImageTk.PhotoImage(img)
                    image_label.config(image=photo, text="")
                    image_label.image = photo
                except:
                    image_label.config(text="Image failed to load")
        else:
            text_area.insert(tk.END, "Agent not found.")
            image_label.config(image="", text="")

        text_area.config(state="disabled")

    ttk.Button(root, text="Show Details", command=show_info).pack(pady=5)

    # ---------- Compare Mode ----------
    def run_compare_mode():
        top = tk.Toplevel(root)
        top.title("Compare Agents")
        top.geometry("800x600")

        ttk.Label(top, text="Select Agent A:").pack(pady=5)
        a = tk.StringVar()
        box_a = ttk.Combobox(top, textvariable=a, values=list(db.agents.keys()), state="readonly")
        box_a.pack()

        ttk.Label(top, text="Select Agent B:").pack(pady=5)
        b = tk.StringVar()
        box_b = ttk.Combobox(top, textvariable=b, values=list(db.agents.keys()), state="readonly")
        box_b.pack()

        # Comparison Text Panel
        result = tk.Text(top, width=95, height=15, font=("Courier", 10))
        result.pack(pady=10)

        # Frame for images side by side
        frame = ttk.Frame(top)
        frame.pack(pady=5)

        imgA_label = ttk.Label(frame)
        imgA_label.grid(row=0, column=0, padx=10)
        imgB_label = ttk.Label(frame)
        imgB_label.grid(row=0, column=1, padx=10)

        def compare():
            result.delete("1.0", tk.END)
            A = db.get_agent(a.get())
            B = db.get_agent(b.get())

            if not A or not B:
                result.insert(tk.END, "Select both agents.\n")
                return

            # Load images
            try:
                imgA = Image.open(A.image_path).resize((200, 200))
                imgB = Image.open(B.image_path).resize((200, 200))
                photoA = ImageTk.PhotoImage(imgA)
                photoB = ImageTk.PhotoImage(imgB)
                imgA_label.config(image=photoA)
                imgB_label.config(image=photoB)
                imgA_label.image = photoA
                imgB_label.image = photoB
            except:
                pass

            # Header
            result.insert(tk.END, f"{A.name:<20} VS {B.name}\n")
            result.insert(tk.END, "-"*70 + "\n")

            def row(label, v1, v2):
                result.insert(tk.END, f"{label:<12}: {str(v1):<25} | {str(v2)}\n")

            row("Role", A.category, B.category)
            row("Age", A.age, B.age)
            row("Origin", A.country, B.country)

            # Abilities
            abilities_A = set(A.abilities)
            abilities_B = set(B.abilities)

            common = abilities_A.intersection(abilities_B)
            unique_A = abilities_A - abilities_B
            unique_B = abilities_B - abilities_A

            result.insert(tk.END, "\nABILITIES:\n")
            result.insert(tk.END, f" Common: {', '.join(common) if common else 'None'}\n")
            result.insert(tk.END, f" {A.name}: {', '.join(unique_A) if unique_A else 'None'}\n")
            result.insert(tk.END, f" {B.name}: {', '.join(unique_B) if unique_B else 'None'}\n")

            # Synergy / Advice
            synergy = ""
            if A.category == "Duelist" and B.category == "Sentinel":
                synergy = "Strong synergy: Sentinel supports Duelist entry."
            elif A.category == "Duelist" and B.category == "Duelist":
                synergy = "Double entry: explosive but risky."
            elif A.category == "Controller" and B.category == "Duelist":
                synergy = "Great synergy: Controller sets smokes for Duelist."
            else:
                synergy = "Neutral synergy."
            result.insert(tk.END, f"\nSYNERGY: {synergy}\n")

        ttk.Button(top, text="Compare", command=compare).pack(pady=5)

    # ---------- Compare Button ----------
    ttk.Button(root, text="Compare Agents", command=run_compare_mode).pack(pady=5)

    root.mainloop()

# =================== Run GUI ===================

if __name__ == "__main__":
    run_gui()
