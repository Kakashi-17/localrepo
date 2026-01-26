# # #VALORANT AGENT INFORMATION(name, age,city,abilities,description)

# class ValorantAgent:
#     def __init__(self, name, age, category, country, abilities, description):
#         self.name = name
#         self.age = age
#         self.category = category
#         self.country = country
#         self.abilities = abilities
#         self.description = description

#     def display_info(self):
#         print("\n--- Agent Information ---")
#         print(f"Name       : {self.name}")
#         print(f"Age        : {self.age}")
#         print(f"Role       : {self.category}")
#         print(f"Origin     : {self.country}")
#         print(f"Abilities  : {', '.join(self.abilities)}")
#         print(f"Description: {self.description}")
#         print("---" * 28)


# class ValorantDatabase:
#     def __init__(self):
#         self.agents = self._load_agents()

#     def _load_agents(self):
#         return {
#             "Brimstone": ValorantAgent("Brimstone", 45, "Controller", "Baltimore, USA",
#                 ["Incendiary", "Stim Beacon", "Sky Smoke", "Orbital Strike"],
#                 "Tactical commander providing precise smoke and fire support."),
            
#             "Phoenix": ValorantAgent("Phoenix", 25, "Duelist", "London, UK",
#                 ["Hot Hands", "Curveball", "Blaze", "Run It Back"],
#                 "A self-sustaining duelist who uses fire to blind, heal, and control space."),
            
#             "Sage": ValorantAgent("Sage", 27, "Sentinel", "Shanghai, China",
#                 ["Barrier Orb", "Slow Orb", "Healing Orb", "Resurrection"],
#                 "A healer who ensures safety and sustainability for her team."),
            
#             "Sova": ValorantAgent("Sova", 30, "Initiator", "Severomorsk, Russia",
#                 ["Owl Drone", "Shock Bolt", "Recon Bolt", "Hunter's Fury"],
#                 "A scout who reveals and hunts down enemies with precision."),
            
#             "Viper": ValorantAgent("Viper", 32, "Controller", "USA",
#                 ["Snake Bite", "Poison Cloud", "Toxic Screen", "Viper's Pit"],
#                 "A chemist who controls the battlefield using toxic gases and chemicals."),
            
#             "Cypher": ValorantAgent("Cypher", 35, "Sentinel", "Morocco",
#                 ["Trapwire", "Cyber Cage", "Spycam", "Neural Theft"],
#                 "A surveillance expert who gathers intel and monitors enemy movement."),
            
#             "Reyna": ValorantAgent("Reyna", 25, "Duelist", "Mexico",
#                 ["Leer", "Devour", "Dismiss", "Empress"],
#                 "Feeds off the souls of her enemies, becoming stronger after each kill."),
            
#             "Killjoy": ValorantAgent("Killjoy", 22, "Sentinel", "Berlin, Germany",
#                 ["Nanoswarm", "Alarmbot", "Turret", "Lockdown"],
#                 "A tech genius who secures areas with her automated gadgets."),
            
#             "Breach": ValorantAgent("Breach", 35, "Initiator", "Sweden",
#                 ["Aftershock", "Flashpoint", "Fault Line", "Rolling Thunder"],
#                 "An initiator who uses seismic blasts to open paths and disorient foes."),
            
#             "Omen": ValorantAgent("Omen", "Unknown", "Controller", "Unknown",
#                 ["Shrouded Step", "Paranoia", "Dark Cover", "From the Shadows"],
#                 "A shadowy figure who strikes fear and confusion into enemies."),
            
#             "Jett": ValorantAgent("Jett", 20, "Duelist", "Seoul, South Korea",
#                 ["Cloudburst", "Updraft", "Tailwind", "Blade Storm"],
#                 "A hyper-agile fighter who outmaneuvers enemies with incredible speed."),
            
