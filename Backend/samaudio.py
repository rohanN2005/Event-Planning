import torch
import torchaudio
import random
import os 
import dotenv
from dotenv import load_dotenv
from huggingface_hub import login
load_dotenv()

my_token = os.getenv("HF_TOKEN")

if my_token is None:
    print("Error there is no login token for hugging face")
    exit()
print("Authenticating for hugging face")
login(token = my_token)
device = "cuda" if torch.cuda.is_available() else "cpu"
print(f"Loading Sam Audio on {device}")

def create_mystery_clip(input_file, output_file, duration_sec = 10):
