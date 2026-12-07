class GameCharacter:
    def __init__(self, name, max_hp=100, max_stamina=50):
        self.__name = name
        self.__max_hp = max_hp
        self.__hp = max_hp
        self.__max_stamina = max_stamina
        self.__stamina = max_stamina
        self.__is_alive = True

    @property
    def name(self):
        return self.__name

    @property
    def hp(self):
        return self.__hp

    @property
    def stamina(self):
        return self.__stamina

    @property
    def is_alive(self):
        return self.__is_alive

    def take_damage(self, damage):
        if not self.__is_alive:
            print(f"{self.__name} is already defeated!")
            return

        if damage <= 0:
            print("Invalid damage amount.")
            return

        self.__hp -= damage
        if self.__hp <= 0:
            self.__hp = 0
            self.__is_alive = False
            print(f"{self.__name} took {damage} damage and has been defeated!")
        else:
            print(
                f"{self.__name} took {damage} damage. Remaining HP: {self.__hp}/{self.__max_hp}")

    def heal(self, amount):
        if not self.__is_alive:
            print(f"Cannot heal {self.__name} because they are defeated.")
            return

        if amount <= 0:
            print("Invalid heal amount.")
            return

        self.__hp += amount
        if self.__hp > self.__max_hp:
            self.__hp = self.__max_hp
        print(
            f"{self.__name} healed for {amount}. Current HP: {self.__hp}/{self.__max_hp}")

    def use_skill(self, skill_name, stamina_cost):
        if not self.__is_alive:
            print(f"{self.__name} cannot attack while defeated.")
            return

        if stamina_cost <= 0:
            print("Invalid stamina cost.")
            return

        if self.__stamina < stamina_cost:
            print(
                f"Not enough stamina to use {skill_name}! (Current: {self.__stamina}/{self.__max_stamina})")
        else:
            self.__stamina -= stamina_cost
            print(
                f"{self.__name} used '{skill_name}'! Remaining Stamina: {self.__stamina}/{self.__max_stamina}")

    def rest(self, amount):
        if not self.__is_alive:
            print(f"{self.__name} cannot rest while defeated.")
            return

        if amount <= 0:
            print("Invalid rest amount.")
            return

        self.__stamina += amount
        if self.__stamina > self.__max_stamina:
            self.__stamina = self.__max_stamina
        print(
            f"{self.__name} rested. Current Stamina: {self.__stamina}/{self.__max_stamina}")

    def show_status(self):
        status = "Alive" if self.__is_alive else "Defeated"
        print(f"\n--- {self.__name} ({status}) ---")
        print(f"HP      : {self.__hp} / {self.__max_hp}")
        print(f"Stamina : {self.__stamina} / {self.__max_stamina}")
        print("------------------------")


if __name__ == "__main__":
    hero = GameCharacter("Arthur", max_hp=100, max_stamina=50)
    hero.show_status()

    hero.use_skill("Power Slash", 30)
    hero.use_skill("Ultimate Strike", 30)

    hero.take_damage(40)
    hero.heal(60)
    hero.__hp = 9999
    hero.show_status()
    hero.take_damage(150)
    hero.heal(50)
