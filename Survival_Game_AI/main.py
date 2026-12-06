
from npc import NPC
from algorithms.markov_system import MarkovSystem
from algorithms.fuzzy_logic import fuzzy_logic_decision
from algorithms.markov_system import MarkovSystem


def main():

    print("================================")
    print("       SURVIVAL GAME AI")
    print("================================")

    # Membuat NPC
    npc = NPC()

    # Membuat Markov System
    markov = MarkovSystem()

    # Menampilkan kondisi NPC
    npc.display_status()

    # Menjalankan Markov System
    print("\n--- ALGORITHM EXECUTION ---")

    npc.selected_algorithm = "Markov Systems"

    action = markov.decide(npc)

    # Menyimpan hasil keputusan
    npc.current_action = action

    # Menampilkan hasil
    print("\n--- NPC DECISION ---")
    print(f"Selected Algorithm : {npc.selected_algorithm}")
    print(f"NPC Action         : {npc.current_action}")
    print(f"NPC State          : {npc.current_state}")

    print("\n================================")
    print("       SIMULATION FINISHED")
    print("================================")


if __name__ == "__main__":
    main()
