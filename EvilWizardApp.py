import random

# Base Character class
class Character:
    def __init__(self, name, health, attack_power):
        self.name = name
        self.health = health
        self.attack_power = attack_power
        self.max_health = health  # Store the original health for maximum limit
        self.evade_next = False # For Archer ability
        self.shielded = False # For Paladin ability
        self.parry_next = False # For Warrior ability
        self.arcane_shield_next = False # For Mage ability       
        self.offensive_cooldown = 0 # Adding a Cooldown period to avoid special attack spamming
        self.defensive_cooldown = 0 # Adding a Cooldown period to avoid defense spamming

    def attack(self, opponent):
        damage = random.randint(int(self.attack_power * 0.8), int(self.attack_power * 1.2))  # randomize damage
        # Handle evade
        if getattr(opponent, "evade_next", False):
            print(f"{opponent.name} evades the attack!")
            opponent.evade_next = False
            return
        # Handle shield
        if getattr(opponent, "shielded", False):
            print(f"{opponent.name}'s Divine Shield blocks the attack!")
            opponent.shielded = False
            return

        opponent.health -= damage
        print(f"{self.name} attacks {opponent.name} for {damage} damage!")
        if opponent.health <= 0:
            print(f"{opponent.name} has been defeated!")

    def heal(self):
        heal_amount = random.randint(15, 25)
        self.health = min(self.max_health, self.health + heal_amount)
        print(f"{self.name} heals for {heal_amount}. Health is now {self.health}/{self.max_health}")

    def display_stats(self):
        print(f"""{self.name}'s Stats - Health: {self.health}/{self.max_health}, Attack Power: {self.attack_power}
              Offensive Special Cooldown: {self.offensive_cooldown}
              Defensive Special Cooldown: {self.defensive_cooldown}
              ^^^ Below 1 means it's ready ^^^""")


# Warrior class (inherits from Character)
class Warrior(Character):
    def __init__(self, name):
        super().__init__(name, health=140, attack_power=25)

    def power_attack(self, opponent):
        if self.offensive_cooldown <= 0:
            damage = self.attack_power * 2
            opponent.health -= damage
            print(f"{self.name} uses Power Attack on {opponent.name} for {damage} damage!")
            self.offensive_cooldown = 2
            return True
        else:
            print("Power Attack isn't ready yet!")
            return False
            
    def parry(self):
        if self.defensive_cooldown <= 0:
            self.parry_next = True
            print(f"{self.name} prepares to parry the next attack!")
            self.defensive_cooldown = 2
            return True
        else:
            print("Parry isn't ready yet.")
            return False


# Mage class (inherits from Character)
class Mage(Character):
    def __init__(self, name):
        super().__init__(name, health=100, attack_power=35)

    def fireball(self, opponent):
        if self.offensive_cooldown <= 0:
            damage = random.randint(50, 60)
            opponent.health -= damage
            print(f"{self.name} casts a fireball at {opponent.name} for {damage} damage!")
            self.offensive_cooldown = 2
            return True
        else:
            print("Fireball isn't ready yet.")
            return False

    def arcane_shield(self):
        if self.defensive_cooldown <= 0:
            self.arcane_shielded = True
            print(f"{self.name} shields with arcane magic!")
            self.defensive_cooldown = 2
            return True
        else:
            print("Arcane Shield isn't ready yet.")
            return False
        
# Archer class
class Archer(Character):
    def __init__(self, name):
        super().__init__(name, health=120, attack_power=20)

    def quick_shot(self, opponent):
        total_damage = 0
        for _ in range(2):  # shoot twice
            damage = random.randint(int(self.attack_power * 0.7), int(self.attack_power * 1.3))
            opponent.health -= damage
            total_damage += damage
        print(f"{self.name} uses Quick Shot on {opponent.name} for {total_damage} total damage!")
        return True

    def evade(self):
        self.evade_next = True
        print(f"{self.name} prepares to evade the next attack!")
        return True


