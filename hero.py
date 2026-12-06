class Hero:
    def __init__(self, name: str, hp: int, attack: int):
        self.name = name        
        self.hp = hp           
        self.attack = attack    

    def hit(self, target):
        target.hp -= self.attack
        print(f"⚔️ {self.name} {target.name} ұрды — {target.hp} HP қалды")

    def __str__(self):
        return f"🛡 {self.name} | ❤️ {self.hp} HP | 🗡 {self.attack}"


if __name__ == "__main__":
    arman = Hero("Арман", 100, 15)
    ork   = Hero("Орк", 75, 11)

    round_num = 1
    while arman.hp > 0 and ork.hp > 0:
        print(f"--- {round_num}-раунд ---")
        arman.hit(ork)
        if ork.hp <= 0:
            break
        ork.hit(arman)
        round_num += 1

    winner = arman.name if arman.hp > 0 else ork.name
    print(f"🏆 {winner} жеңді!")