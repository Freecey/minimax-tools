"""
MiniMax Image Generation - Client Python
Génère des images via l'API MiniMax image-01
"""

import os
import requests
import uuid
import urllib.request
from pathlib import Path


class MiniMaxImage:
    """Client pour générer des images via MiniMax API"""
    
    BASE_URL = "https://api.minimax.io/v1/image_generation"
    
    ASPECT_RATIOS = {
        "1:1": "1024x1024",
        "16:9": "1280x720",
        "4:3": "1024x768",
        "3:2": "1248x832",
        "2:3": "832x1248",
        "3:4": "768x1024",
        "9:16": "720x1280",
        "21:9": "1280x544"
    }
    
    def __init__(self, api_key: str = None):
        """Initialise le client avec la clé API"""
        if api_key is None:
            api_key = self._load_api_key()
        self.api_key = api_key
    
    def _load_api_key(self) -> str:
        """Charge la clé API depuis le fichier .env"""
        env_path = Path.home() / ".hermes" / ".env"
        with open(env_path) as f:
            for line in f:
                if line.startswith("MINIMAX_API_KEY="):
                    return line.split("=")[1].strip()
        raise ValueError("MINIMAX_API_KEY non trouvée dans .env")
    
    def generate(
        self,
        prompt: str,
        aspect_ratio: str = "3:2",
        n: int = 1,
        prompt_optimizer: bool = True,
        output_dir: str = None
    ) -> list[str]:
        """
        Génère des images
        
        Args:
            prompt: Description de l'image (max 1500 chars)
            aspect_ratio: Ratio de l'image (1:1, 16:9, 3:2, etc.)
            n: Nombre d'images à générer [1-9]
            prompt_optimizer: Optimiser automatiquement le prompt
            output_dir: Dossier de sortie (défaut: ~/.hermes/image_cache)
        
        Returns:
            Liste des chemins des images téléchargées
        """
        if output_dir is None:
            output_dir = Path.home() / ".hermes" / "image_cache"
        output_dir = Path(output_dir)
        output_dir.mkdir(parents=True, exist_ok=True)
        
        if aspect_ratio not in self.ASPECT_RATIOS:
            raise ValueError(f"Aspect ratio invalide: {aspect_ratio}")
        
        payload = {
            "model": "image-01",
            "prompt": prompt[:1500],
            "aspect_ratio": aspect_ratio,
            "response_format": "url",
            "n": min(max(1, n), 9),
            "prompt_optimizer": prompt_optimizer
        }
        
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        
        print(f"Génération de {n} image(s)...")
        resp = requests.post(
            self.BASE_URL, 
            json=payload, 
            headers=headers, 
            timeout=120
        )
        data = resp.json()
        
        if data.get("base_resp", {}).get("status_code") != 0:
            error = data.get("base_resp", {})
            raise Exception(f"Erreur API {error.get('status_code')}: {error.get('status_msg', 'Unknown')}")
        
        image_urls = data["data"]["image_urls"]
        saved_paths = []
        
        for i, url in enumerate(image_urls):
            filename = f"minimax_img_{uuid.uuid4().hex[:8]}.png"
            path = output_dir / filename
            urllib.request.urlretrieve(url, path)
            saved_paths.append(str(path))
            print(f"  → {path}")
        
        return saved_paths


# Usage simple
if __name__ == "__main__":
    client = MiniMaxImage()
    
    # Exemple: générer une image
    paths = client.generate(
        prompt="A beautiful sunset over mountains, golden hour lighting",
        aspect_ratio="16:9",
        n=1
    )
    print(f"Image générée: {paths[0]}")