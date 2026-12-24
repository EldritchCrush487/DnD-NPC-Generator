import random

npc_list = []

species_list = ["Gnome", "Goblin", "Dwarf", "Elf", "Centaur", "Dark Elf", "Satyr", "Aasimar", "Dragonborn", "Half Orc", "Orc", "Halfling", "Half Elf", "Kobold", "Elemental", "Other"]

name_pool = {
    "gnome": {
        "first": ["Pynkit", "Bulkaat", "Dengnert", "Lanbem", "Tunsmic", "Alston", "Alvyn", "Boddynock", "Brocc", "Burgell", "Dimble", "Eldon", "Erky", "Fonkin", "Frug", "Gerbo", "Gimble", "Glim", "Jebeddo", "Kellen", "Namfoodle", "Orryn", "Roondar", "Seebo", "Sindri", "Warryn", "Wrenn", "Zook", "Bimpnottin", "Breena", "Caramip", "Carlin", "Donella", "Duvamil", "Ella", "Ellyjobell", "Ellywick", "Lilli", "Loopmottin", "Lorilla", "Mardnab", "Nissa", "Nyx", "Oda", "Orla", "Roywyn", "Shamil", "Tana", "Waywocket", "Zanna"],

        "last": ["Beren", "Daergel", "Folkor", "Garrick", "Nackle", "Murnig", "Ningel", "Raulnor", "Scheppen", "Timbers", "Turen"]
    },

    "halfling": {
        "first": ["Gilbert", "Dudo", "Thierry", "Sadoc", "Artaud", "Cotman", "Gunthar", "Isengar", "Fosco", "Adaldag", "Engelburge", "Lauren", "Rebecca", "Samantha", "Fredegunde", "Robinia", "Pandora", "Hildeburg", "Tanta", "Hildegund", "Dinodas", "Wandregisilus", "Bilbo", "Lull", "Monulph", "Ansegisel", "Nob", "Pippin", "Robur", "Hildfons", "Semolina", "Luitgarde", "Ruothilde", "Mantissa", "Rose", "Ingeltrud", "Nicole", "Melba", "Tatiana", "Gundrade", "Gersvinda", "Esmee"],

        "last": ["Bophin", "Hayward", "Hairyfoot", "Rumblebelly", "Underburrow", "Boulderhill", "Butcher", "Knotwise", "Bracegirdle", "Hornblower", "Goodchild", "Fairbairn", "Greenhand", "Burrowes", "Goodwort", "Mugwort", "Grubb", "Roper", "Finnagund", "Swiftfoot", "Harfoot", "Sackville", "Brandywood", "Brown", "Bottomhill", "Harfoot", "Goodbody", "Longriver", "Clayhanger", "Goodsong", "Lightfoot", "Gawkroger", "Took-Brandybuck", "Underburrow", "Gammidge", "Wanderfoot", "Longbottom", "Brandybuck", "Burrowes", "Thornburrow", "Sackville"]
    },

    "kobold": {
        "first": ["Zrig", "Vosz", "Khaug", "Birk", "Kheimgrec", "Gridaid", "Chrerkiand", "Autrig", "Bomgreg", "Ozzis", "Cheh", "Threh", "Chisz", "Zraz", "Ghrildoh", "Kherdriar", "Azding", "Zrinzux", "Zrardus", "Creekkes", "Zras", "Cras", "Khaz", "Gam", "Bhrazsi", "Ekkis", "Chrakze", "Threbuh", "Ubbam", "Threebhrasz", "Cleez", "Gaan", "Kisz", "Clel", "Ilziam", "Dokosz", "Vimge", "Shrongo", "Kiadin", "Vakkan", "Khung", "Cral", "Chreng"],

        "last": ["Largearm", "Hornsurge", "Orbmaster", "Steeldust", "Forepunch", "Hazedrifter", "Shatterback", "Rainrage", "Greenfang", "Steeljaw", "Darkstride", "Redmark", "Stonebow", "Rainstrike", "Brickbelt", "Flaskcoat", "Moltencutter", "Shatterbelt", "Leatherspine", "Starmaw", "Bronzefeather", "Skullseeker", "Nightdrifter", "Oatblower", "Barbedscar", "Tuskclaw", "Brickhorn", "Pinebane", "Grimeflare", "Wildeye", "Coldstalker", "Ironmaw", "Bloodbone", "Rockarm", "Stormbow", "Rockdrifter", "Dimhead", "Coldclaw", "Keenmane", "Skullbrand", "Hardfang", "Bouldergrog", "Mukbranch"]
    },

    "half elf": {
        "first": ["Vicparin", "Graosrin", "Greglareo", "Remfyndar", "Tyrros", "Ternaril", "Tertorin", "Sanleath", "Vilrion", "Jarthath", "Ameyra", "Jillihn", "Salei", "Meresia", "Milrona", "Gaennalore", "Susnalyn", "Aliralla", "Hilanys", "Thefna", "Wimfalen", "Derdeyr", "Galnian", "Xavthath", "Eirenas", "Farfinas", "Pierwin", "Nigsaran", "Wilruil", "Althorn", "Kysphenee", "Aublira", "Aalhera", "Edranthae", "Aalenyphe", "Avleth", "Marrathla", "Sapisys", "Haraele", "Amviel", "Huleath", "Berrynnon", "Mikavor"],

        "last": ["Paven", "Crasatra", "Urimyar", "Naexidor", "Bryhorn", "Wrannan", "Inabalar", "Virrora", "Heledithas", "Qikas", "Iarcan", "Iarvaris", "Norpetor", "Vajyre", "Yllarora", "Eilnan", "Parieth", "Heina", "Trayra", "Miarel", "Iarphine", "Brymoira", "Umeynore", "Lorafaren", "Shahorn", "Miagella", "Xilqirelle", "Wynlen", "Wranbella", "Daebella", "Tornelis", "Sarrel", "Daedove", "Caiqirelle", "Jomaris", "Elayarus", "Qiharice", "Faryra", "Farzumin", "Inagwyn", "Olalamin", "Naeynore", "Bryharice"]
    },
    
    "goblin": {
        "first": ["Glojb", "Ryl", "Uisb", "Cakz", "Troigs", "Azzinax", "Babolax", "Blixanix", "Crixizix", "Dazzaz", "Estrix", "Finizix", "Juzba", "Kaluzax", "Lyzaxa", "Mizzix", "Myznar", "Nixispix", "Paxizaz", "Ravixiz", "Stixil", "Sunnix", "Tozinox", "Uxivozi", "Vazozav", "Wexiny"],

        "last": [None]
    },

    "elemental": {
        "first": ["Hayle (Ice/Snow)", "Neptis (Water)", "Azura (Air)", "Hurican (Air)", "Hydran (Water)", "Halo (Air)", "Cole (Fire)", "Lios (Earth)", "Stratos (Air)", "Monsoo (Water)", "Iciclis (Ice/Snow)", "Celes (Air)", "Ignit (Fire)", "Grine (Earth)", "Granius (Earth)", "Pyroc (Fire)", "Puddles (Water)", "Crystal (Ice/Snow)", "Terros (Earth)", "Scorch (Fire)", "Stratos (Air)", "Aquara (Water)", "Theran (Earth)", "Lutum (Earth)", "Incedis (Fire)", "Core (Earth)", "Glace (Ice/Snow)", "Flashfire (Fire)", "Crystal (Ice/Snow)", "Neptis (Water)", "Bulder (Earth)", "Terrane (Earth)", "Sigmis (Fire)", "Flo (Water)", "Blyze (Fire)", "Magmis (Fire)", "Huricus (Air)", "Slait (Earth)", "Brine (Water)", "Cyclonius (Air)", "Crayg (Earth)"],

        "last": [None]
    },

    "satyr": {
        "first": ["Maad", "Koq", "Jor", "Gun", "Gniq", "Needses", "Nainec", "Kadul", "Zhodoc", "Stremel", "Vice", "Strosae", "Fese", "Kumia", "Xeqo", "Rachuka", "Wrovfuma", "Ghaikoke", "Mosfuke", "Triottacka", "Knev", "Ciol", "Ghud", "Gex", "Xov", "Daccaem", "Dryhpaar", "Krepnol", "Zrifsir", "Prilfoth", "Saadea", "Zriely", "Jacia", "Ghiaba", "Xuly", "Innumea", "Gicsusae", "Pescucia", "Rosfaigea", "Foqynea", "Xhun", "Zhen", "Nuz"],

        "last": [None]
    },

    "aasimar": {
        "first": ["Barbiel", "Ophiel", "Micah", "Hamon", "Zuriel", "Morieshal", "Zachriel", "Zadkiel", "Israfel", "Sidqiel", "Cadriel", "Remliel", "Hadariel", "Amnayel", "Ambriel", "Gagiel", "Theliel", "Semyaza", "Zophiel", "Valoel", "Dubbiel", "Karlel", "Radueriel", "Arariel", "Telantes", "Boamiel", "Ruhiel", "Saniel", "Adellum", "Gadriel", "Haniel", "Verchiel", "Cadriel", "Telantes", "Anaiel", "Remliel", "Arariel", "Iaoel", "Vretiel", "Semyaza", "Amriel", "Conah", "Omniel"],

        "last": [None]
    },

    "half orc": {
        "first": ["Bad", "Gurg", "Crikhak", "Brokran", "Tunvaas", "Thezekrit", "Mangrem", "Kailevirg", "Khidhet", "Lurgizuull", "Nokturd", "Sudre", "Hikes", "Uzizush", "Dengakars", "Kourvon", "Ton", "Hal", "Aastaysa", "Ubaazax", "Itarsous", "Sorsaaras", "Dezamard", "Ivrash", "Mulgrux", "Bendush", "Undrum", "Zubum", "Haivucaym", "Candocurdtin", "Cet", "Coghuo", "Henai", "Givru", "Uvigru", "Bulha", "Tianli", "Kellat", "Turdbeth", "Cet", "Mayvulli", "Olnay", "Sal"],

        "last": [None]
    },

    "dragonborn": {
        "first": ["Dracgig", "Hesthox", "Sircegg", "Basthoth", "Zacdian", "Hiaskan", "Anskirioph", "Buzziadund", "Trinukriak", "Drajulgus", "Ithu", "Tiotrut", "Siokko", "Etheat", "Stholkaex", "Kraskes", "Ektonit", "Dalgiolos", "Uselget", "Ibeacrus", "Mustha", "Baershish", "Thaghrix", "Gealli", "Buzhis", "Leldroth", "Doghrubis", "Chazgaelat", "Korignush", "Struzoshti", "Sthognoh", "Iedhrith", "Tuthra", "Dardrez", "Sthaghrut", "Lurzaesh", "Ainuzath", "Niashtishux", "Sethusnas", "Kruliensus", "Raildrah", "Hurdu", "Thadro"],

        "last": [None]
    },

    "orc": {
        "first": ["Xokuk", "Guag", "Gnarg", "Mugdul", "Zurgha", "Snakha", "Varbuk", "Ohomdud", "Khagra", "Dumburz", "Mogak", "Arob", "Urog", "Yazgash", "Orbul", "Homraz", "Rulfim", "Homraz", "Murbol", "Yazgash", "Shagrol", "Vrothu", "Ougha", "Fandagh", "Lorzub", "Yughragh", "Hebub", "Spathu", "Abbas", "Furbog", "Yotul", "Shadbak", "Badbog", "Durz", "Lagakh", "Gul", "Glob", "Bugdurash", "Bulfim", "Bulfim", "Narfu", "Slughig", "Buomaugh"],

        "last": [None]
    },

    "dwarf": {
        "first": ["Kindith", "Aggoli", "Moznurum", "Davomi", "Krakunri", "Adrik", "Alberich", "Baern", "Barendd", "Brottor", "Bruenor", "Dain", "Darrak", "Delg", "Eberk", "Einkil", "Fargrim", "Flint", "Gardain", "Harbek", "Kildrak", "Morgran", "Orsik", 'Oskar', "Rangrim", "Rurik", "Taklinn", "Thoradin", "Thorin", "Tordek", "Traubon", "Travok", "Ulfgar", "Veit", "Vondal", "Amber", "Artin", "Audhild", "Bardryn", "Dagnal", "Diesa", "Eldeth", "Falkrunn", "Finellen", "Gunnloda", "Gurdis", "Helja", "Hlin", "Kathra", "Kristryd", "Ilde", "Liftrasa", "Mardred", "Riswynn", "Sannl", "Torbera", "Torgga", "Vistra"],

        "last": ["Balderk", "Battlehammer", "Brawnanvil", "Dankil", "Fireforge", "Frostbeard", "Gorunn", "Holderhek", "Ironfist", "Loderr", "Lutgehr", "Rumnaheim", "Strakeln", "Torunn", "Ungart"]
    },

    "elf": {
        "first": ["Edrym", "Meriel", "Arbane", "Sylvar", "Vaeril", "Ara", "Bryn", "Del", "Eryn", "Faen", "Innil", "Lael", "Mella", "Naill", "Naeris", "Phann", "Rael", "Rinn", "Sai", "Syllin", "Thia", "Vall", "Adran", "Aelar", "Aramil", "Arannis", "Aust", "Beiro", "Berrian", "Carric", "Enialis", "Erdan", "Erevan", "Galinndan", "Hadarai", "Heian", "Himo", "Immeral", "Ivellios", "Laucian", "Mindartis", "Paelias", "Peren", "Quarion", "Riardon", "Rolen", "Soveliss", "Thamior", "Tharivol", "Theren", "Varis", "Adrie", "Althaea", "Anastrianna", "Andraste", "Antinua", "Bethrynna", "Birel", "Caelynn", "Drusilia", "Enna", "Felosial", "Ielenia", "Jelenneth", "Keyleth", "Leshanna", "Lia", "Meriele", "Mialee", "Naivara", "Quelenna", "Quillathe", "Sariel", "Shanairra", "Shava", "Silaqui", "Theirastra", "Thia", "Vadania", "Valanthe", "Xanaphia"],

        "last": ["Lura", "Sarrie", "Rogwyn", "Famys", "Carro", "Amakiir (Gemflower)", "Amastacia (Starflower)", "Galanodel (Moonwhisper)", "Holimion (Diamonddew)", "Ilphelkiir (Gemblossom)", "Liadon (Silverfrond)", "Meliamne (Oakenheel)", "Naïlo (Nightbreeze)", "Siannodel (Moonbrook)", "Xiloscient (Goldpetal)"]
    },

    "centaur": {
        "first": ["Aphrios", "Posano", "Agomene", "Phoebestra", "Olyse", "Xenon", "Thera", "Boros", "Myrina", "Kaelen", "Lycus", "Olaria", "Drusus", "Cyrene", "Varis", "Pythia", "Kiron", "Damara", "Zephyrus", "Ismene", "Rhadamanth", "Phaedra", "Korak", "Thalestris", "Jarek", "Hestia", "Tybalt", "Galatea", "Orrin", "Naida", "Theron", "Elysea", "Kethos", "Sylvane", "Myron"],

        "last": ["Skyrunner", "Earthshaker", "Bramblewalker", "Sunwatcher", "Windracer", "Boulderhoof", "Riverstrider", "Shadowglade", "Starstrike", "Oakheart", "Frostgallop", "Wildbound", "Flintfoot", "Cloudchaser", "Thornmantle"]
    },

    "dark elf": {
        "first": ["Vodry", "Alva", "Ryld", "Irah", "Gelvoc", "Akorual", "Alaunva", "Alyafay", "Balynrae", "Belara", "Chessisstra", "Dirzlay", "Drisjs", "Erelarra", "Erelvyll", "Erelzyne", "Faeraer", "Felyna", "Filftyrr", "Gaussryna", "Ghuanaer", "Haelafae", "Illiamstin", "Jhaelavin", "Jhulcice", "Jhulisstra", "Lirdintra", "Luada", "Slyndra", "Velna", "Myrrha", "Rhylra", "Tirrae", "Ezlyn", "Lyntra", "Haelqualyn", "Xoraenar", "Illiamoyss", "Ylnar", "Jhaelstra", "Zarar", "Nalfein", "Gromph", "Dantrag", "Minthara", "Malice", "Briza", "Dinin", "Vierna", "Sos'Umptu"],

        "last": ["Civra", "Zusa", "Tagnun", "Ghuri", "Dremre", "Do'Urden", "Baenre", "Barrison", "Del'Armgo", "Branche", "Hun'ett", "Mizzrym", "Vandree", "Xorlarrin", "DeVir", "Kenafin", "Melarn", "Noquar", "Faen", "Tlabbar", "Tuin'Tarl", "Melarche", "Duskryn", "Horlbar", "Srune'lett", "Druu'giir", "Hunzrin", "Shobalar", "Ixit'shii", "Higure", "Symryvvin", "Fathomlin", "Freth", "Auvryndar", "Godeep", "Ousstyl", "Zolond", "Oblodra", "Claddath", "Despana", "A'Daragon", "Auvryath", "Avithoul", "Avaeir", "Ahbruyn", "Aleanrahel", "Alet'taz", "Drodeen", "Arabani", "Argith", "Argonrae", "Arkenep"]
    },

    "other": {
        "first": ["Kieran", "Chadli", "Kellam", "Iluz", "Larc", "Balthier", "Venkalth", "Fane", "Nadir", "Sephiran", "Link", "Talon", "Laguna", "Talon", "Draven", "Ashen", "Zaine", "Amada", "Carmin", "Alabaster", "Blight", "Lauden", "Weiss", "Eldritch", "Law", "Omen", "Amaranth", "Weiss", "Eldon", "Gloom", "Zen", "Alabaster", "Draven", "Elliot", "Max", "Weiss", "Jude", "Rogue", "Laguna", "Axel", "Blade", "Emmit", "Maggart", "Darazi", "Hemy", "Doth", "Fedo", "Weron", "Xizy", "Mes", "Jasez", "Rebah", "Frko", "Jesal", "Omice", "Loren", "Morina", "Bryli", "Maec", "Fitez"],

        "last": ["Nobleshine", "Titanblossom", "Sharpsworn", "Freefeather", "Crowweaver", "Honorstrider", "Autumngloom", "Golddane", "Rageglory", "Fullgrove", "Hazewoods", "Spidercaller", "Brighthair", "Raintrap", "Windthorn", "Threestrike", "Rockstrength", "Mournbringer", "Whitevale", "Hammermight", "Sternsnarl", "Rageshadow", "Burningaxe", "Pinecrusher", "Wheatwalker", "Meadowshaper", "Hilldream", "Hawkrun", "Windbraid", "Dirgemark", "Caskkeeper", "Liongrove", "Truegrain", "Truetrapper", "Flatwood", "Wildpunch", "Singlereaper", "Hammertrack", "Dayglide", "Greathelm", "Runeriver", "Doomtrack", "Flamesnout", "Fade", "Drach", "Le Rouge", "Murik", "Depraysie", "Ash", "Evilian", "Moriarty", "Le Torneau", "Vossen", "Hallewell", "Tenebris", "Sephiran", "Victor", "Angelsin", "Fade", "Carpathia", "Shadowwalker", "Angelsin", "Tempest", "Aura", "Barlow", "Roseberg", "Roseberg", "Cloven", "Caligari", "Keeling", "Helion", "Chalice", "Morgan", "Helion", "Devonshire", "Jinx", "Graeme", "Maleficum", "Lynx", "Zayne", "Brevil", "Borges", "Cross", "Villalobos", "Talbot", "Eastaley", "Robsen", "Crystalgazer", "Nightaxe", "Wiseweaver", "Twilighttoe", "Crestglory", "Steeleyes", "Truegust", "Fogdream", "Youngfury", "Hammerhair"]
    }

}

