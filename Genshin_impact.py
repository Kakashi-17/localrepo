#character class 
class Character:
    def __init__(self, name, region, element, weapon, talents=None, recommended_build=None):
        self.name = name
        self.region = region
        self.element = element
        self.weapon = weapon
        self.talents = talents or {}
        self.recommended_build = recommended_build or {}

    def display_info(self):
        print(f"\nName: {self.name}")
        print(f"Region: {self.region}")
        print(f"Element: {self.element}")
        print(f"Weapon Type: {self.weapon}")
        if self.talents:
            print("Talents / Skills:")
            for k, v in self.talents.items():
                print(f"  {k}: {v}")
        else:
            print("Talents / Skills: (not filled)")
        if self.recommended_build:
            print("Recommended Build:")
            for k, v in self.recommended_build.items():
                print(f"  {k}: {v}")
        else:
            print("Recommended Build: (not filled)")
        print("-" * 65)

#characters dataset 
characters = {}

characters['Albedo'] = Character(
    name="Albedo",
    region="Mondstadt",
    element="Geo",
    weapon="Sword",
    talents={
        "Normal Attack": "Favonius Bladework - Weiss",
        "Elemental Skill": "Abiogenesis: Solar Isotoma",
        "Elemental Burst": "Rite of Progeniture: Tectonic Tide"
    },
    recommended_build={
        "Weapon": "Cinnabar Spindle",
        "Artifacts": "Husk of Opulent Dreams or Archaic Petra",
        "Stat Priority": "DEF% → Geo DMG Bonus → Crit Rate/Damage"
    }
)

characters['Ganyu'] = Character(
    name="Ganyu",
    region="Liyue",
    element="Cryo",
    weapon="Bow",
    talents={
        "Normal/Charged Attack": "Liutian Archery",
        "Elemental Skill": "Trail of the Qilin",
        "Elemental Burst": "Celestial Shower"
    },
    recommended_build={
        "Weapon": "Amos' Bow",
        "Artifacts": "Blizzard Strayer",
        "Stat Priority": "ATK% → Cryo DMG Bonus → Crit Rate/Damage"
    }
)

characters['Raiden Shogun'] = Character(
    name="Raiden Shogun",
    region="Inazuma",
    element="Electro",
    weapon="Polearm",
    talents={
        "Normal Attack": "Origin",
        "Elemental Skill": "Transcendence: Baleful Omen",
        "Elemental Burst": "Secret Art: Musou Shinsetsu"
    },
    recommended_build={
        "Weapon": "Engulfing Lightning",
        "Artifacts": "Emblem of Severed Fate"
    }
)

