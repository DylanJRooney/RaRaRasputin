# Imports
import time
import random

# Variables
government_budget = 100
economic_stability = 40
revolution_progress = 0
great_war = 50
peasant_hunger = 60
peasant_anger = 0
urbanite_hunger = 50
urbanite_anger = 0
tsarina_approval = 100
tsarina_power = 75
minsk_siege = "no"
kiev_siege = "no"
marxists_fired_on = "no"
lenin_here = "no"
reset_budget = "no"
reset_economy = "no"
reset_economy2 = "no"

# Cities
urban_citys = ["Moscow", "Petrograd", "Vladivostok", "Kiev", "Warsaw", "Odessa", "Riga", "Tsaritsyn"]

rural_citys = ["Kharkiv", "Kazan", "Vilnius", "Saratov", "Yekaterinoslav", "Tiflis", "Astrakhan", "Nizhny Novgorod", "Baku", "Samara", "Voronezh", "Kishinev", "Tashkent", "Novosibirsk", "Omsk", "Krasnoyarsk", "Irkutsk", "Tomsk", "Yakutsk", "Ulan-Ude", "Petropavlovsk-Kamchatsky", "Magadan", "Smolensk", "Vologda", "Pskov", "Kostroma", "Tambov"]

citys = urban_citys + rural_citys

# Introduction
def display_intro():
    print("Hello Grigori Rasputin, Tsar Nicholas II has left to command the army of the Russian Empire. His wife, Tsarina Alexandra, has been left in charge and you are her personal advisor.")
    time.sleep(6)
    print("Your goal is to maintain the stability of the Russian Empire and prevent the revolution from taking over. Should the peasants or urbanites become too revolutionary, they will attempt a revolution against the Tsarina.")
    time.sleep(6)
    print("You may also wish to further your grip on the Empire by eating away at the power of the Tsarina and appealing to the peasants and urbanites to hijack the revolution and take control.")
    time.sleep(8)
    print("Good luck, Rasputin.")
    time.sleep(3)

# Displays the status (budget, economic stability, etc.)
def display_status():
    print("\nCurrent Status:")
    print(f"Government Budget: ₽{government_budget} M")
    print(f"Economic Stability: {economic_stability}%")
    print(f"Revolution Progress: {revolution_progress}%")
    print(f"Great War: {great_war}%")
    print(f"Peasant Hunger: {peasant_hunger}%")
    print(f"Peasant Anger: {peasant_anger}%")
    print(f"Urbanite Hunger: {urbanite_hunger}%")
    print(f"Urbanite Anger: {urbanite_anger}%")
    print(f"Tsarina's Approval: {tsarina_approval}%")
    print(f"Tsarina's Power: {tsarina_power}%\n")

# Displays the event
def display_event(event):
    if 'event' in event:
        print("\nRandom Event:")
        print(event["event"])
        print("\nOptions:")
        options_printed = set()  # To keep track of printed options
        for option in event["options"]:
            if option['text'] not in options_printed:
                print(f"{len(options_printed) + 1}. {option['text']}")
                options_printed.add(option['text'])
    else:
        print("Error: Event information is missing.")

# Manages event choices
def choice_menu(choices):
    if 'options' in choices:
        event = choices

        # Display the event
        display_event(event)

        while True:
            choice = input("Enter your choice: ")
            if choice.isdigit() and int(choice) <= len(event["options"]):
                return int(choice)
            else:
                print("Invalid choice. Please enter a valid number.")
    else:
        print("Error: Event options are missing.")
        return 0  # Returning a default choice in case of missing options

# Applies status changes
def apply_effects(effects):
    global government_budget, economic_stability, revolution_progress, great_war, peasant_hunger, peasant_anger, urbanite_hunger, urbanite_anger, tsarina_approval, tsarina_power, minsk_siege, kiev_siege, marxists_fired_on, lenin_here, reset_budget, reset_economy, reset_economy2

    for key, value in effects.items():
        if key == "government_budget":
            government_budget += value
        elif key == "economic_stability":
            economic_stability = max(0, min(100, economic_stability + value))
        elif key == "revolution_progress":
            revolution_progress = max(0, min(100, revolution_progress + value))
        elif key == "great_war":
            great_war = max(0, min(100, great_war + value))
        elif key == "peasant_hunger":
            peasant_hunger = max(0, min(100, peasant_hunger + value))
        elif key == "peasant_anger":
            peasant_anger = max(0, min(100, peasant_anger + value))
        elif key == "urbanite_hunger":
            urbanite_hunger = max(0, min(100, urbanite_hunger + value))
        elif key == "urbanite_anger":
            urbanite_anger = max(0, min(100, urbanite_anger + value))
        elif key == "tsarina_approval":
            tsarina_approval = max(0, min(100, tsarina_approval + value))
        elif key == "tsarina_power":
            tsarina_power = max(0, min(100, tsarina_power + value))
        elif key == "minsk_siege":
            minsk_siege = value
        elif key == "kiev_siege":
            kiev_siege = value
        elif key == "marxists_fired_on":
            marxists_fired_on = value
        elif key == "lenin_here":
            lenin_here = value
        elif key == "reset_budget":
            reset_budget = value
        elif key == "reset_economy":
            reset_economy = value
        elif key == "reset_economy2":
            reset_economy2 = value

