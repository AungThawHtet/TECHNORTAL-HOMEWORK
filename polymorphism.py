class Animal:
    def __init__(self, name):
        self.name = name

    def make_sound(self):
        pass


class Lion(Animal):
    def make_sound(self):
        print(f"{self.name} (Lion) says: Roar! Roar!")


class Elephant(Animal):
    def make_sound(self):
        print(f"{self.name} (Elephant) says: Trumpet! Trumpet!")


class Bird(Animal):
    def make_sound(self):
        print(f"{self.name} (Bird) says: Chirp! Chirp!")


class Snake(Animal):
    def make_sound(self):
        print(f"{self.name} (Snake) says: Hiss! Hiss!")


def trigger_sound(animal):
    animal.make_sound()


if __name__ == "__main__":
    print("--- Zoo System ---")

    lion = Lion("Simba")
    elephant = Elephant("Mo Mo")
    bird = Bird("Tweety")
    snake = Snake("Naga")

    trigger_sound(lion)
    trigger_sound(elephant)
    trigger_sound(bird)
    trigger_sound(snake)
