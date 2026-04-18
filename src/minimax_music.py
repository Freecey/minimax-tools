"""
MiniMax Music Generation - Client Python
Génère de la musique via l'API MiniMax
"""

import os
import requests
import uuid
from pathlib import Path


class MiniMaxMusic:
    """Client pour générer de la musique via MiniMax API"""
    
    BASE_URL = "https://api.minimax.io/v1/music_generation"
    
    STYLES = [
        "pop", "rock", "folk", "jazz", "electronic", "classical",
        "hiphop", "rnb", "country", "metal", "indie", "ambient",
        "lofi", "dance", "ballad"
    ]
    
    MOODS = [
        "happy", "melancholic", "energetic", "relaxing",
        "romantic", "dark", "dreamy", "uplifting"
    ]
    
    LYRIC_TAGS = [
        "[Intro]", "[Verse]", "[Pre Chorus]", "[Chorus]",
        "[Interlude]", "[Bridge]", "[Outro]", "[Post Chorus]",
        "[Transition]", "[Break]", "[Hook]", "[Build Up]", 
        "[Inst]", "[Solo]"
    ]
    
    def __init__(self, api_key: str = None, model: str = "music-2.6-free"):
        """Initialise le client avec la clé API"""
        if api_key is None:
            api_key = self._load_api_key()
        self.api_key = api_key
        self.model = model
    
    def _load_api_key(self) -> str:
        """Charge la clé API depuis le fichier .env"""
        env_path = Path.home() / ".hermes" / ".env"
        with open(env_path) as f:
            for line in f:
                if line.startswith("MINIMAX_API_KEY="):
                    return line.split("=")[1].strip()
        raise ValueError("MINIMAX_API_KEY non trouvée dans .env")
    
    def _build_prompt(self, style: str, mood: str, lyrics: str = None, instrumental: bool = False) -> str:
        """Construit le prompt pour l'API"""
        # Map style -> descriptive prompt
        style_prompts = {
            "pop": "Upbeat pop, catchy, melodic, modern",
            "rock": "Rock, powerful, energetic, driving",
            "folk": "Acoustic folk, warm, storytelling, organic",
            "jazz": "Smooth jazz, sophisticated, mellow",
            "electronic": "Electronic, ambient, atmospheric",
            "classical": "Classical, orchestral, elegant",
            "hiphop": "Hip hop, beat, rhythm, urban",
            "rnb": "R&B, smooth, soulful, modern",
            "country": "Country, acoustic, storytelling",
            "metal": "Metal, heavy, powerful, dark",
            "indie": "Indie, alternative, creative",
            "ambient": "Ambient, atmospheric, peaceful",
            "lofi": "Lo-fi, chill, relaxed, beats",
            "dance": "Dance, electronic, energetic, club",
            "ballad": "Ballad, emotional, slow, romantic"
        }
        
        mood_prompts = {
            "happy": "happy, cheerful, joyful, bright",
            "melancholic": "melancholic, emotional, introspective, bittersweet",
            "energetic": "energetic, powerful, driving, upbeat",
            "relaxing": "relaxing, calm, peaceful, serene",
            "romantic": "romantic, tender, love, intimate",
            "dark": "dark, moody, intense, dramatic",
            "dreamy": "dreamy, ethereal, atmospheric, soft",
            "uplifting": "uplifting, inspiring, positive, hopeful"
        }
        
        prompt = f"{style_prompts.get(style, style)}, {mood_prompts.get(mood, mood)}"
        
        if instrumental:
            prompt += ", instrumental, no vocals"
        elif lyrics:
            prompt += f", with lyrics: {lyrics[:500]}"
        
        return prompt
    
    def generate(
        self,
        style: str = "pop",
        mood: str = "happy",
        lyrics: str = None,
        instrumental: bool = False,
        output_dir: str = None
    ) -> str:
        """
        Génère de la musique
        
        Args:
            style: Genre musical (pop, rock, folk, etc.)
            mood: Ambiance (happy, melancholic, etc.)
            lyrics: Paroles optionnelles avec tags [verse], [chorus], etc.
            instrumental: True pour musique sans voix
            output_dir: Dossier de sortie (défaut: ~/.hermes/audio_cache)
        
        Returns:
            Chemin du fichier MP3 généré
        """
        if output_dir is None:
            output_dir = Path.home() / ".hermes" / "audio_cache"
        output_dir = Path(output_dir)
        output_dir.mkdir(parents=True, exist_ok=True)
        
        if style not in self.STYLES:
            raise ValueError(f"Style invalide: {style}. Options: {', '.join(self.STYLES)}")
        if mood not in self.MOODS:
            raise ValueError(f"Mood invalide: {mood}. Options: {', '.join(self.MOODS)}")
        
        prompt = self._build_prompt(style, mood, lyrics, instrumental)
        
        payload = {
            "model": self.model,
            "prompt": prompt
        }
        
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        
        print(f"Génération de musique {style}/{mood}...")
        resp = requests.post(
            self.BASE_URL,
            json=payload,
            headers=headers,
            timeout=180
        )
        data = resp.json()
        
        if data.get("base_resp", {}).get("status_code") != 0:
            error = data.get("base_resp", {})
            raise Exception(f"Erreur API {error.get('status_code')}: {error.get('status_msg', 'Unknown')}")
        
        audio_url = data["data"]["audio_urls"][0]
        
        # Download the audio
        filename = f"minimax_music_{uuid.uuid4().hex[:8]}.mp3"
        path = output_dir / filename
        
        import urllib.request
        urllib.request.urlretrieve(audio_url, path)
        
        print(f"Musique générée: {path}")
        return str(path)


# Usage simple
if __name__ == "__main__":
    client = MiniMaxMusic()
    
    # Exemple: générer une musique pop joyeuse
    path = client.generate(
        style="pop",
        mood="happy"
    )
    print(f"Musique générée: {path}")