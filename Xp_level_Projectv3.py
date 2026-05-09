#First project: Project XP leveling System version 3.0
#Version 3.0 has its own notes for it specifically
#V3 will have small increments updates v3.1, v3.2 etc.
player_level = 1
player_xp = 0
xp_per_level = 100
#changed max_hp --> player_max_hp
player_max_hp = player_level * 25
player_hp = player_max_hp
resting = False

def calculate_total_xp(level, xp):
    total_xp = level + xp
    return total_xp

def gain_xp(amount):
    global player_xp, player_level, player_max_hp
    player_xp += amount

    print(f"You gained {amount} XP!")

    while player_xp >= xp_per_level:
        player_xp -= xp_per_level
        player_level += 1
        player_max_hp = player_level * 25
        print(f"Congratulations! You leveled up! You are now level {player_level}!")

#got rid of print current xp line here since it's not needed and is just extra fluff
    return player_xp, player_level, player_max_hp


def show_stats():
    print(f"Level: {player_level}")
    print(f"XP: {player_xp}")
    print(f"XP needed for the next level up: {xp_to_next_level()}")


def xp_to_next_level():
    xp_required = xp_per_level - player_xp
    return  xp_required

def calculate_damage():
    base_damage = 20
    crit_chance = base_damage * 0.2
    total_damage_dealt = (base_damage + crit_chance) * (player_level + 1)
    return total_damage_dealt

#V3.0 adds another function on getting the player's power lvl to see how strong they really are at each battle
def get_player_power():
    return player_level * 25

#V3.0 adds a simple combat advantage logic inside our damage calc function
#Logic has 3 possible outcomes, advantage, disadvantage or evenly matched which = stalemate
#Might change the return statements into print() ones later for cleaner flow
def power_vs_defense(player_power, enemy_defense):

    if player_power > enemy_defense:
        return f"Your power overwhelms the enemy's defense!"
    elif player_power < enemy_defense:
        return  (f"The enemy's defense is far to strong currently for you to break through. "
                 f"Retreat and come back stronger")
    elif player_power == enemy_defense:
        return f"Your power and the enemy's defense are equal, leaving you both in a stalemate."
    return player_power, enemy_defense


def format_damage(damage):
    return f"{damage:_}"

def heal():
    global player_hp, player_max_hp
    if resting:
        if player_hp == player_max_hp:
            print(f"You are already at full health time. Head out to battle!")
            return player_max_hp
        else:
            print(f"You need to recover some health!")
            healing = 20
            new_hp = player_hp + healing
            print(f"After resting for 5 seconds you recovered {healing} hp.")

            if new_hp > player_max_hp:
                new_hp = player_max_hp
            player_hp = new_hp
            print(f"You now have {player_hp} hp and are ready to fight again!")
            return new_hp

    if player_hp == player_max_hp:
        print(f"You are already at full health. Time to fight!")
        return player_hp
    else:
        print(f"You heal as you make your way between battles.")
        healing = 20
        new_hp = player_hp + healing
        print(f"You make your way to a safe area for a little bit to recover some hp.")
        print(f"After 5 seconds you recovered {healing} hp.")

        if new_hp > player_max_hp:
            new_hp = player_max_hp

        player_hp = new_hp
        print(f"You now have {player_hp} hp and are ready to get back into battle!")
        return player_hp

#V3.0 Updated battle simulator with giving each boss their own HP and Defense Bars for static battles
#V3.0 also uses the 2 news functions made above to see if the player is stronger, weaker or equal to the boss
#V3.0 also has small quality life changes, getting rid of lines of code that aren't needed so it flows better
#v3.0 Also has grammar fixes and added fluff for the battles to seem more interactive and fun
#Damage taken will be added later to show how much the player has taken and the healing will reflect that
#Healing function now is to show how healing would work for this engine in particular
def simulate_battle1():
    minotaur_hp = 45
    minotaur_defense = 20
    player_power = get_player_power()
    out_come = power_vs_defense(player_power, minotaur_defense)
    print("The Minotaur is here!")
    print(f"""The beast has {minotaur_hp} hp and a defense stat of {minotaur_defense}. 
Your current power level of {player_power} is enough to defeat him! """)
    print(f"{out_come} You strike multiple times with all your might!")
    damage = calculate_damage()
    pretty_damage = format_damage(int(damage))
    print(f"You dealt {pretty_damage} damage, thus killing the beast!")
    xp_reward = (player_level *12) * 5 + 20
    return xp_reward

def simulate_battle2():
    hydra_hp = 47
    hydra_defense = 24
    player_power = get_player_power()
    out_come = power_vs_defense(player_power, hydra_defense)
    print("The ugly Hydra makes an attempt to bite you!")
    print(f"""The multi-headed monster has {hydra_hp} hp and {hydra_defense} defense. 
Your power level of {player_power} is just enough to defeat it! """)
    if player_level <= 1:
        print(f"{out_come}")
        print("You dodge an attack and counter by crushing the hydra with a heavy boulder!")
    else:
        print(f"The Hydra bites your head and you are now dead!")
        print(f"You gained no xp since you died. Cme back STRONGER!")
        return 0

    damage = calculate_damage()
    pretty_damage = format_damage(int(damage))
    print(f"You dealt {pretty_damage} damage to the multi-headed monster!")
    xp_reward = (player_level *12) * 10 + 20
    return xp_reward

def simulate_battle3():
    zeus_hp = 250
    zeus_defense = 150
    player_power = get_player_power()
    out_come = power_vs_defense(player_power, zeus_defense)
    print("The mighty Zeus has appeared!")
    print(f"Zeus has {zeus_hp} hp and {zeus_defense} defense. Your power level of {player_power} is mere mockery to this god. ")
    if player_level < 4:
        print(f"{out_come}")
        print(f"Running away has granted you 0 xp.")
        return 0

    print("You attack Zeus with all of your might!")
    damage = calculate_damage()
    pretty_damage = format_damage(int(damage))
    print(f"You struck {pretty_damage} damage to the mighty God!")
    print("You have defeated the strongest Olympian!")
    xp_reward = (player_level *12) * 15 + 20
    print(f"Defeating Zeus gave you {xp_reward} xp.")
    return xp_reward

#got rid of the healing part here because we are at full hp so over healing does nothing
#Add each power lvl for each battle and the enemy's defense lvl
gain_xp(simulate_battle1())
show_stats()

print(f"Hp after healing: {player_hp}")
gain_xp(simulate_battle2())
show_stats()
player_hp = heal()

print(f"Hp after healing: {player_hp}")
gain_xp(simulate_battle3())
show_stats()
player_hp = heal()