descriptors = {
    "age": ["Young", "Middle-aged", "Old"],

    "voice" : {
        "pitch": ["Deep", "Low pitch", "Medium pitch", "High pitch"],
        
        "volume": ["Whispering", "Forceful", "Booming", "Normal volume", "Soft-spoken"],
        
        "speed": ["Normal speed", "Slow", "Fast"],
        
        "mannerism": ["Speaks in a monotone", "Says um a lot", "long pauses between words", "Speaks in a very formal manner", "Breathy voice", "Gravelly", "Nasally", "Gruff"]
    },

    "hair": ["A bun", "A comb-over", "A widow's peak", "Short ponytail", "Long ponytail", "Short frizzy hair", "Bald", "A short braid", "A long braid", "A mohawk", "A buzzcut", "A pixie cut", "A pompadour", "Long frizzy hair"],

    "height": ["Average height", "Tall", "Short"],

    "build": ["Slim", "Stout", "Athletic", "Stocky", "Heavy"],

    "quirk": ["They wear a lot of jewelry", "Scar on their nose", "They aren't wearing shoes", "They have freckles", "They wear a large hat", "Lip piercing", "They wear a scarf", "They have a unibrow", "They wear a pendant around their neck", "They have a slight tremor in their hands", "They walk with a limp", "They wear a lot of rings",  "Their clothes look expensive", "Eyebrow piercing"],

    "job": ["Tavernkeeper", "Innkeeper", "Merchant", "Guard", "Bandit", "Shopkeeper", "Stand worker", "Bartender", "Blacksmith", "Artisan", "Magic Shopkeeper", "Priest"]

}



