import os
from diffusers import StableDiffusionPipeline
import torch

def generate_image(prompt):
    device = "cuda" if torch.cuda.is_available() else "cpu"

    pipe = StableDiffusionPipeline.from_pretrained(
        "runwayml/stable-diffusion-v1-5",
        torch_dtype=torch.float16 if device == "cuda" else torch.float32
    ).to(device)

    pipe.enable_attention_slicing()

    image = pipe(prompt).images[0]

    # 🔥 CREATE FOLDER IF NOT EXISTS
    os.makedirs("outputs", exist_ok=True)

    path = "outputs/generated.png"
    image.save(path)

    return path