
# ==========================================
# BEHAVIOUR TREE - SURVIVAL GAME AI
# ==========================================

SUCCESS = "SUCCESS"
FAILURE = "FAILURE"


# Base Node
class Node:
    def tick(self, npc):
        raise NotImplementedError


# Condition Node
class ConditionNode(Node):
    def __init__(self, condition):
        self.condition = condition

    def tick(self, npc):
        if self.condition(npc):
            return SUCCESS, None

        return FAILURE, None


# Action Node
class ActionNode(Node):
    def __init__(self, action):
        self.action = action

    def tick(self, npc):
        return SUCCESS, self.action


# Sequence Node
# Semua child harus berhasil secara berurutan
class SequenceNode(Node):
    def __init__(self, children):
        self.children = children

    def tick(self, npc):

        for child in self.children:
            status, action = child.tick(npc)

            if status == FAILURE:
                return FAILURE, None

            if action is not None:
                return SUCCESS, action

        return SUCCESS, None


# Selector Node
# Memilih child pertama yang berhasil
class SelectorNode(Node):
    def __init__(self, children):
        self.children = children

    def tick(self, npc):

        for child in self.children:
            status, action = child.tick(npc)

            if status == SUCCESS:
                return SUCCESS, action

        return FAILURE, None


# Behaviour Tree
class BehaviourTree:

    def __init__(self):

        self.root = SelectorNode([

            # Prioritas 1: Melarikan diri
            SequenceNode([
                ConditionNode(
                    lambda npc: npc.health <= 30
                ),
                ActionNode("Escape")
            ]),

            # Prioritas 2: Menghadapi musuh
            SequenceNode([
                ConditionNode(
                    lambda npc: npc.enemy_distance <= 20
                ),
                ConditionNode(
                    lambda npc: npc.health >= 50
                ),
                ActionNode("Fight")
            ]),

            # Prioritas 3: Menghindari musuh
            SequenceNode([
                ConditionNode(
                    lambda npc: npc.enemy_distance <= 20
                ),
                ActionNode("Escape")
            ]),

            # Prioritas 4: Mencari makanan
            SequenceNode([
                ConditionNode(
                    lambda npc: npc.hunger >= 70
                ),
                ConditionNode(
                    lambda npc: npc.resources > 0
                ),
                ActionNode("Eat")
            ]),

            # Prioritas 5: Beristirahat
            SequenceNode([
                ConditionNode(
                    lambda npc: npc.stamina <= 25
                ),
                ActionNode("Rest")
            ]),

            # Prioritas 6: Mengumpulkan sumber daya
            SequenceNode([
                ConditionNode(
                    lambda npc: npc.resources <= 10
                ),
                ActionNode("Gather Resources")
            ]),

            # Prioritas terakhir: Eksplorasi
            ActionNode("Explore")
        ])

    def decide(self, npc):

        print("\n[BEHAVIOUR TREE]")
        print("Evaluating behaviour priorities...")

        status, action = self.root.tick(npc)

        if status == SUCCESS:
            print(f"Behaviour Status: {status}")
            print(f"Selected Action  : {action}")
            return action

        print("No behaviour available.")
        return "Idle"