def generate_npc(species):
    species = species.lower()
    first_name_list_choice = random.randint(1, 10)
    if first_name_list_choice <= 9:
        first = random.choice(name_pool[species]["first"])
    else:
        first = random.choice(name_pool["other"]["first"])
    last_name_list_choice = random.randint(1, 10)
    if last_name_list_choice <= 8:
        last = random.choice(name_pool[species]["last"])
    else:
        last = random.choice(name_pool["other"]["last"])
    if last is None:
        full_name = first
    else:
        full_name = (f"{first} {last}")
    pitch = random.choice(descriptors["voice"]["pitch"])
    volume = random.choice(descriptors["voice"]["volume"])
    speed = random.choice(descriptors["voice"]["speed"])
    mannerism = random.choice(descriptors["voice"]["mannerism"])
    age = random.choice(descriptors["age"])
    hair = random.choice(descriptors["hair"])
    build = random.choice(descriptors["build"])
    quirk = random.choice(descriptors["quirk"])
    height = random.choice(descriptors["height"])
    job = random.choice(descriptors["job"])
    species = species.title()
    print(f"\n{species}: \n{full_name}\n")
    print(f"Age: \n{age}\n")
    print(f"Voice: \n{pitch}, {volume}, {speed}, {mannerism}\n")
    print(f"Build: \n{build}\n")
    print(f"Height: \n{height}\n")
    print(f"Hair: \n{hair}\n")
    print(f"Quirk: \n{quirk}\n")
    print(f"Job: \n{job}\n")
    npc_list.append(f"\033[1m\033[36m{species}\033[0m: {full_name}")

def check_species(species):
    if species in species_list:
        generate_npc(species)
    else:
        species = random.choice(species_list)
        generate_npc(species)

def main():
    greeting = "\033[1m\033[36mHow many NPCs do you want? \033[0m"
    while True:
        while True:
            try:
                num_npcs = int(input(greeting))
                if num_npcs < 1:
                    print("Enter a number that is 1 or more please")
                else:
                    break
            except ValueError:
                print("Input a number please")
        print("\nSpecies Options: ")
        print(*species_list, sep = ", ")
        print("or Random")
        print("")
        for i in range(num_npcs):
            species = input("\n\033[1m\033[36mWhat species do you want? \033[0m").strip().title()
            check_species(species)
        print("\n\n\033[1m\033[32mFinal List:\033[0m")
        print(*npc_list, sep = "\n\n")
        while True:
            proceed = input("\033[1m\033[36m\n\nDo you want to generate more NPCs? (y/n): \033[0m ").strip().lower()
            if proceed == "n":
                break
            elif proceed == "y":
                greeting = "\033[1m\033[36mHow many more NPCs do you want? \033[0m"
                print("")
                break
            else:
                print("Please respond y or n")
        if proceed == "n":
            break

if __name__ == "__main__":
    main()