# Passive status changes
def passive_changes():
    global revolution_progress, peasant_anger, urbanite_anger, government_budget, tsarina_power, tsarina_approval, economic_stability, peasant_hunger, urbanite_hunger, great_war, lenin_here

    if peasant_hunger > 50 and peasant_hunger < 75:
        peasant_anger += 2
        print("The peasants are unhappy with their hunger.")
        time.sleep(2)
    elif peasant_hunger >= 75:
        peasant_anger += 5
        tsarina_approval -= 1
        print("The peasants are starving and becoming radical!")
    elif urbanite_hunger > 60 and urbanite_hunger < 80:
        urbanite_anger += 2
        print("The urbanites are unhappy with their hunger.")
        time.sleep(2)
    elif urbanite_hunger >= 80:
        urbanite_anger += 5
        tsarina_approval -= 2
        print("The urbanites are starving and becoming radical!")
    elif peasant_anger > 50 and urbanite_anger > 50 and (peasant_hunger < 80 or urbanite_hunger < 80):
        revolution_progress += 2
        tsarina_approval -= 3
        print("The people are angry at the government.")
        time.sleep(2)
    elif peasant_anger > 50 and urbanite_anger <= 50 and (peasant_hunger < 80 or urbanite_hunger < 80):
        revolution_progress += 1
        tsarina_approval -= 1
        print("The peasants are angry at the government.")
        time.sleep(2)
    elif peasant_anger <= 50 and urbanite_anger > 50 and (peasant_hunger < 80 or urbanite_hunger < 80):
        revolution_progress += 1
        tsarina_approval -= 2
        print("The urbanites are angry at the government.")
        time.sleep(2)
    elif peasant_anger > 50 and urbanite_anger > 50 and (peasant_hunger >= 80 or urbanite_hunger >= 80):
        revolution_progress += 5
        tsarina_approval -= 3
        print("The people are radicalising.")
        time.sleep(2)
    elif peasant_anger > 50 and urbanite_anger <= 50 and (peasant_hunger >= 80 or urbanite_hunger >= 80):
        revolution_progress += 1
        tsarina_approval -= 1
        print("The peasants are radicalising.")
        time.sleep(2)
    elif peasant_anger <= 50 and urbanite_anger > 50 and (peasant_hunger >= 80 or urbanite_hunger >= 80):
        revolution_progress += 1
        tsarina_approval -= 2
        print("The urbanites are radicalising.")
        time.sleep(2)
    elif revolution_progress > 25 and (lenin_here == "yes" or (peasant_anger > 75 or urbanite_anger > 75)):
        revolution_progress -= 1
        government_budget -= 2
        tsarina_power -= 1
        tsarina_approval -= 1
        print("Revolutionary Marxists are robbing from the government budget.")
        time.sleep(2)
    elif revolution_progress > 50 and lenin_here == "yes":
        revolution_progress += 1
        peasant_anger -= 1
        urbanite_anger -= 1
        tsarina_power -= 2
        tsarina_approval -= 1
        print("The Marxist revolution is progressing.")
        time.sleep(2)
    elif economic_stability < 25:
        peasant_anger += 1
        urbanite_anger += 2
        tsarina_approval -= 2
        government_budget -= 1
        print("Poor economic management is leading to currency deflation.")
        time.sleep(2)
    elif peasant_hunger < 10:
        peasant_anger -= 2
        print("The peasants are happy.")
        time.sleep(2)
    elif urbanite_hunger < 10:
        urbanite_anger -= 2
        tsarina_approval += 1
        print("The urbanites are happy.")
        time.sleep(2)
    elif economic_stability < 15:
        economic_stability -= 1
        tsarina_approval -= 1
        print("The economy is failing.")
        time.sleep(2)
    elif economic_stability > 70 and economic_stability < 85:
        economic_stability += 1
        tsarina_approval += 1
        print("The economy is growing.")
        time.sleep(2)
    elif economic_stability >= 85:
        economic_stability += 1
        urbanite_hunger -= 2
        peasant_hunger -= 1
        urbanite_anger -= 2
        peasant_anger -= 1
        tsarina_approval += 2
        print("The economy is prospering and living conditions are increasing.")
    elif great_war >= 60:
        urbanite_anger -= 3
        peasant_anger -= 1
        tsarina_approval += 1
        print("Our progress against the Germans is improving morale.")
        time.sleep(2)
    elif great_war <= 30:
        urbanite_anger += 2
        peasant_anger += 2
        tsarina_approval -= 1
        print("Our losses against the Germans are decreasing morale.")
        time.sleep(2)
    elif revolution_progress > 50 and lenin_here == "yes":
        revolution_progress += 2
        urbanite_anger += 3
        peasant_anger += 2
        tsarina_power -= 1
        tsarina_approval -= 1
        print(f"Vladimir Lenin is making radical speeches in {random.choice(citys)}")
        time.sleep(2)
    elif tsarina_approval < 40 or (marxists_fired_on == "yes" and tsarina_approval < 50) and tsarina_approval > 0:
        tsarina_power += 2
        tsarina_approval -= 1
        print("The Tsarina is growing disdainful for your poor decisions and is attempting to secure power.")
        time.sleep(2)
    elif tsarina_approval <= 0:
        tsarina_power += 5
        print("The Tsarina is attempting to replace you.")
        time.sleep(2)
    elif tsarina_approval >= 80 and tsarina_power <= 75:
        economic_stability += 1
        urbanite_hunger -= 1
        peasant_hunger -= 1
        urbanite_anger -= 1
        peasant_anger -= 1
        revolution_progress -= 1
        print("Pleasing the Tsarina makes life easier.")
        time.sleep(2)
    elif tsarina_approval >= 80 and tsarina_power > 75:
        economic_stability += 2
        urbanite_hunger -= 2
        peasant_hunger -= 2
        urbanite_anger -= 2
        peasant_anger -= 2
        revolution_progress -= 2
        government_budget += 1
        print("Pleasing the Tsarina makes life much easier.")
        time.sleep(2)
    elif peasant_anger < 30 and urbanite_anger < 30 and (peasant_hunger <= 40 or urbanite_hunger <= 40):
        revolution_progress -= 5
        tsarina_approval += 3
        print("The people are deradicalising.")
        time.sleep(2)
    elif peasant_anger < 30 and urbanite_anger >= 30 and (peasant_hunger <= 50 or urbanite_hunger <= 35):
        revolution_progress -= 1
        tsarina_approval += 1
        print("The peasants are deradicalising.")
        time.sleep(2)
    elif peasant_anger <= 50 and urbanite_anger > 50 and (peasant_hunger <= 35 or urbanite_hunger <= 50):
        revolution_progress -= 1
        tsarina_approval += 2
        print("The urbanites are deradicalising.")
        time.sleep(2)
    elif revolution_progress < 20 and lenin_here == "yes":
        revolution_progress -= 1
        peasant_anger -= 2
        urbanite_anger -= 2
        tsarina_approval += 1
        print("Lenin is losing popularity.")
        time.sleep(2)

