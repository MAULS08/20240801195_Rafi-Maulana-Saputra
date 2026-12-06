
class NPC:
    def __init__(self):
        # Status awal NPC
        self.health = 100
        self.hunger = 20
        self.stamina = 100
        self.resources = 50
        self.enemy_distance = 80
        self.threat_level = 20

        # Status perilaku NPC
        self.current_state = "Exploring"
        self.selected_algorithm = "None"
        self.current_action = "None"

    def display_status(self):
        print("\n========== NPC STATUS ==========")
        print(f"Health          : {self.health}%")
        print(f"Hunger          : {self.hunger}%")
        print(f"Stamina         : {self.stamina}%")
        print(f"Resources       : {self.resources}")
        print(f"Enemy Distance  : {self.enemy_distance}")
        print(f"Threat Level    : {self.threat_level}%")
        print(f"Current State   : {self.current_state}")
        print(f"Algorithm       : {self.selected_algorithm}")
        print(f"Current Action  : {self.current_action}")
        print("================================")

    def update_status(self, health=0, hunger=0,
                      stamina=0, resources=0,
                      enemy_distance=0, threat_level=0):

        self.health = max(0, min(100, self.health + health))
        self.hunger = max(0, min(100, self.hunger + hunger))
        self.stamina = max(0, min(100, self.stamina + stamina))
        self.resources = max(0, self.resources + resources)
        self.enemy_distance = max(0, self.enemy_distance + enemy_distance)
        self.threat_level = max(0, min(100, self.threat_level + threat_level))
