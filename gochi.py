class Tamagochi (
    def __init__(self, namn):
        self.name = namn
        self.health = 100
        self.happiness = 30
        self.hunger = 50
        self.weight = 10
        self.mess = 0
        self.age = 0
        self.is_sick = False
        self.is_naughty = False

    def visa_status(self):
        print("\n" + "="*30)
        if self.health < 30:
            print("  ( x_x )  <-- Sjuk/Döende")
        elif self.happiness > 70:
            print("  ( ^_^ )  <-- Lycklig!")
        else:
            print("  ( o_o )")
        
        print(f"STATUS FÖR {self.namn.upper()}:")
        print(f"Ålder: {self.age} | Hälsa: {self.health} | Glädje: {self.happiness}")
        print(f"Hunger: {self.hunger} | Vikt: {self.weight} | Smuts: {self.mess}")
        if self.is_sick: print("!!! STATUS: SJUK !!!")
        if self.is_naughty: print(f"!!! {self.namn} är busig! !!!")
        print("-" * 30)
    
    def tid_passerar(self):
        self.age += 1
        self.hunger += 10
        self.happiness -= 5
        if random.random() < 0.2:
            self.is_naughty = True
        
        if self.hunger > 80:
            self.health -= 10
        if self.mess > 3 or self.weight > 20:
            self.is_sick = True
        if self.is_sick:
            self.health -= 20
        
    def mata(self, typ):
        if self.is_naughty:
            print(f"{self.namn} vägrar äta och kastar maten på dig!")
            return
        
        if typ == "meal":
            self.hunger = max(0, self.hunger - 30) # så att hunger inte blir negativ
            self.weight += 2
            self.mess += 1
            print("Mums! En rejäl måltid.")
        elif typ == "snack":
            self.happiness = min(100, self.happiness + 20) # så att happiness inte går över 100
            self.weight += 3
            print("Gott! Sockerchock!")
    
    def spela(self):
        print("Gissa talet (1 eller 2)")
        val = int(input("Din gissning: "))
        if val == random.randint(1, 2):
            print(print("Du vann! ( ^_^ )")
            self.happiness = min(100, self.happiness + 20) # just in case det stannar under 100
            self.weight = max(5, self.weight - 2) # just in case det inte går över 5
        else:
            print("Du förlorade ( o_o )")
    
    def medicin(self):
        if self.is_sick:
            self.is_sick = False
            self.health = min(100, self.health + 30)
            print("Medicin serverad. Djuret mår bättre!")
        else:
            print("Slöseri med medicin >:C ")
)

namn_val = input("Vad ska ditt djur heta? ")
pet = Tamagotchi(namn_val)

