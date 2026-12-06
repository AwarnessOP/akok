from hero import Hero


class Warrior(Hero):
    def __init__(self, name: str, hp: int, attack: int, armor: int):
        super().__init__(name, hp, attack)
        self.armor = armor

        def __str__(self):
            return f"(воин,{self.name},({self.hp}hp,броня{self.armor}))"


class Mage(Hero):
    def __init__(self, name: str, hp: int, attack: int, mana: int):
        super().__init__(name, hp, attack)
        self.mana = mana

    def hit(self, target):
        damage = self.attack * 2
        target.hp -= damage
        print(f"🔮 {self.name} {target.name}-ға {damage} сиқыр жібереді")


class Archer(Hero):
    def hit(self, target):
        damage = self.attack + 5
        target.hp -= damage
        print(f"{self.name}стреляет из лука на{damage}урона")
        print(f"{target.name}:{target.hp}хп осталось\n")

    def __str__(self):
        return f"({self.name}(лучник,{self.hp}hp))"


if __name__ == "__main__":
    warrior = Warrior("aibol", 120, 18, armor=10)
    mage = Mage("awarness", 80, 25, mana=50)
    archer = Archer("ablababla", 90, 22)

    print(warrior)
    print(mage)
    print(archer)

party = [warrior, mage, archer]

for h in party:
    if isinstance(h, Mage):
        print(f"{h.name} — сиқыршы, манасы {h.mana}")
    elif isinstance(h, Warrior):
        print(f"{h.name} — жауынгер, сауыты {h.armor}")
    else:
        print(f"{h.name} — жай батыр")

if __name__ == "__main__":
    aibol = Hero("aibol", 100, 15)
    awarness = Hero("awarness", 9999, 9999)
    ablababla = Hero("ablababla", 999, 999)

    round_num = 1
    while aibol.hp > 0 and awarness.hp > 0 and ablababla.hp > 0:
        print(f"--- {round_num}-раунд ---")
        aibol.hit(awarness and ablababla)
        if awarness.hp <= 0 or ablababla.hp <= 0:
            break
        awarness.hit(aibol and ablababla)
        if aibol.hp <= 0 or ablababla.hp <= 0:
            break
        ablababla.hit(aibol and awarness)
        if aibol.hp <= 0 or awarness.hp <= 0:
            break
        round_num += 1
    winner = aibol.name if aibol.hp > 0 else (
        awarness.name if awarness.hp > 0 else ablababla.name)
    print(f"🏆 {winner} жеңді!")