# Paladin class
class Paladin(Character):
    def __init__(self, name):
        super().__init__(name, health=160, attack_power=20)

    def holy_strike(self, opponent):
        if self.offensive_cooldown <= 0:
            damage = self.attack_power + random.randint(15, 20)
            opponent.health -= damage
            self.heal()
            print(f"{self.name} smites {opponent.name} with a Holy Strike for {damage} damage!")
            self.offensive_cooldown = 2
            return True
        else:
            print("Holy Strike isn't ready.")
            return False

    def divine_shield(self):
        if self.defensive_cooldown <= 0:
            self.shielded = True
            self.defensive_cooldown = 2
            print(f"{self.name} is protected by a Divine Shield and will block the next attack!")
            return True
        else:
            print(f"Divine Shield isn't ready yet.")
            return False


# EvilWizard class (inherits from Character)
class EvilWizard(Character):
    def __init__(self, name):
        super().__init__(name, health=150, attack_power=15)
        self.turn_counter = 0

    def regenerate(self):
        self.health += 5
        if self.health > self.max_health:
            self.health = self.max_health
        print(f"{self.name} regenerates 5 health! Current health: {self.health}")

    def special_attack(self, opponent):
        damage = random.randint(30, 45)
        opponent.health -= damage
        print(f"{self.name} unleashes a Dark Blast on {opponent.name} for {damage} damage!")


# Function to create player character
def create_character():
    print("Choose your character class:")
    print("1. Warrior")
    print("2. Mage")
    print("3. Archer")
    print("4. Paladin")

    class_choice = input("Enter the number of your class choice: ")
    name = input("Enter your character's name: ")

    if class_choice == '1':
        return Warrior(name)        
    elif class_choice == '2':
        return Mage(name)
    elif class_choice == '3':
        return Archer(name)
    elif class_choice == '4':
        return Paladin(name)
    else:
        print("Invalid choice. Defaulting to Warrior.")
        return Warrior(name)
    


# Battle system
def battle(player, wizard):
    while wizard.health > 0 and player.health > 0:
        print("\n--- Your Turn ---")
        print("1. Attack")
        print("2. Use Special Ability")
        print("3. Heal")
        print("4. View Stats")

        choice = input("Choose an action: ")

        if choice == '1':
            player.attack(wizard)
        elif choice == '2':
            success = False
            if isinstance(player, Warrior):
                sub_choice = input("Choose ability: (1) Power Attack (2) Parry: ")
                if sub_choice == '1':
                    success = player.power_attack(wizard)
                elif sub_choice == '2':
                    success = player.parry()
            elif isinstance(player, Mage):
                sub_choice = input("Choose ability: (1) Fireball (2) Arcane Shield:")
                if sub_choice == '1':
                    success = player.fireball(wizard)
                elif sub_choice == '2':
                    success = player.arcane_shield()
            elif isinstance(player, Archer):
                sub_choice = input("Choose ability: (1) Quick Shot (2) Evade: ")
                if sub_choice == '1':
                    success = player.quick_shot(wizard)
                else:
                    success = player.evade()
            elif isinstance(player, Paladin):
                sub_choice = input("Choose ability: (1) Holy Strike (2) Divine Shield: ")
                if sub_choice == '1':
                    success = player.holy_strike(wizard)
                else:
                    success = player.divine_shield()
            
            if not success:
                continue  # retry same turn if cooldown blocked ability
        elif choice == '3':
            player.heal()
        elif choice == '4':
            player.display_stats()
            continue
        else:
            print("Invalid choice, try again.")
            continue

        # Evil Wizard's turn
        if wizard.health > 0:
            wizard.turn_counter += 1
            player.offensive_cooldown -= 1
            player.defensive_cooldown -= 1
            if wizard.turn_counter % 3 == 0:
                if player.evade_next or player.shielded:
                    print(f"{wizard.name} casted a Dark Blast but {player.name} was successful!")
                    player.evade_next = False
                    player.shielded = False
                    player.arcane_shield = False
                    player.parry_next = False
                else:
                    wizard.special_attack(player)
            else:    
                if player.evade_next or player.shielded:
                    print(f"{wizard.name} misses!")
                    player.evade_next = False
                    player.shielded = False
                    player.arcane_shield = False
                    player.parry_next = False
                else:
                    wizard.regenerate()
                    wizard.attack(player)

        if player.health <= 0:
            print(f"{player.name} has been defeated!")
            break

    if wizard.health <= 0:
        print(f"{wizard.name} has been defeated by {player.name}!")


# Main game
def main():
    player = create_character()
    wizard = EvilWizard("The Dark Wizard")
    battle(player, wizard)

if __name__ == "__main__":
    main()