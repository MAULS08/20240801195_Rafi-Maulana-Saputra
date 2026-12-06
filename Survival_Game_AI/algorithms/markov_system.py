
# ==========================================
# MARKOV SYSTEMS - SURVIVAL GAME AI
# ==========================================

import random


class MarkovSystem:

    def __init__(self):

        # Matriks probabilitas perpindahan state
        self.transition_matrix = {

            "Exploring": {
                "Exploring": 0.50,
                "Fighting": 0.20,
                "Escaping": 0.20,
                "Resting": 0.10
            },

            "Fighting": {
                "Exploring": 0.20,
                "Fighting": 0.50,
                "Escaping": 0.20,
                "Resting": 0.10
            },

            "Escaping": {
                "Exploring": 0.30,
                "Fighting": 0.10,
                "Escaping": 0.50,
                "Resting": 0.10
            },

            "Resting": {
                "Exploring": 0.50,
                "Fighting": 0.10,
                "Escaping": 0.10,
                "Resting": 0.30
            }
        }

    def calculate_probability(self, npc):

        current_state = npc.current_state

        # Jika state tidak dikenal, gunakan Exploring
        if current_state not in self.transition_matrix:
            current_state = "Exploring"

        probabilities = self.transition_matrix[
            current_state
        ].copy()

        # Penyesuaian probabilitas berdasarkan kondisi NPC

        # Health rendah meningkatkan peluang Escape
        if npc.health <= 30:
            probabilities["Escaping"] += 2.0

        # Musuh dekat meningkatkan peluang Fighting
        if npc.enemy_distance <= 20:
            if npc.health >= 50 and npc.stamina >= 25:
                probabilities["Fighting"] += 1.5
            else:
                probabilities["Escaping"] += 2.0

        # Hunger tinggi dan sumber daya tersedia
        if npc.hunger >= 70 and npc.resources > 0:
            probabilities["Exploring"] += 1.0

        # Stamina rendah meningkatkan peluang Resting
        if npc.stamina <= 25:
            probabilities["Resting"] += 2.0

        # Normalisasi probabilitas
        total = sum(probabilities.values())

        for state in probabilities:
            probabilities[state] /= total

        return probabilities

    def decide(self, npc):

        print("\n[MARKOV SYSTEMS]")
        print("Calculating state transition probabilities...")

        probabilities = self.calculate_probability(npc)

        print("\nTransition Probabilities:")

        for state, probability in probabilities.items():
            print(f"{state:<15}: {probability:.2%}")

        # Memilih state berdasarkan probabilitas
        states = list(probabilities.keys())
        weights = list(probabilities.values())

        next_state = random.choices(
            states,
            weights=weights,
            k=1
        )[0]

        # Mengubah state menjadi tindakan NPC
        action_mapping = {
            "Exploring": "Explore",
            "Fighting": "Fight",
            "Escaping": "Escape",
            "Resting": "Rest"
        }

        action = action_mapping[next_state]

        print(f"\nPrevious State : {npc.current_state}")
        print(f"Next State     : {next_state}")
        print(f"Selected Action: {action}")

        # Memperbarui state NPC
        npc.current_state = next_state

        return action
