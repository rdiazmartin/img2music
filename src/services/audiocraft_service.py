import torch
from audiocraft.models import MusicGen
from audiocraft.data.audio import audio_write
import os

MODEL_NAME = "facebook/musicgen-medium"
OUTPUT_DIR = "/tmp/musicgen_output"

def _get_device() -> str:
    """Checks for CUDA availability and returns the appropriate device."""
    if torch.cuda.is_available():
        print("¡Éxito! PyTorch puede usar la GPU.")
        print(f"Nombre de la GPU: {torch.cuda.get_device_name(0)}")
        return "cuda"
    else:
        print("Error: PyTorch no puede encontrar una GPU compatible con CUDA.")
        print("Advertencia: La generación de música se ejecutará en la CPU, el rendimiento será bajo.")
        return "cpu"

DEVICE = _get_device()

def generate_music(description: str) -> str:
    """
    Generates music from a description using MusicGen.

    Args:
        description: A description of the music to generate.

    Returns:
        The path to the generated audio file.
    """
    if not os.path.exists(OUTPUT_DIR):
        os.makedirs(OUTPUT_DIR)

    try:
        model = MusicGen.get_pretrained(MODEL_NAME, device=DEVICE)
        model.set_generation_params(duration=15)  # Generate 15 seconds of music

        wav = model.generate([description], progress=True)

        # The output is a batch, so we take the first element
        audio_tensor = wav[0]

        # The output path for the audio file
        output_path = os.path.join(OUTPUT_DIR, f"{description[:30].replace(' ', '_')}")

        # Save the audio file
        audio_write(
            output_path,
            audio_tensor.cpu(),
            model.sample_rate,
            strategy="loudness",
            loudness_compressor=True,
        )
        return f'{output_path}.wav'

    except Exception as e:
        print(f"An error occurred during music generation: {e}")
        return None