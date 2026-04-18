# MiniMax Tools

Bibliothèque Python pour générer des images et de la musique via l'API MiniMax.

## Installation

```bash
pip install minimax-tools
```

Ou utiliser directement les scripts :

```python
from src.minimax_image import MiniMaxImage
from src.minimax_music import MiniMaxMusic
```

## Configuration

Définissez votre clé API MiniMax :

```bash
export MINIMAX_API_KEY="votre_clé_api"
```

Ou créez un fichier `.env` :
```
MINIMAX_API_KEY=votre_clé_api
```

## Génération d'Images

### Usage simple

```python
from src.minimax_image import MiniMaxImage

client = MiniMaxImage()

# Générer une image
paths = client.generate(
    prompt="A beautiful sunset over mountains",
    aspect_ratio="16:9",
    n=1
)
print(f"Image générée: {paths[0]}")
```

### Paramètres

| Paramètre | Type | Description | Défaut |
|-----------|------|-------------|--------|
| `prompt` | str | Description de l'image (max 1500 chars) | Required |
| `aspect_ratio` | str | Ratio: 1:1, 16:9, 4:3, 3:2, 2:3, 3:4, 9:16, 21:9 | "3:2" |
| `n` | int | Nombre d'images [1-9] | 1 |
| `prompt_optimizer` | bool | Optimiser le prompt | True |
| `output_dir` | str | Dossier de sortie | "~/.hermes/image_cache" |

### Aspect Ratios disponibles

| Ratio | Dimensions | Usage |
|-------|------------|-------|
| 1:1 | 1024x1024 | Instagram, portraits |
| 16:9 | 1280x720 | Paysages, cinéma |
| 3:2 | 1248x832 | Photographie |
| 9:16 | 720x1280 | Stories, mobile |

---

## Génération de Musique

### Usage simple

```python
from src.minimax_music import MiniMaxMusic

client = MiniMaxMusic()

# Générer une musique pop joyeuse
path = client.generate(
    style="pop",
    mood="happy"
)
print(f"Musique générée: {path}")
```

### Avec paroles personnalisées

```python
path = client.generate(
    style="folk",
    mood="melancholic",
    lyrics="""[Verse]
Dans la nuit je pense à toi
Les étoiles brillent haut
[Chorus]
Ensemble pour toujours"""
)
```

### Musique instrumentale

```python
path = client.generate(
    style="electronic",
    mood="relaxing",
    instrumental=True
)
```

### Paramètres

| Paramètre | Type | Description | Défaut |
|-----------|------|-------------|--------|
| `style` | str | Genre: pop, rock, folk, jazz, electronic... | "pop" |
| `mood` | str | Ambiance: happy, melancholic, energetic... | "happy" |
| `lyrics` | str | Paroles avec tags [verse], [chorus] | None |
| `instrumental` | bool | Sans voix | False |
| `output_dir` | str | Dossier de sortie | "~/.hermes/audio_cache" |

### Styles disponibles

```
pop, rock, folk, jazz, electronic, classical, hiphop, rnb, 
country, metal, indie, ambient, lofi, dance, ballad
```

### Moods disponibles

```
happy, melancholic, energetic, relaxing, romantic, 
dark, dreamy, uplifting
```

### Tags lyrics supportés

```
[Intro] [Verse] [Pre Chorus] [Chorus] [Interlude]
[Bridge] [Outro] [Post Chorus] [Transition] [Break]
[Hook] [Build Up] [Inst] [Solo]
```

---

## Erreurs API

| Code | Meaning |
|------|---------|
| 0 | Success |
| 1002 | Rate limit - réessaie plus tard |
| 1004 | Auth failed - vérifie la clé API |
| 1026 | Contenu sensible détecté |
| 2013 | Paramètres invalides |
| 2049 | Clé API invalide |

---

## License

MIT