#             "Raze": ValorantAgent("Raze", 21, "Duelist", "Rio de Janeiro, Brazil",
#                 ["Boom Bot", "Blast Pack", "Paint Shells", "Showstopper"],
#                 "An explosive expert who thrives on chaos and heavy firepower."),
            
#             "Skye": ValorantAgent("Skye", 28, "Initiator", "Australia",
#                 ["Regrowth", "Trailblazer", "Guiding Light", "Seekers"],
#                 "Leads her team with healing and scouting abilities using her nature powers."),
            
#             "Yoru": ValorantAgent("Yoru", 25, "Duelist", "Tokyo, Japan",
#                 ["Fakeout", "Blindside", "Gatecrash", "Dimensional Drift"],
#                 "A duelist who manipulates space and reality to deceive enemies."),
            
#             "Astra": ValorantAgent("Astra", 25, "Controller", "Ghana",
#                 ["Gravity Well", "Nova Pulse", "Nebula", "Astral Form"],
#                 "Uses cosmic energy to control the battlefield from the stars."),
            
#             "KAY/O": ValorantAgent("KAY/O", "Unknown", "Initiator", "Unknown (Robot)",
#                 ["FRAG/ment", "FLASH/drive", "ZERO/point", "NULL/cmd"],
#                 "A robotic initiator built to suppress enemy abilities and lead the charge."),
            
#             "Chamber": ValorantAgent("Chamber", 30, "Sentinel", "France",
#                 ["Trademark", "Headhunter", "Rendezvous", "Tour De Force"],
#                 "An elegant marksman who uses technology to control and dominate space."),
            
#             "Neon": ValorantAgent("Neon", 19, "Duelist", "Manila, Philippines",
#                 ["Fast Lane", "Relay Bolt", "High Gear", "Overdrive"],
#                 "Moves at lightning speed, overwhelming enemies with quick strikes."),
            
#             "Fade": ValorantAgent("Fade", 30, "Initiator", "Turkey",
#                 ["Prowler", "Seize", "Haunt", "Nightfall"],
#                 "A bounty hunter who uses fear and shadows to expose and capture foes."),
            
#             "Harbor": ValorantAgent("Harbor", 34, "Controller", "India",
#                 ["Cascade", "Cove", "High Tide", "Reckoning"],
#                 "Commands the power of water to shape the battlefield and protect allies."),
            
#             "Gekko": ValorantAgent("Gekko", 20, "Initiator", "Los Angeles, USA",
#                 ["Dizzy", "Wingman", "Mosh Pit", "Thrash"],
#                 "Leads a team of creature companions that disrupt and disable enemies."),
            
#             "Deadlock": ValorantAgent("Deadlock", 35, "Sentinel", "Norway",
#                 ["GravNet", "Sonic Sensor", "Barrier Mesh", "Annihilation"],
#                 "Deploys advanced nanowire tech to trap and neutralize enemies."),
            
#             "Iso": ValorantAgent("Iso", 28, "Duelist", "China",
#                 ["Undercut", "Double Tap", "Contingency", "Kill Contract"],
#                 "A freelance fixer who isolates enemies in one-on-one duels."),
            
#             "Clove": ValorantAgent("Clove", 27, "Controller", "Scotland",
#                 ["Ruse", "Meddle", "Pick-Me-Up", "Not Dead Yet"],
#                 "A mischievous controller who manipulates death energy to stay in the fight."),
            
#             "Vyse": ValorantAgent("Vyse", 32, "Sentinel", "Unknown (Eastern Europe)",
#                 ["Erosion", "Barbwire", "Magnet Mine", "Crucible"],
#                 "A sentinel who uses metallic constructs to block, trap, and corrode enemies."),
#         }

#     def get_agent(self, name):
#         name = name.title()
#         return self.agents.get(name, None)


# # --- Main Execution ---
# def main():
#     db = ValorantDatabase()
#     agent_name = input("Enter Valorant agent name: ").strip()
#     agent = db.get_agent(agent_name)

