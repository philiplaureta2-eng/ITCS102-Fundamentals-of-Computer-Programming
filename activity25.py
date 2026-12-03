
# ===== DATA: nested dictionary with different anime =====

tanjiro = ["Demon Slayer who wants to save his sister", "Water Breathing and Hinokami Kagura"]
nezuko = ["Demon girl who protects humans", "Blood Demon Art"]
zenitsu = ["Demon Slayer who uses Thunder Breathing", "Thunderclap and Flash"]

deku = ["Boy who dreams of becoming the greatest hero", "One For All"]
bakugo = ["Explosive hero student", "Explosion Quirk"]
todoroki = ["Son of Endeavor", "Half-Cold Half-Hot"]

guts = ["Black Swordsman seeking revenge", "Dragon Slayer Sword"]
griffith = ["Leader of the Band of the Hawk", "Femto Transformation"]

hinata = ["Volleyball player from Karasuno High", "Quick Attack"]
kageyama = ["Genius setter of Karasuno High", "Precision Setting"]
ushijima = ["Powerful ace of Shiratorizawa", "Left-Handed Spike"]

ash = ["Pokemon trainer aiming to be a Pokemon Master", "Pokemon Training"]
red = ["Legendary Pokemon Trainer", "Pokemon Battle Master"]

# ===== ANIME DICTIONARIES =====

demon_slayer = {
    "Tanjiro": tanjiro,
    "Nezuko": nezuko,
    "Zenitsu": zenitsu
}

my_hero_academia = {
    "Deku": deku,
    "Bakugo": bakugo,
    "Todoroki": todoroki
}

berserk = {
    "Guts": guts,
    "Griffith": griffith
}

haikyuu = {
    "Hinata": hinata,
    "Kageyama": kageyama,
    "Ushijima": ushijima
}

pokemon = {
    "Ash": ash,
    "Red": red
}

# ===== GENRES =====

action = {
    "Demon Slayer": demon_slayer,
    "My Hero Academia": my_hero_academia,
    "Berserk": berserk
}

sports = {
    "Haikyuu": haikyuu
}

adventure = {
    "Pokemon": pokemon
}

anime = {
    "Action": action,
    "Sports": sports,
    "Adventure": adventure
}


# ===== FUNCTIONS: each one does ONE job =====

def choose(dictionary, label, allow_new=False):
    """Show the keys as a numbered menu and return the one the user picks."""
    options = []
    for key in dictionary:
        options.append(key)

    if allow_new:
        print("  0 - (new " + label + ")")

    for i in range(len(options)):
        print(" ", i + 1, "-", options[i])

    while True:
        try:
            number = int(input("Enter the " + label + " number: "))
        except ValueError:
            print("Numbers only.")
            continue

        if allow_new and number == 0:
            new_key = input("Name of the new " + label + ": ")
            dictionary[new_key] = {}
            return new_key

        if number >= 1 and number <= len(options):
            return options[number - 1]

        print("No such number. Try again.")


def show_character(name, info):
    """Print one character's name, description and power."""
    print("    " + name)
    print("      Description:", info[0])
    print("      Power:", info[1])


def visit_anime():
    """Let the user pick a genre, anime, then character."""
    print("Which genre?")
    category = choose(anime, "genre")

    print("Which anime in", category + "?")
    title = choose(anime[category], "anime")

    characters = anime[category][title]

    print("Welcome to", title, "- characters here:")
    for name in characters:
        print("  *", name)

    print("Who do you want to meet?")
    name = choose(characters, "character")

    show_character(name, characters[name])


def show_all():
    """Print every genre, title and character."""
    for category, titles in anime.items():
        print(category)

        for title, characters in titles.items():
            print("  " + title)

            for name, info in characters.items():
                show_character(name, info)


def count_characters():
    """Return how many characters there are in total."""
    count = 0

    for titles in anime.values():
        for characters in titles.values():
            count = count + len(characters)

    return count


def search_character(search):
    """Print where a character is from, or not found."""
    found = False

    for category, titles in anime.items():
        for title, characters in titles.items():

            if search in characters:
                print(search, "is from", title, "(" + category + ")")
                show_character(search, characters[search])
                found = True

    if found == False:
        print(search, "not found.")


def add_character():
    """Ask where the character belongs, then save it."""
    print("Where does the character belong?")
    category = choose(anime, "genre", allow_new=True)

    print("Which anime in", category + "?")
    title = choose(anime[category], "anime", allow_new=True)

    name = input("Character name: ")
    description = input("Description: ")
    power = input("Power: ")

    anime[category][title][name] = [description, power]

    print(name, "was saved in", category, ">", title)


# ===== MAIN PROGRAM =====

while True:
    print()
    print("===== ANIME DATABASE =====")
    print("1. Visit an anime")
    print("2. Show everything")
    print("3. Search a character")
    print("4. Add a character")
    print("5. Count characters")
    print("6. Exit")

    choice = input("Choice: ")

    if choice == "1":
        visit_anime()

    elif choice == "2":
        show_all()

    elif choice == "3":
        name = input("Character name: ")
        search_character(name)

    elif choice == "4":
        add_character()

    elif choice == "5":
        print("Total characters:", count_characters())

    elif choice == "6":
        print("Sayonara!")
        break

    else:
        print("Invalid choice. Enter 1 to 6.")
