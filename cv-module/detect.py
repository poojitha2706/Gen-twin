import argparse
import glob
import os
import time

import requests
from dotenv import load_dotenv
from ultralytics import YOLO

load_dotenv()

BACKEND_URL = os.getenv("BACKEND_URL")
if not BACKEND_URL:
    raise SystemExit("BACKEND_URL is not set. Copy .env.example to .env first.")

DEFAULT_MACHINE = os.getenv("MACHINE_ID", "machine_01")
CONFIDENCE_THRESHOLD = 0.4

MODEL_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "models", "best.pt")
if not os.path.exists(MODEL_PATH):
    raise SystemExit(f"Weights not found at {MODEL_PATH}. See the README for the download link.")
model = YOLO(MODEL_PATH)
