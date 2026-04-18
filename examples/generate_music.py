#!/usr/bin/env python3
"""
Exemple: Génération de musique MiniMax
"""

from src.minimax_music import MiniMaxMusic


def main():
    client = MiniMaxMusic()
    
    # Exemple 1: Musique pop joyeuse
    print("=== Exemple 1: Pop joyeuse ===")
    path = client.generate(
        style="pop",
        mood="happy"
    )
    print(f"Musique générée: {path}")
    
    # Exemple 2: Folk mélancolique
    print("\n=== Exemple 2: Folk mélancolique ===")
    path = client.generate(
        style="folk",
        mood="melancholic"
    )
    print(f"Musique générée: {path}")
    
    # Exemple 3: Avec paroles
    print("\n=== Exemple 3: Avec paroles ===")
    path = client.generate(
        style="pop",
        mood="romantic",
        lyrics="""[Verse]
Dans tes bras je me sens chez moi
Ensemble on est plus fort
[Chorus]
On ira loin tous les deux
L'amour nous guides toujours"""
    )
    print(f"Musique générée: {path}")
    
    # Exemple 4: Instrumental
    print("\n=== Exemple 4: Instrumental ===")
    path = client.generate(
        style="electronic",
        mood="relaxing",
        instrumental=True
    )
    print(f"Musique générée: {path}")


if __name__ == "__main__":
    main()