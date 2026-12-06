
# ==========================================
# FUZZY LOGIC - SURVIVAL GAME AI
# ==========================================


# Membership Function: Left Shoulder
def left_shoulder(value, a, b):
    if value <= a:
        return 1.0
    elif value >= b:
        return 0.0
    else:
        return (b - value) / (b - a)


# Membership Function: Right Shoulder
def right_shoulder(value, a, b):
    if value <= a:
        return 0.0
    elif value >= b:
        return 1.0
    else:
        return (value - a) / (b - a)


# Membership Function: Triangle
def triangle(value, a, b, c):
    if value <= a or value >= c:
        return 0.0
    elif value == b:
        return 1.0
    elif value < b:
        return (value - a) / (b - a)
    else:
        return (c - value) / (c - b)


class FuzzyLogic:

    def evaluate(self, npc):

        # Fuzzification
        health_low = left_shoulder(npc.health, 0, 50)
        health_critical = left_shoulder(npc.health, 0, 25)
        health_high = right_shoulder(npc.health, 60, 100)

        hunger_low = left_shoulder(npc.hunger, 0, 30)
        hunger_high = right_shoulder(npc.hunger, 60, 100)

        stamina_low = left_shoulder(npc.stamina, 0, 35)
        stamina_high = right_shoulder(npc.stamina, 65, 100)

        enemy_near = left_shoulder(
            npc.enemy_distance, 0, 25
        )

        enemy_far = right_shoulder(
            npc.enemy_distance, 70, 100
        )

        resources_low = left_shoulder(
            npc.resources, 0, 15
        )

        resources_available = 1.0 - resources_low

        threat_low = left_shoulder(
            npc.threat_level, 0, 40
        )

        # Fuzzy Rule Evaluation
        scores = {

            # Rule 1: Health kritis
            "Escape": max(
                health_critical,
                min(health_low, enemy_near)
            ),

            # Rule 2: Musuh dekat dan NPC mampu melawan
            "Fight": min(
                enemy_near,
                health_high,
                stamina_high
            ),

            # Rule 3: Hunger tinggi dan makanan tersedia
            "Eat": min(
                hunger_high,
                resources_available
            ),

            # Rule 4: Stamina rendah
            "Rest": stamina_low,

            # Rule 5: Resources rendah dan ancaman rendah
            "Gather Resources": min(
                resources_low,
                threat_low
            ),

            # Rule 6: Kondisi mendukung eksplorasi
            "Explore": min(
                health_high,
                hunger_low,
                stamina_high,
                enemy_far
            )
        }

        # Defuzzification / Pemilihan output
        action = max(scores, key=scores.get)

        # Menampilkan hasil evaluasi
        print("\n[FUZZY LOGIC]")
        print("Evaluating fuzzy membership values...")

        print("\nAction Scores:")

        for name, score in scores.items():
            print(f"{name:<20}: {score:.2f}")

        print(f"\nSelected Action: {action}")
        print(f"Confidence Score: {scores[action]:.2f}")

        return action

    def decide(self, npc):
        return self.evaluate(npc)