characters['Diluc'] = Character(
    name="Diluc",
    region="Mondstadt",
    element="Pyro",
    weapon="Claymore",
    talents={
        "Normal Attack": "Tempered Sword",
        "Elemental Skill": "Searing Onslaught",
        "Elemental Burst": "Dawn"
    },
    recommended_build={
        "Weapon": "Wolf's Gravestone",
        "Artifacts": "Crimson Witch of Flames"
    }
)
characters['Mona'] = Character(
    name="Mona",
    region="Mondstadt",
    element="Hydro",
    weapon="Catalyst",
    talents={
        "Normal Attack": "Ripple of Fate",
        "Elemental Skill": "Mirror Reflection of Doom",
        "Elemental Burst": "Stellaris Phantasm"
    },
    recommended_build={
        "Weapon": "Skyward Atlas",
        "Artifacts": "Noblesse Oblige"
    }
)
characters['Kazuha'] = Character(
    name="Kazuha",
    region="Inazuma",
    element="Anemo",
    weapon="Sword",
    talents={
        "Normal Attack": "Garyuu Bladework",
        "Elemental Skill": "Chihayaburu",
        "Elemental Burst": "Kazuha Slash"
    },
    recommended_build={
        "Weapon": "Freedom-Sworn",
        "Artifacts": "Viridescent Venerer"
    }
)
characters['Eula'] = Character(
    name="Eula",
    region="Mondstadt",
    element="Cryo",
    weapon="Claymore",
    talents={
        "Normal Attack": "Favonius Bladework – Edel",
        "Elemental Skill": "Icetide Vortex",
        "Elemental Burst": "Glacial Illumination"
    },
    recommended_build={
        "Weapon": "Song of Broken Pines",
        "Artifacts": "Pale Flame"
    }
)
characters['Tartaglia'] = Character(
    name="Tartaglia",
    region="Snezhnaya",
    element="Hydro",
    weapon="Bow",
    talents={
        "Normal Attack": "Cutting Torrent",
        "Elemental Skill": "Foul Legacy: Raging Tide",
        "Elemental Burst": "Havoc: Obliteration"
    },
    recommended_build={
        "Weapon": "Polar Star",
        "Artifacts": "Heart of Depth"
    }
)
characters['Hu Tao'] = Character(
    name="Hu Tao",
    region="Liyue",
    element="Pyro",
    weapon="Polearm",
    talents={
        "Normal Attack": "Secret Spear of Wangsheng",
        "Elemental Skill": "Guide to Afterlife",
        "Elemental Burst": "Spirit Soother"
    },
    recommended_build={
        "Weapon": "Staff of Homa",
        "Artifacts": "Crimson Witch of Flames"
    }
)
characters['Zhongli'] = Character(
    name="Zhongli",
    region="Liyue",
    element="Geo",
    weapon="Polearm",
    talents={
        "Normal Attack": "Rain of Stone",
        "Elemental Skill": "Dominus Lapidis",
        "Elemental Burst": "Planet Befall"
    },
    recommended_build={
        "Weapon": "Vortex Vanquisher",
        "Artifacts": "Archaic Petra"
    }
)
characters['Klee'] = Character(
    name="Klee",
    region="Mondstadt",
    element="Pyro",
    weapon="Catalyst",
    talents={
        "Normal Attack": "Kaboom!",
        "Elemental Skill": "Jumpy Dumpty",
        "Elemental Burst": "Sparks 'n' Splash"
    },
    recommended_build={
        "Weapon": "Lost Prayer to the Sacred Winds",
        "Artifacts": "Crimson Witch of Flames"
    }
)
characters['Ayaka'] = Character(
    name="Ayaka",
    region="Inazuma",
    element="Cryo",
    weapon="Sword",
    talents={
        "Normal Attack": "Kamisato Art: Kabuki",
        "Elemental Skill": "Kamisato Art: Hyouka",
        "Elemental Burst": "Kamisato Art: Soumetsu"
    },
    recommended_build={
        "Weapon": "Mistsplitter Reforged",
        "Artifacts": "Blizzard Strayer"
    }
)
characters['Shenhe'] = Character(
    name="Shenhe",
    region="Liyue",
    element="Cryo",
    weapon="Polearm",
    talents={
        "Normal Attack": "Spring Spirit Summoning",
        "Elemental Skill": "Icy Quill",
        "Elemental Burst": "Divine Maiden's Deliverance"
    },
    recommended_build={
        "Weapon": "Calamity Queller",
        "Artifacts": "Blizzard Strayer"
    }
)
characters['Yae Miko'] = Character(
    name="Yae Miko",
    region="Inazuma",
    element="Electro",
    weapon="Catalyst",
    talents={
        "Normal Attack": "Spiritfox Sin-Eater",
        "Elemental Skill": "Yakan Evocation: Sesshou Sakura",
        "Elemental Burst": "Great Secret Art: Tenko Kenshin"
    },
    recommended_build={
        "Weapon": "Skyward Atlas",
        "Artifacts": "Emblem of Severed Fate"
    }
)
characters['Venti'] = Character(
    name="Venti",
    region="Mondstadt",
    element="Anemo",
    weapon="Bow",
    talents={
        "Normal Attack": "Divine Marksmanship",
        "Elemental Skill": "Skyward Sonnet",
        "Elemental Burst": "Wind's Grand Ode"
    },
    recommended_build={
        "Weapon": "Skyward Harp",
        "Artifacts": "Viridescent Venerer"
    }
)
characters['Xiao'] = Character(
    name="Xiao",
    region="Liyue",
    element="Anemo",
    weapon="Polearm",
    talents={
        "Normal Attack": "Whirlwind Thrust",
        "Elemental Skill": "Lemniscatic Wind Cycling",
        "Elemental Burst": "Bane of All Evil"
    },
    recommended_build={
        "Weapon": "Primordial Jade Winged-Spear",
        "Artifacts": "Viridescent Venerer"
    }
)
characters['Jean'] = Character(
    name="Jean",
    region="Mondstadt",
    element="Anemo",
    weapon="Sword",
    talents={
        "Normal Attack": "Favonius Bladework – Dandelion",
        "Elemental Skill": "Gale Blade",
        "Elemental Burst": "Dandelion Breeze"
    },
    recommended_build={
        "Weapon": "Aquila Favonia",
        "Artifacts": "Viridescent Venerer"
    }
)
characters['Qiqi'] = Character(
    name="Qiqi",
    region="Liyue",
    element="Cryo",
    weapon="Sword",
    talents={
        "Normal Attack": "Ancient Sword Art: Heron's Cry",
        "Elemental Skill": "Adeptus Art: Herald of Frost",
        "Elemental Burst": "Adeptus Art: Preserver of Fortune"
    },
    recommended_build={
        "Weapon": "Sacrificial Sword",
        "Artifacts": "Blizzard Strayer"
    }
)
characters['Nilou'] = Character(
    name="Nilou",
    region="Sumeru",
    element="Hydro",
    weapon="Sword",
    talents={
        "Normal Attack": "Dance of the Tranquil Flow",
        "Elemental Skill": "Petal Dance",
        "Elemental Burst": "Dance of the Floral Waves"
    },
    recommended_build={
        "Weapon": "The Widsith",
        "Artifacts": "Heart of Depth"
    }
)
characters['Cyno'] = Character(
    name="Cyno",
    region="Sumeru",
    element="Electro",
    weapon="Polearm",
    talents={
        "Normal Attack": "Ashen Lightning",
        "Elemental Skill": "Sacred Rite: Wolf's Swiftness",
        "Elemental Burst": "Raging Vortex"
    },
    recommended_build={
        "Weapon": "Staff of the Scarlet Sands",
        "Artifacts": "Thundering Fury"
    }
)
characters['Tartaglia'] = Character(
    name="Tartaglia",
    region="Snezhnaya",
    element="Hydro",
    weapon="Bow",
    talents={
        "Normal Attack": "Cutting Torrent",
        "Elemental Skill": "Foul Legacy: Raging Tide",
        "Elemental Burst": "Havoc: Obliteration"
    },
    recommended_build={
        "Weapon": "Polar Star",
        "Artifacts": "Heart of Depth"
    }
)
# User-based search
search_name = input("Enter the character name to search: ").strip().lower()

found = False
for char in characters.values():
    if search_name in char.name.lower():  # case-insensitive partial match
        char.display_info()
        found = True

if not found:
    print(f"No character found with name containing '{search_name}'.")