# Main
def main():
    global economic_stability, peasant_hunger, urbanite_hunger, peasant_anger, urbanite_anger, tsarina_approval, reset_budget, government_budget, reset_economy, reset_economy2

    # Intro
    skip = input("Skip intro? (y/n): ")
    if skip.lower() == "n" or skip.lower() == "no":
        display_intro()

    # Initial status
    display_status()
    time.sleep(4)

    previous_event = None
    # Main loop
    while True:
        # Random events
        random_events = [
            {
                "event":
                "The Germans have taken siege to Minsk!",
                "options": [
                    {
                        "text":
                        "Defend Minsk, we must not lose another city!",
                        "effects": {
                            "great_war": -10,
                            "tsarina_approval": -10,
                            "peasant_anger": +5,
                            "urbanite_anger": +5,
                            "minsk_siege": "yes"
                        },
                        "feedback":
                        "We have failed to defend the city, it's a disaster!\n"
                        "Great War: -10%\n"
                        "Tsarina's Approval: -10%\n"
                        "Peasant Anger: +5%\n"
                        "Urbanite Anger: +5%"
                    },  # Set minsk_siege to "yes" if chosen
                    {
                        "text":
                        "Fall back from the city, we have to choose our battles if we don't want to lose more men!",
                        "effects": {
                            "great_war": -10,
                            "tsarina_approval": -5,
                            "peasant_anger": +5,
                            "urbanite_anger": +5,
                            "minsk_siege": "yes"
                        },
                        "feedback":
                        "The city has fallen, this better be worth it.\n"
                        "Great War: -10%\n"
                        "Tsarina's Approval: -5%\n"
                        "Peasant Anger: +5%\n"
                        "Urbanite Anger: +5%"
                    },  # Set minsk_siege to "yes" if chosen
                    {
                        "text":
                        "Conscript Belarusian peasants to defend the city!",
                        "effects": {
                            "great_war": +5,
                            "peasant_hunger": +5,
                            "tsarina_approval": +10,
                            "peasant_anger": +5,
                            "urbanite_anger": -10,
                            "minsk_siege": "saved"
                        },
                        "feedback":
                        "Minsk has been saved!\n"
                        "Great War: +5%\n"
                        "Peasant Hunger: +5%\n"
                        "Tsarina's Approval: +10%\n"
                        "Peasant Anger: +5%\n"
                        "Urbanite Anger: -10%"
                    },
                ],
                "exclusion_condition":
                lambda: minsk_siege == "yes" or minsk_siege == "saved" or minsk_siege == "saved_2" or government_budget <= 0
            },  
            # 1st Siege of Minsk
            {
                "event":
                "The Germans have returned to Minsk, this time it is encircled!",
                "options": [
                    {
                        "text":
                        "Tell our soldiers to fight to the death!",
                        "effects": {
                            "great_war": -15,
                            "tsarina_approval": -5,
                            "peasant_anger": +10,
                            "urbanite_anger": +5,
                            "minsk_siege": "yes"
                        },
                        "feedback":
                        "Our soldiers fought hard but they were cut off from resupply and reinforcements and the city has been lost.\n"
                        "Great War: -15%\n"
                        "Tsarina's Approval: -5%\n"
                        "Peasant Anger: +10%\n"
                        "Urbanite Anger: +5%"
                    },  # Set minsk_siege to "yes" if chosen
                    {
                        "text":
                        "Order soldiers from the South to reinforce Misnk and ambush the encirclement.",
                        "effects": {
                            "great_war": -5,
                            "peasant_anger": -5,
                            "urbanite_anger": -5,
                            "minsk_siege": "yes"
                        },
                        "feedback":
                        "Our soldiers managed to be freed in time but the city has fallen.\n"
                        "Great War: -5%\n"
                        "Peasant Anger: -5%\n"
                        "Urbanite Anger: -5%"
                    },  # Set minsk_siege to "yes" if chosen
                    {
                        "text":
                        "Order troops from the North and conscript even more Belarusians to defend the city and ambush the encirclement.",
                        "effects": {
                            "great_war": +5,
                            "peasant_hunger": +5,
                            "tsarina_approval": +10,
                            "peasant_anger": +5,
                            "urbanite_anger": -10,
                            "minsk_siege": "saved_2"
                        },
                        "feedback": "Minsk has been saved once more!\n"
                        "Great War: +5%\n"
                        "Peasant Hunger: +5%\n"
                        "Tsarina's Approval: +10%\n"
                        "Peasant Anger: +5%\n"
                        "Urbanite Anger: -10%"
                    },
                ],
                "exclusion_condition":
                lambda: government_budget <= 0 or minsk_siege == "yes" or minsk_siege == "saved_2" or minsk_siege == "no"
            },  
            # 2nd Siege of Minsk
            {
                "event":
                "The Germans have taken siege to Kiev!",
                "options": [
                    {
                        "text": "This will not be like Minsk!",
                        "effects": {
                            "great_war": -15,
                            "tsarina_approval": -8,
                            "peasant_anger": +10,
                            "urbanite_anger": +5,
                            "kiev_siege": "yes"
                        },
                        "feedback":
                        "Kiev has fallen!\n"
                        "Great War: -15%\n"
                        "Tsarina's Approval: -8%\n"
                        "Peasant Anger: +10%\n"
                        "Urbanite Anger: +5%"
                    },  # Set kiev_siege to "yes" if chosen
                    {
                        "text":
                        "Raise the soldiers that survived Minsk, surely they will know the Germans' strategy!",
                        "effects": {
                            "great_war": +5,
                            "peasant_anger": +7,
                            "urbanite_anger": +3,
                            "tsarina_approval": +10,
                            "kiev_siege": "saved"
                        },
                        "feedback":
                        "We have saved the city, but at the cost of a number of soldiers."
                    },  # Set kiev_siege to "saved" if chosen
                    {
                        "text":
                        "Evacuate our citizens and send troops in from the North and South!",
                        "effects": {
                            "great_war": -5,
                            "peasant_hunger": -5,
                            "tsarina_approval": -5,
                            "peasant_anger": -5,
                            "urbanite_anger": -10,
                            "revolution_progress": -5,
                            "kiev_siege": "yes"
                        },
                        "feedback":
                        "The city fell after a brutal battle, but we managed to save many Ukranian lives."
                    },
                ],
                "inclusion_condition":
                lambda: kiev_siege == "no" and minsk_siege == "yes" and government_budget > 0
            },
            # Siege of Kiev (Minsk lost)
            {
                "event":
                "The Germans have taken siege to Kiev!",
                "options": [
                    {
                        "text": "Do what we did in Minsk!",
                        "effects": {
                            "great_war": -5,
                            "tsarina_approval": -5,
                            "peasant_anger": +5,
                            "urbanite_anger": +5,
                            "kiev_siege": "yes"
                        },
                        "feedback": "Kiev has fallen!\n"
                        "Great War: -5%\n"
                        "Tsarina's Approval: -5%\n"
                        "Peasant Anger: +5%\n"
                        "Urbanite Anger: +5%"
                    },  # Set kiev_siege to "yes" if chosen
                    {
                        "text":
                        "Raise the soldiers that survived Minsk, surely they will know the Germans' strategy!",
                        "effects": {
                            "great_war": +5,
                            "peasant_anger": +2,
                            "urbanite_anger": +5,
                            "tsarina_approval": +5,
                            "kiev_siege": "saved"
                        },
                        "feedback":
                        "We have saved the city, but at the cost of a number of soldiers.\n"
                        "Great War: +5%\n"
                        "Peasant Anger: +2%\n"
                        "Urbanite Anger: +5%\n"
                        "Tsarina's Approval: +5%"
                    },  # Set kiev_siege to "saved" if chosen
                    {
                        "text":
                        "Evacuate our citizens and send troops in from the North and South!",
                        "effects": {
                            "great_war": -5,
                            "peasant_hunger": -5,
                            "tsarina_approval": -5,
                            "peasant_anger": -5,
                            "urbanite_anger": -10,
                            "revolution_progress": -10,
                            "kiev_siege": "yes"
                        },
                        "feedback":
                        "The city fell after a brutal battle, but we managed to save many Ukranian lives.\n"
                        "Great War: -5%\n"
                        "Peasant Hunger: -5%\n"
                        "Tsarina's Approval: -5%\n"
                        "Peasant Anger: -5%\n"
                        "Urbanite Anger: -10%\n"
                        "Revolution Progress: -10%"
                    },
                ],
                "inclusion_condition":
                lambda: kiev_siege == "no" and minsk_siege == "saved_2" and government_budget > 0
            },
            # Siege of Kiev (Minsk won)
            {
                "event":
                f"There has been a bad harvest in {random.choice(citys)}, the peasants need food.",
                "options": [
                    {
                        "text":
                        "Why should we care for the peasants?",
                        "effects": {
                            "peasant_hunger": +10,
                            "peasant_anger": +5,
                            "tsarina_approval": +5,
                        },
                        "feedback":
                        "We have ignored the plights of the commonfolk.\n"
                        "Peasant Hunger: +10%\n"
                        "Peasant Anger: +5%\n"
                        "Tsarina's Approval: +5%"
                    },
                    {
                        "text":
                        "We should provide aid for the peasants.",
                        "effects": {
                            "peasant_hunger": -5,
                            "peasant_anger": -5,
                            "government_budget": -10
                        },
                        "feedback":
                        "The government has paid for the burdens of the peasants.\n"
                        "Peasant Hunger: -5%\n"
                        "Peasant Anger: -5%\n"
                        "Government Budget: -₽10 M"
                    },
                    {
                        "text":
                        "Tax the urbanites to pay for rural aid",
                        "effects": {
                            "peasant_hunger": -5,
                            "peasant_anger": -5,
                            "urbanite_anger": +5,
                            "government_budget": +2
                        },
                        "feedback":
                        "The urbanites bear the burden of the peasantry.\n"
                        "Peasant Hunger: -5%\n"
                        "Peasant Anger: -5%\n"
                        "Urbanite Anger: +5%\n"
                        "Government Budget: +₽2 M"
                    },
                ],
                "inclusion_condition":
                lambda: government_budget > 0
            },
            # Bad Harvest
            {
                "event":
                f"There are food shortages in {random.choice(citys)}",
                "options": [{
                    "text":
                    "Why should we care for the poor?",
                    "effects": {
                        "peasant_hunger": +10,
                        "peasant_anger": +5,
                        "urbanite_hunger": +10,
                        "urbanite_anger": +5,
                        "tsarina_approval": +5,
                    },
                    "feedback":
                    "We have ignored the plights of the poor.\n"
                    "Peasant Hunger: +10%\n"
                    "Peasant Anger: +5%\n"
                    "Urbanite Hunger: +10%\n"
                    "Urbanite Anger: +5%\n"
                    "Tsarina's Approval: +5%"
                }, {
                    "text":
                    "We should provide aid for them.",
                    "effects": {
                        "peasant_hunger": -5,
                        "peasant_anger": -5,
                        "urbanite_hunger": -5,
                        "urbanite_anger": -5,
                        "government_budget": -15
                    },
                    "feedback":
                    "The government has paid for the burdens of the poor.\n"
                    "Peasant Hunger: -5%\n"
                    "Peasant Anger: -5%\n"
                    "Urbanite Hunger: -5%\n"
                    "Urbanite Anger: -5%\n"
                    "Government Budget: -₽15 M"
                }],
                "inclusion_condition":
                lambda: government_budget > 0
            },
            # Food Shortages
            {
                "event":
                f"There was an earthquake in {random.choice(citys)}",
                "options": [
                    {
                        "text":
                        "Provide emergency relief.",
                        "effects": {
                            "peasant_hunger": -2,
                            "urbanite_hunger": -2,
                            "peasant_anger": -2,
                            "urbanite_anger": -2,
                            "government_budget": -5
                        },
                        "feedback":
                        "We have used money in our budget to provide relief for those affected by the earthquake.\n"
                        "Peasant Hunger: -2%\n"
                        "Urbanite Hunger: -2%\n"
                        "Peasant Anger: -2%\n"
                        "Urbanite Anger: -2%\n"
                        "Government Budget: -₽5 M"
                    },
                    {
                        "text":
                        "Pay them compensation but no relief.",
                        "effects": {
                            "peasant_hunger": +1,
                            "urbanite_hunger": +1,
                            "peasant_anger": -2,
                            "urbanite_anger": -2,
                            "government_budget": -2,
                        },
                        "feedback":
                        "We have compensated the victims of the earthquake.\n"
                        "Peasant Hunger: +1%\n"
                        "Urbanite Hunger: +1%\n"
                        "Peasant Anger: -2%\n"
                        "Urbanite Anger: -2%\n"
                        "Government Budget: -₽2 M"
                    },
                    {
                        "text": "We cannot afford to help them.",
                        "effects": {
                            "peasant_hunger": +2,
                            "peasant_anger": +2,
                            "urbanite_hunger": +2,
                            "urbanite_anger": +2
                        },
                        "feedback": "We have not helped the victims.\n"
                        "Peasant Hunger: +2%\n"
                        "Peasant Anger: +2%\n"
                        "Urbanite Hunger: +2%\n"
                        "Urbanite Anger: +2%"
                    },
                ],
                "inclusion_condition":
                lambda: government_budget > 0
            },
            # Earthquake
            {
                "event":
                f"There has been an economic recession in {random.choice(citys)}",
                "options": [
                    {
                        "text":
                        "Inject some funds into the economy.",
                        "effects": {
                            "government_budget": -15,
                            "urbanite_hunger": -5,
                            "urbanite_anger": -3,
                            "economic_stability": +5
                        },
                        "feedback":
                        "We have allocated funds to stimulate the economy.\n"
                        "Government Budget: -₽15 M\n"
                        "Urbanite Hunger: -5%\n"
                        "Urbanite Anger: -3%\n"
                        "Economic Stability: +5%"
                    },
                    {
                        "text":
                        "Conscript a large number of urbanites into the army to distract them",
                        "effects": {
                            "economic_stability": -5,
                            "urbanite_hunger": +12,
                            "urbanite_anger": +4,
                            "great_war": +2
                        },
                        "feedback":
                        "We give urbanites jobs in the army to fight the recession and bolster our army at the same time.\n"
                        "Economic Stability: -5%\n"
                        "Urbanite Hunger: +12%\n"
                        "Urbanite Anger: +4%\n"
                        "Great War: +2%"
                    },
                    {
                        "text":
                        "This is just how the market goes, allow it to self-correct",
                        "effects": {
                            "economic_stability": -10,
                            "urbanite_hunger": +10,
                            "urbanite_anger": +5
                        },
                        "feedback": "We let the market stabilize on its own.\n"
                        "Economic Stability: -10%\n"
                        "Urbanite Hunger: +10%\n"
                        "Urbanite Anger: +5%"
                    },
                ],
                "inclusion_condition":
                lambda: government_budget > 0
            },
            # Economic Recession
            {
                "event":
                f"Hungry people are striking in {random.choice(citys)}",
                "options": [{
                    "text":
                    "Focus on the peasantry, they make up the majority of the population.",
                    "effects": {
                        "government_budget": -20,
                        "peasant_hunger": -10,
                        "peasant_anger": -5
                    },
                    "feedback":
                    "We have allocated funds to provide emergency aid to the starving peasantry.\n"
                    "Government Budget: -₽20 M\n"
                    "Peasant Hunger: -10%\n"
                    "Peasant Anger: -5%"
                }, {
                    "text":
                    "Focus on the urbanites, they're the most important for the economy.",
                    "effects": {
                        "government_budget": -20,
                        "urbanite_hunger": -10,
                        "urbanite_anger": -5
                    },
                    "feedback":
                    "We have allocated funds to provide emergency aid for the hungry urbanites.\n"
                    "Government Budget: -₽20 M\n"
                    "Urbanite Hunger: -10%\n"
                    "Urbanite Anger: -5%"
                }, {
                    "text":
                    "Provide moderate aid to both the peasants and urbanites.",
                    "effects": {
                        "government_budget": -20,
                        "peasant_hunger": -5,
                        "peasant_anger": +1,
                        "urbanite_hunger": -5,
                        "urbanite_anger": +1
                    },
                    "feedback":
                    "We have allocated funds to provide moderate aid to both the peasantry and urbanites.\n"
                    "Government Budget: -₽20 M\n"
                    "Peasant Hunger: -5%\n"
                    "Peasant Anger: +3%\n"
                    "Urbanite Hunger: -5%\n"
                    "Urbanite Anger: +3%"
                }, {
                    "text":
                    "Pay out large amounts of social security to the poor.",
                    "effects": {
                        "government_budget": -40,
                        "peasant_hunger": -20,
                        "peasant_anger": -10,
                        "urbanite_hunger": -20,
                        "urbanite_anger": -10
                    },
                    "feedback":
                    "We have allocated funds for social security payments to alleviate hunger and anger among both groups.\n"
                    "Government Budget: -₽40 M\n"
                    "Peasant Hunger: -20%\n"
                    "Peasant Anger: -10%\n"
                    "Urbanite Hunger: -20%\n"
                    "Urbanite Anger: -10%"
                }, {
                    "text":
                    "Help neither, it will cost too much.",
                    "effects": {
                        "peasant_hunger": +5,
                        "peasant_anger": +10,
                        "urbanite_hunger": +5,
                        "urbanite_anger": +10,
                        "economic_stability": -10,
                    },
                    "feedback":
                    "We refused to spare any funds to provide aid to the poor.\n"
                    "Peasant Hunger: +5%\n"
                    "Peasant Anger: +10%\n"
                    "Urbanite Hunger: +5%\n"
                    "Urbanite Anger: +10%\n"
                    "Economic Stability: -10%"
                }],
                "inclusion_condition":
                lambda: peasant_hunger > 50 and urbanite_hunger > 50 and government_budget > 0
            },
            # Hunger Strike
            {
                "event":
                "Angry peasants and urbanites are joining Marxist and Communist groups.",
                "options": [
                    {
                        "text": "Fire on them.",
                        "effects": {
                            "peasant_anger": -10,
                            "urbanite_anger": -10,
                            "revolution_progress": -5,
                            "marxists_fired_on": "yes"
                        },
                        "feedback": "We have fired on the Marxists.\n"
                        "Peasant Anger: -10%\n"
                        "Urbanite Anger: -10%\n"
                        "Revolution Progress: -5%"
                    },
                    {
                        "text": "Ignore them. We must focus on the war.",
                        "effects": {
                            "peasant_anger": +10,
                            "urbanite_anger": +10,
                            "revolution_progress": +2
                        },
                        "feedback": "We have ignored the Marxist threat.\n"
                        "Peasant Anger: +10%\n"
                        "Urbanite Anger: +10%\n"
                        "Revolution Progress: +2%"
                    },
                    {
                        "text":
                        "Allocate funding to a propaganda campaign.",
                        "effects": {
                            "government_budget": -20,
                            "peasant_anger": -10,
                            "urbanite_anger": -10,
                            "revolution_progress": -2
                        },
                        "feedback":
                        "We have run a propaganda campaign to raise awareness of the Marxist threat.\n"
                        "Government Budget: -₽20 M\n"
                        "Peasant Anger: -10%\n"
                        "Urbanite Anger: -10%\n"
                        "Revolution Progress: -2%"
                    },
                ] if marxists_fired_on == "no" else [{
                    "text":
                    "Ignore them. We must focus on the war.",
                    "effects": {
                        "peasant_anger": +10,
                        "urbanite_anger": +10,
                        "revolution_progress": +2
                    },
                    "feedback":
                    "We have ignored the Marxist threat.\n"
                    "Peasant Anger: +10%\n"
                    "Urbanite Anger: +10%\n"
                    "Revolution Progress: +2%"
                }, {
                    "text":
                    "Allocate funding to a propaganda campaign.",
                    "effects": {
                        "government_budget": -20,
                        "peasant_anger": -10,
                        "urbanite_anger": -10,
                        "revolution_progress": -2
                    },
                    "feedback":
                    "We have run a propaganda campaign to raise awareness of the Marxist threat.\n"
                    "Government Budget: -₽20 M\n"
                    "Peasant Anger: -10%\n"
                    "Urbanite Anger: -10%\n"
                    "Revolution Progress: -2%"
                }],
                "inclusion_condition":
                lambda: (peasant_anger > 25 and urbanite_anger > 25 or marxists_fired_on == "yes" or lenin_here == "yes" or great_war< 40) and government_budget > 0
            },
            # Marxist Partisans
            {
                "event":
                f"Lenin is illegally immigrating through Germany to {random.choice(citys)}",
                "options": [{
                    "text": "Attempt to block his entrance into the country.",
                    "effects": {
                        "government_budget": -1,
                        "revolution_progress": +5,
                        "great_war": -5,
                        "peasant_anger": +5,
                        "urbanite_anger": +10,
                        "tsarina_approval": +5,
                        "tsarina_power": -10,
                        "lenin_here": "yes"
                    },
                    "feedback": "We were unable to stop him.\n"
                    "Government Budget: -₽1 M\n"
                    "Revolution Progress: +5%\n"
                    "Great War: -5%\n"
                    "Peasant Anger: +5%\n"
                    "Urbanite Anger: +10%\n"
                    "Tsarina Approval: +5%\n"
                    "Tsarina Power: -10%"
                }, {
                    "text":
                    "Grant him entry, as long as he co-operates with the government.",
                    "effects": {
                        "revolution_progress": +8,
                        "peasant_anger": +5,
                        "urbanite_anger": +10,
                        "tsarina_approval": -15,
                        "tsarina_power": -10,
                        "lenin_here": "yes"
                    },
                    "feedback":
                    "We granted him entry on the terms that he would not agitate the populus, but we suspect he will anyway.\n"
                    "Revolution Progress: +8%\n"

                    "Peasant Anger: +5%\n"
                    "Urbanite Anger: +10%\n"
                    "Tsarina Approval: -15%\n"
                    "Tsarina Power: -10%"
                }, {
                    "text":
                    "Grant extra funding to our officers to find him and divert a small number of troops to aid them.",
                    "effects": {
                        "government_budget": -10,
                        "revolution_progress": +5,
                        "peasant_anger": +10,
                        "urbanite_anger": +10,
                        "tsarina_approval": +10,
                        "tsarina_power": -5,
                        "marxists_fired_on": "yes"
                    },
                    "feedback":
                    "We have granted special funding to our secret policy to stop him from entering.\n"
                    "Government Budget: -₽10 M\n"
                    "Revolution Progress: +5%\n"
                    "Peasant Anger: +10%\n"
                    "Urbanite Anger: +10%\n"
                    "Tsarina Approval: +10%\n"
                    "Tsarina Power: -5%"
                }],
                "inclusion_condition":
                lambda: ((great_war < 25 or revolution_progress > 25 or marxists_fired_on == "yes" and revolution_progress > 10 and (peasant_anger > 25 or urbanite_anger > 25)) and lenin_here == "no") and government_budget > 0
            },
            # Lenin's Arrival
            {
                "event":
                "Looming Bankrupcy",
                "options": [{
                    "text":
                    "Levy increased tax on the peasants.",
                    "effects": {
                        "government_budget": +5,
                        "revolution_progress": +2,
                        "peasant_anger": +10,
                        "urbanite_anger": -5,
                        "economic_stability": -5
                    },
                    "feedback":
                    "We have levied extra taxes on the peasantry to increase our budget.\n"
                    "Government Budget: +₽5 M\n"
                    "Revolution Progress: +2%\n"
                    "Peasant Anger: +10%\n"
                    "Urbanite Anger: -5%\n"
                    "Economic Stability: -5%"
                }, {
                    "text":
                    "Levy increased tax on the urbanites.",
                    "effects": {
                        "government_budget": +5,
                        "revolution_progress": +2,
                        "peasant_anger": -5,
                        "urbanite_anger": +10,
                        "economic_stability": -5
                    },
                    "feedback":
                    "We have levied extra taxes on the urbanites to increase our budget.\n"
                    "Government Budget: +₽5 M\n"
                    "Revolution Progress: +2%\n"
                    "Peasant Anger: -5%\n"
                    "Urbanite Anger: +10%\n"
                    "Economic Stability: -5%"
                }, {
                    "text":
                    "Levy a large tax on both peasants and urbanites",
                    "effects": {
                        "government_budget": +15,
                        "revolution_progress": +5,
                        "peasant_anger": +10,
                        "urbanite_anger": +10,
                        "economic_stability": -10
                    },
                    "feedback":
                    "We have levied large amounts of tax across the entire lower strata.\n"
                    "Government Budget: +₽15 M\n"
                    "Revolution Progress: +5%\n"
                    "Peasant Anger: +10%\n"
                    "Urbanite Anger: +10%\n"
                    "Economic Stability: -10%"
                }],
                "inclusion_condition":
                lambda: government_budget <= 10 and government_budget > 0
            },
            # Looming Bankrupcy
            {
                "event":
                "Government Bankrupcy",
                "options": [{
                    "text":
                    "Levy a very large tax on the entire populus to pay for our debt and some.",
                    "effects": {
                        "reset_budget": "yes",
                        "revolution_progress": +10,
                        "peasant_anger": +20,
                        "urbanite_anger": +20,
                        "economic_stability": -10
                    },
                    "feedback":
                    "We have been forced to levy taxes to pay off our debt.\n"
                    "Government Budget: ₽25 M\n"
                    "Revolution Progress: +10%\n"
                    "Peasant Anger: +20%\n"
                    "Urbanite Anger: +20%\n"
                    "Economic Stability: -10%"
                }],
                "inclusion_condition":
                lambda: government_budget <= 0 and economic_stability > 0
            },
            # Government Bankrupcy
            {
                "event":
                "The economy is in freefall due to poor management.",
                "options": [{
                    "text": "Oh no...",
                    "effects": {
                        "government_budget": -10,
                        "revolution_progress": +5,
                        "peasant_anger": +10,
                        "urbanite_anger": +10,
                        "economic_stability": -10,
                        "tsarina_approval": -4
                    },
                    "feedback": "We failed to respond...\n"
                    "Government Budget: -₽10 M\n"
                    "Revolution Progress: +5%\n"
                    "Peasant Anger: +10%\n"
                    "Urbanite Anger: +10%\n"
                    "Economic Stability: -10%\n"
                    "Tsarina Approval: -4%"
                }, {
                    "text":
                    "We have to try something! You have free reign to the budget, just do something!",
                    "effects": {
                        "government_budget": -50,
                        "revolution_progress": +2,
                        "peasant_anger": +5,
                        "urbanite_anger": +5,
                        "economic_stability": +8
                    },
                    "feedback": "Hopefully this will work...\n"
                    "Government Budget: -₽50 M\n"
                    "Revolution Progress: +2%\n"
                    "Peasant Anger: +5%\n"
                    "Urbanite Anger: +5%\n"
                    "Economic Stability: +8%"
                }],
                "inclusion_condition":
                lambda: economic_stability <= 25
            },
            # Economy in Freefall
            {
                "event":
                "The economy has crashed!",
                "options": [{
                    "text": "Fix it now!",
                    "effects": {
                        "government_budget": -25,
                        "revolution_progress": +10,
                        "peasant_anger": +15,
                        "urbanite_anger": +15,
                        "economic_stability": +15,
                        "tsarina_approval": -5
                    },
                    "feedback": "This better work...\n"
                    "Government Budget: -₽25 M\n"
                    "Revolution Progress: +10%\n"
                    "Peasant Anger: +15%\n"
                    "Urbanite Anger: +15%\n"
                    "Economic Stability: +15%\n"
                    "Tsarina Approval: -5%"
                }],
                "inclusion_condition":
                lambda: economic_stability <= 0
            },
            # Economic Crash
            {
                "event":
                "Poor management of the national budget and economy has led to the Ruble crashing in value internationally!",
                "options": [{
                    "text":
                    "Confiscate people's wealth to fix the national budget, we need money if we want to solve this!",
                    "effects": {
                        "revolution_progress": +5,
                        "peasant_anger": +25,
                        "urbanite_anger": +25,
                        "reset_economy": "yes",
                    },
                    "feedback":
                    "The economy remains unstable, but at least we have some funds to deal with it now.\n"
                    "Government Budget: ₽40 M\n"
                    "Revolution Progress: +5%\n"
                    "Peasant Anger: +25%\n"
                    "Urbanite Anger: +25%\n"
                    "Economic Stability: 25%"
                }, {
                    "text":
                    "We need to peg our economy to something. How about the price of gold?",
                    "effects": {
                        "revolution_progress": +2,
                        "peasant_anger": +15,
                        "urbanite_anger": +15,
                        "reset_economy2": "yes"
                    },
                    "feedback":
                    "The economy has been pegged to gold, if this doesn't work then nothing will...\n"
                    "Government Budget: ₽10 M\n"
                    "Revolution Progress: +2%\n"
                    "Peasant Anger: +15%\n"
                    "Urbanite Anger: +15%\n"
                    "Economic Stability: 30%"
                }],
                "inclusion_condition":
                lambda: economic_stability <= 0 and government_budget <= 0
            },
            # Currency Crash
            {
                "event":
                "It is time for the government to collect taxes",
                "options": [{
                    "text":
                    "Collect the money.",
                    "effects": {
                        "government_budget": +1,
                        "peasant_anger": +1,
                        "urbanite_anger": +1
                    },
                    "feedback":
                    "A respite from the chaos.\n"
                    "Government Budget: +₽1 M\n"
                    "Peasant Anger: +1%\n"
                    "Urbanite Anger: +1%"
                }, {
                    "text":
                    "We need to increase tax this quarter.",
                    "effects": {
                        "government_budget": +3,
                        "peasant_anger": +3,
                        "urbanite_anger": +3
                    },
                    "feedback":
                    "The people won't be happy.\n"
                    "Government Budget: +₽3 M\n"
                    "Peasant Anger: +3%\n"
                    "Urbanite Anger: +3%"
                }],
                "inclusion_condition":
                lambda: economic_stability > 0
            },
            # Tax Time
            {
                "event":
                "There is nothing to report on, what shall we focus on?",
                "options": [{
                    "text":
                    "The economy.",
                    "effects": {
                        "government_budget": -2,
                        "economic_stability": +5,
                        "tsarina_approval": +1
                    },
                    "feedback":
                    "We have spent 2 million rubles to boost the economy.\n"
                    "Government Budget: -₽2 M\n"
                    "Economic Stability: +5%\n"
                    "Tsarina Approval: +1%"
                }, {
                    "text":
                    "The people.",
                    "effects": {
                        "government_budget": -2,
                        "peasant_hunger": -5,
                        "urbanite_hunger": -5,
                        "peasant_anger": -5,
                        "urbanite_anger": -5,
                        "tsarina_approval": -1
                    },
                    "feedback":
                    "We have spent 2 million rubles to help the people.\n"
                    "Government Budget: -₽2 M\n"
                    "Peasant Hunger: -5%\n"
                    "Urbanite Hunger: -5%\n"
                    "Peasant Anger: -5%\n"
                    "Urbanite Anger: -5%\n"
                    "Tsarina Approval: -1%"
                }, {
                    "text":
                    "Throw a lavish party for the aristocracy to win the Tsarina's favour.",
                    "effects": {
                        "government_budget": -2,
                        "peasant_anger": +1,
                        "urbanite_anger": +1,
                        "tsarina_approval": +3
                    },
                    "feedback":
                    "We have thrown a lavish party celebrating the royal family.\n"
                    "Government Budget: -₽2 M\n"
                    "Peasant Anger: +1%\n"
                    "Urbanite Anger: +1%\n"
                    "Tsarina Approval: +3%"
                    }, {
                        "text":
                        "Focus on budget austerity.",
                        "effects": {
                            "government_budget": +5
                        },
                    "feedback":
                    "We have saved our money for another day.\n"
                    "Government Budget: +₽5 M"
                }],
                "inclusion_condition":
                lambda: government_budget > 0
            },
            # No Event
        ]

        # Choose a random event different from the previous ones
        available_events = [
            e for e in random_events
            if e != previous_event and (e.get("exclusion_condition") is None
                                        or not e["exclusion_condition"]())
        ]
        if available_events:
            event = random.choice(available_events)

            # Check inclusion condition
            if "inclusion_condition" in event and not event[
                    "inclusion_condition"]():
                continue  # Skip this event if inclusion condition is not met

            # give options
            choice = choice_menu(event)  # Pass the entire event dictionary
            feedback = event["options"][choice - 1]["feedback"]
            print(feedback)
            time.sleep(2)  # Add a delay after displaying the feedback

            apply_effects(event["options"][choice - 1]["effects"])

            # add passive changes
            passive_changes()

            # check for incorrect values (shouldn't go > 100% or < 0%)
            if economic_stability > 100:
                economic_stability = 100
            if economic_stability < 0:
                economic_stability = 0
            if peasant_hunger > 100:
                peasant_hunger = 100
            if peasant_hunger < 0:
                peasant_hunger = 0
            if urbanite_hunger > 100:
                urbanite_hunger = 100
            if urbanite_hunger < 0:
                urbanite_hunger = 0
            if peasant_anger > 100:
                peasant_anger = 100
            if peasant_anger < 0:
                peasant_anger = 0
            if urbanite_anger > 100:
                urbanite_anger = 100
            if urbanite_anger < 0:
                urbanite_anger = 0
            if tsarina_approval > 100:
                tsarina_approval = 100
            if tsarina_approval < 0:
                tsarina_approval = 0
            if reset_budget == "yes":
                government_budget = 25
                reset_budget = "no"
            if reset_economy == "yes":
                economic_stability = 25
                government_budget = 40
                reset_economy = "no"
            if reset_economy2 == "yes":
                economic_stability = 30
                government_budget = 10
                reset_economy2 = "no"

            # display status after applying effects
            display_status()
            time.sleep(3)

            # Set the current event as the previous event for the next iteration
            previous_event = event
        else:
            print("There are no available events.")
            break  # Exit the loop if there are no available events

        # Ending Conditions
        if revolution_progress >= 100:
            print("The Marxists have overthrown the Tsarina!")
            time.sleep(2)
            print("You attempted to escape from the revolutionaries...")
            time.sleep(2)
            print("They caught you!")
            time.sleep(1)
            print("They poisoned your wine!")
            time.sleep(1)
            drink = input("Do you drink it? (y/n) ")
            time.sleep(1)
            print("You survived!")
            time.sleep(2)
            print("They shot you. Game over.")
            time.sleep(3)
            break
            # Marxist Revolution
        if tsarina_approval <= 0 and tsarina_power >= 90:
            print("You have enraged the Tsarina with your poor decisions")
            time.sleep(2)
            print("The Tsarina has grown powerful enough to force your resignation")
            time.sleep(1)
            print("You will be deported to Sweden. Game over.")
            time.sleep(3)
            break
            # Forced Resignation
        if peasant_hunger <= 10 and urbanite_hunger <= 10 and peasant_hunger <= 0 and urbanite_hunger <= 0 and revolution_progress <= 0 and great_war == 100:
            print("You have managed to stabilise the Empire by winning the Great War and managing the radicalism in the lower classes")
            time.sleep(2)
            print("The Tsar has been returned to power and made you his Second in Command")
            time.sleep(2)
            print("Well done, Rasputin...")
            time.sleep(3)
            break
            # Stabilised Empire
        if tsarina_approval <= 20 and tsarina_power <= 10 and revolution_progress >= 60 and revolution_progress <= 80 and lenin_here == "no":
            print("You have hijacked the Marxist Revolution and managed to overthrow the Tsarina")
            time.sleep(2)
            print("The revolution has succeeded!")
            time.sleep(1)
            print("The Tsar and the Tsarina have been deported")
            time.sleep(2)
            print("Well done, Rasputin...")
            time.sleep(3)
            break
            # Hijacked Revolution

if __name__ == "__main__":
    main()