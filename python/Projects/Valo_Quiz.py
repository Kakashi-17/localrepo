import random
import time


agents = {
    "Brimstone": {
        "role": "Controller",
        "origin": "USA",
        "abilities": ["Incendiary", "Stim Beacon", "Sky Smoke", "Orbital Strike"]
    },
    "Phoenix": {
        "role": "Duelist",
        "origin": "UK",
        "abilities": ["Curveball", "Hot Hands", "Blaze", "Run It Back"]
    },
    "Sage": {
        "role": "Sentinel",
        "origin": "China",
        "abilities": ["Barrier Orb", "Slow Orb", "Healing Orb", "Resurrection"]
    },
    "Sova": {
        "role": "Initiator",
        "origin": "Russia",
        "abilities": ["Owl Drone", "Shock Bolt", "Recon Bolt", "Hunter's Fury"]
    },
    "Viper": {
        "role": "Controller",
        "origin": "USA",
        "abilities": ["Snake Bite", "Poison Cloud", "Toxic Screen", "Viper's Pit"]
    },
    "Cypher": {
        "role": "Sentinel",
        "origin": "Morocco",
        "abilities": ["Trapwire", "Cyber Cage", "Spycam", "Neural Theft"]
    },
    "Reyna": {
        "role": "Duelist",
        "origin": "Mexico",
        "abilities": ["Leer", "Devour", "Dismiss", "Empress"]
    },
    "Killjoy": {
        "role": "Sentinel",
        "origin": "Germany",
        "abilities": ["Alarmbot", "Nanoswarm", "Turret", "Lockdown"]
    },
    "Breach": {
        "role": "Initiator",
        "origin": "Sweden",
        "abilities": ["Aftershock", "Flashpoint", "Fault Line", "Rolling Thunder"]
    },
    "Omen": {
        "role": "Controller",
        "origin": "Unknown",
        "abilities": ["Shrouded Step", "Paranoia", "Dark Cover", "From the Shadows"]
    },
    "Jett": {
        "role": "Duelist",
        "origin": "South Korea",
        "abilities": ["Cloudburst", "Updraft", "Tailwind", "Blade Storm"]
    },
    "Raze": {
        "role": "Duelist",
        "origin": "Brazil",
        "abilities": ["Boom Bot", "Paint Shells", "Blast Pack", "Showstopper"]
    },
    "Skye": {
        "role": "Initiator",
        "origin": "Australia",
        "abilities": ["Regrowth", "Trailblazer", "Guiding Light", "Seekers"]
    },
    "Yoru": {
        "role": "Duelist",
        "origin": "Japan",
        "abilities": ["Fakeout", "Blindside", "Gatecrash", "Dimensional Drift"]
    },
    "Astra": {
        "role": "Controller",
        "origin": "Ghana",
        "abilities": ["Gravity Well", "Nova Pulse", "Nebula", "Astral Form"]
    },
    "KAY/O": {
        "role": "Initiator",
        "origin": "Unknown (robot)",
        "abilities": ["FRAG/ment", "FLASH/drive", "ZERO/point", "NULL/cmd"]
    },
    "Chamber": {
        "role": "Sentinel",
        "origin": "France",
        "abilities": ["Trademark", "Headhunter", "Rendezvous", "Tour De Force"]
    },
    "Neon": {
        "role": "Duelist",
        "origin": "Philippines",
        "abilities": ["Fast Lane", "Relay Bolt", "High Gear", "Overdrive"]
    },
    "Fade": {
        "role": "Initiator",
        "origin": "Turkey",
        "abilities": ["Prowler", "Seize", "Haunt", "Nightfall"]
    },
    "Harbor": {
        "role": "Controller",
        "origin": "India",
        "abilities": ["Cove", "High Tide", "Cascade", "Reckoning"]
    },
    "Gekko": {
        "role": "Initiator",
        "origin": "USA",
        "abilities": ["Dizzy", "Wingman", "Mosh Pit", "Thrash"]
    },
    "Deadlock": {
        "role": "Sentinel",
        "origin": "Norway",
        "abilities": ["GravNet", "Sonic Sensor", "Barrier Mesh", "Annihilation"]
    },
    "Iso": {
        "role": "Duelist",
        "origin": "China",
        "abilities": ["Undercut", "Double Tap", "Kill Contract"]
    },
    "Clove": {
        "role": "Controller",
        "origin": "Scotland",
        "abilities": ["Pick-Me-Up", "Ruse", "Meddle", "Not Dead Yet"]
    },
}

# ===== QUIZ QUESTIONS =====
def generate_questions():
    questions = []

    for name, data in agents.items():
        # Role question
        questions.append({
            "question": f"What is {name}'s role?",
            "answer": data["role"]
        })
        # Origin question
        questions.append({
            "question": f"Which country is {name} from?",
            "answer": data["origin"]
        })
        # Ability question
        ability = random.choice(data["abilities"])
        questions.append({
            "question": f"Which agent has the ability '{ability}'?",
            "answer": name
        })

    random.shuffle(questions)
    return questions

# GAME LOGIC
def play_quiz():
    print("\n Welcome to the Valorant Agent Quiz! ")
    print("---" * 30)
    time.sleep(1)
    name = input("Enter your player name: ").capitalize()
    score = 0

    questions = generate_questions()

    print("\n Type 'quit' anytime to exit the quiz.\n")

    for i, q in enumerate(questions[:10], 1):  # 10 random questions
        print(f"\nQ{i}. {q['question']}")
        answer = input("Your answer: ").strip()

        # Quit Option
        if answer.lower() in ("quit", "exit"):
            print("\n You exited the quiz early.")
            break

        if answer.lower() == q["answer"].lower():
            print(" CORRECT!")
            score += 1
        else:
            print(f" WRONG! : Correct answer: {q['answer']}")

    print("---" * 20)
    print(f" Quiz complete, {name}!")
    print(f" Final Score: {score} / {i}")  # i = total questions attempted

    if score >= 8:
        print(" Rank: Valorant Pro")
    elif score >= 5:
        print(" Rank: Agent Trainee")
    else:
        print(" Rank: New Recruit")

# ===== MAIN MENU =====
def main_menu():
    while True:
        print("===" * 20)
        print(" VALORANT AGENT QUIZ MENU ")
        print("===" * 20)
        print("1 Start Quiz")
        print("2 Instructions")
        print("3 Quit Game")
        choice = input("\nEnter your choice (1/2/3): ").strip()

        if choice == "1":
            play_quiz()
        elif choice == "2":
            print("\n Instructions:")
            print("- You will be asked 10 random Valorant questions.")
            print("- Type your answer and press Enter.")
            print("- Type 'quit' anytime to exit the quiz.")
        elif choice == "3":
            print("\n Thanks for playing! See you next time, Agent!")
            break
        else:
            print(" Invalid choice, try again!")



if __name__ == "__main__":
    main_menu()