#     if agent:
#         agent.display_info()
#     else:
#         print("Agent not found. Please enter a valid Valorant agent name.")


# if __name__ == "__main__":
#     main()




import tkinter as tk
from tkinter import ttk


# --- Valorant Classes ---
class ValorantAgent:
    def __init__(self, name, age, category, country, abilities, description):
        self.name = name
        self.age = age
        self.category = category
        self.country = country
        self.abilities = abilities
        self.description = description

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
        return {
            "Brimstone": ValorantAgent("Brimstone", 45, "Controller", "Baltimore, USA",
                ["Incendiary", "Stim Beacon", "Sky Smoke", "Orbital Strike"],
                "Tactical commander providing precise smoke and fire support."),
            "Phoenix": ValorantAgent("Phoenix", 25, "Duelist", "London, UK",
                ["Hot Hands", "Curveball", "Blaze", "Run It Back"],
                "A self-sustaining duelist who uses fire to blind, heal, and control space."),
            "Sage": ValorantAgent("Sage", 27, "Sentinel", "Shanghai, China",
                ["Barrier Orb", "Slow Orb", "Healing Orb", "Resurrection"],
                "A healer who ensures safety and sustainability for her team."),
            "Sova": ValorantAgent("Sova", 30, "Initiator", "Severomorsk, Russia",
                ["Owl Drone", "Shock Bolt", "Recon Bolt", "Hunter's Fury"],
                "A scout who reveals and hunts down enemies with precision."),
            "Viper": ValorantAgent("Viper", 32, "Controller", "USA",
                ["Snake Bite", "Poison Cloud", "Toxic Screen", "Viper's Pit"],
                "A chemist who controls the battlefield using toxic gases and chemicals."),
            "Cypher": ValorantAgent("Cypher", 35, "Sentinel", "Morocco",
                ["Trapwire", "Cyber Cage", "Spycam", "Neural Theft"],
                "A surveillance expert who gathers intel and monitors enemy movement."),
            "Reyna": ValorantAgent("Reyna", 25, "Duelist", "Mexico",
                ["Leer", "Devour", "Dismiss", "Empress"],
                "Feeds off the souls of her enemies, becoming stronger after each kill."),
            "Killjoy": ValorantAgent("Killjoy", 22, "Sentinel", "Berlin, Germany",
                ["Nanoswarm", "Alarmbot", "Turret", "Lockdown"],
                "A tech genius who secures areas with her automated gadgets."),
            "Breach": ValorantAgent("Breach", 35, "Initiator", "Sweden",
                ["Aftershock", "Flashpoint", "Fault Line", "Rolling Thunder"],
                "An initiator who uses seismic blasts to open paths and disorient foes."),
            "Omen": ValorantAgent("Omen", "Unknown", "Controller", "Unknown",
                ["Shrouded Step", "Paranoia", "Dark Cover", "From the Shadows"],
                "A shadowy figure who strikes fear and confusion into enemies."),
            "Jett": ValorantAgent("Jett", 20, "Duelist", "Seoul, South Korea",
                ["Cloudburst", "Updraft", "Tailwind", "Blade Storm"],
                "A hyper-agile fighter who outmaneuvers enemies with incredible speed."),
            "Raze": ValorantAgent("Raze", 21, "Duelist", "Rio de Janeiro, Brazil",
                ["Boom Bot", "Blast Pack", "Paint Shells", "Showstopper"],
                "An explosive expert who thrives on chaos and heavy firepower."),
            "Skye": ValorantAgent("Skye", 28, "Initiator", "Australia",
                ["Regrowth", "Trailblazer", "Guiding Light", "Seekers"],
                "Leads her team with healing and scouting abilities using her nature powers."),
            "Yoru": ValorantAgent("Yoru", 25, "Duelist", "Tokyo, Japan",
                ["Fakeout", "Blindside", "Gatecrash", "Dimensional Drift"],
                "A duelist who manipulates space and reality to deceive enemies."),
            "Astra": ValorantAgent("Astra", 25, "Controller", "Ghana",
                ["Gravity Well", "Nova Pulse", "Nebula", "Astral Form"],
                "Uses cosmic energy to control the battlefield from the stars."),
            "KAY/O": ValorantAgent("KAY/O", "Unknown", "Initiator", "Unknown (Robot)",
                ["FRAG/ment", "FLASH/drive", "ZERO/point", "NULL/cmd"],
                "A robotic initiator built to suppress enemy abilities and lead the charge."),
            "Chamber": ValorantAgent("Chamber", 30, "Sentinel", "France",
                ["Trademark", "Headhunter", "Rendezvous", "Tour De Force"],
                "An elegant marksman who uses technology to control and dominate space."),
            "Neon": ValorantAgent("Neon", 19, "Duelist", "Manila, Philippines",
                ["Fast Lane", "Relay Bolt", "High Gear", "Overdrive"],
                "Moves at lightning speed, overwhelming enemies with quick strikes."),
            "Fade": ValorantAgent("Fade", 30, "Initiator", "Turkey",
                ["Prowler", "Seize", "Haunt", "Nightfall"],
                "A bounty hunter who uses fear and shadows to expose and capture foes."),
            "Harbor": ValorantAgent("Harbor", 34, "Controller", "India",
                ["Cascade", "Cove", "High Tide", "Reckoning"],
                "Commands the power of water to shape the battlefield and protect allies."),
            "Gekko": ValorantAgent("Gekko", 20, "Initiator", "Los Angeles, USA",
                ["Dizzy", "Wingman", "Mosh Pit", "Thrash"],
                "Leads a team of creature companions that disrupt and disable enemies."),
            "Deadlock": ValorantAgent("Deadlock", 35, "Sentinel", "Norway",
                ["GravNet", "Sonic Sensor", "Barrier Mesh", "Annihilation"],
                "Deploys advanced nanowire tech to trap and neutralize enemies."),
            "Iso": ValorantAgent("Iso", 28, "Duelist", "China",
                ["Undercut", "Double Tap", "Contingency", "Kill Contract"],
                "A freelance fixer who isolates enemies in one-on-one duels."),
            "Clove": ValorantAgent("Clove", 27, "Controller", "Scotland",
                ["Ruse", "Meddle", "Pick-Me-Up", "Not Dead Yet"],
                "A mischievous controller who manipulates death energy to stay in the fight."),
            "Vyse": ValorantAgent("Vyse", 32, "Sentinel", "Unknown (Eastern Europe)",
                ["Erosion", "Barbwire", "Magnet Mine", "Crucible"],
                "A sentinel who uses metallic constructs to block, trap, and corrode enemies."),
        }

    def get_agent(self, name):
        return self.agents.get(name, None)


#--- GUI ---
def run_gui():
    db = ValorantDatabase()

    root = tk.Tk()
    root.title("Valorant Agent Viewer")
    root.geometry("600x420")

    ttk.Label(root, text="Select an Agent:", font=("Arial", 12)).pack(pady=10)

    selected = tk.StringVar()
    combo = ttk.Combobox(root, textvariable=selected, values=list(db.agents.keys()), state="readonly")
    combo.pack(pady=5)

    text_area = tk.Text(root, width=70, height=18, font=("Courier", 10), state="disabled")
    text_area.pack(pady=10)

    def show_info():
        name = selected.get()
        agent = db.get_agent(name)

        text_area.config(state="normal")
        text_area.delete("1.0", tk.END)

        if agent:
            text_area.insert(tk.END, agent.get_info())
        else:
            text_area.insert(tk.END, "Agent not found.")

        text_area.config(state="disabled")

    ttk.Button(root, text="Show Details", command=show_info).pack(pady=5)

    root.mainloop()


if __name__ == "__main__":
    run_gui()



