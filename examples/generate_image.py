#!/usr/bin/env python3
"""
Exemple: Génération d'images MiniMax
"""

from src.minimax_image import MiniMaxImage


def main():
    client = MiniMaxImage()
    
    # Exemple 1: Portrait simple
    print("=== Exemple 1: Portrait ===")
    paths = client.generate(
        prompt="Portrait d'une femme avec des cheveux longs bruns, sourire chaud, éclairage naturel",
        aspect_ratio="3:2",
        n=1
    )
    print(f"Image générée: {paths[0]}")
    
    # Exemple 2: Paysage
    print("\n=== Exemple 2: Paysage ===")
    paths = client.generate(
        prompt="Coucher de soleil sur des montagnes, lumière dorée, ciel orange et rose",
        aspect_ratio="16:9",
        n=1
    )
    print(f"Image générée: {paths[0]}")


if __name__ == "__main__":
    main()