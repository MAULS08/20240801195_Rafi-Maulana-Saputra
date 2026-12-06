
# ==========================================
# DECISION TREE - SURVIVAL GAME AI
# ==========================================

class DecisionNode:
    def __init__(self, condition=None,
                 true_branch=None, false_branch=None,
                 action=None):

        self.condition = condition
        self.true_branch = true_branch
        self.false_branch = false_branch
        self.action = action

    def evaluate(self, npc):

        # Jika node merupakan keputusan akhir
        if self.action is not None:
            return self.action

        # Evaluasi kondisi NPC
        if self.condition(npc):
            return self.true_branch.evaluate(npc)

        return self.false_branch.evaluate(npc)


class DecisionTree:

    def __init__(self):

        # Membuat struktur pohon keputusan
        self.root = DecisionNode(
            condition=lambda npc: npc.health <= 30,

            true_branch=DecisionNode(action="Escape"),

            false_branch=DecisionNode(
                condition=lambda npc: npc.enemy_distance <= 20,

                true_branch=DecisionNode(
                    condition=lambda npc: npc.health >= 50,

                    true_branch=DecisionNode(action="Fight"),
                    false_branch=DecisionNode(action="Escape")
                ),

                false_branch=DecisionNode(
                    condition=lambda npc: npc.hunger >= 70,

                    true_branch=DecisionNode(
                        condition=lambda npc: npc.resources > 0,

                        true_branch=DecisionNode(action="Eat"),
                        false_branch=DecisionNode(action="Search Food")
                    ),

                    false_branch=DecisionNode(
                        condition=lambda npc: npc.stamina <= 25,

                        true_branch=DecisionNode(action="Rest"),

                        false_branch=DecisionNode(
                            condition=lambda npc: npc.resources <= 10,

                            true_branch=DecisionNode(
                                action="Gather Resources"
                            ),

                            false_branch=DecisionNode(
                                action="Explore"
                            )
                        )
                    )
                )
            )
        )

    def decide(self, npc):

        print("\n[DECISION TREE]")
        print("Evaluating NPC conditions...")

        action = self.root.evaluate(npc)

        print(f"Decision Result: {action}")

        return action
