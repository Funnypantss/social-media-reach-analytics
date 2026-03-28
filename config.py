import os
from dotenv import load_dotenv

load_dotenv()

API_BASE_URL = os.getenv("API_BASE_URL", "https://api.example.com/v1")
API_KEY = os.getenv("API_KEY")
API_SECRET = os.getenv("API_SECRET")
ACCESS_TOKEN = os.getenv("ACCESS_TOKEN")

DATA_RAW_PATH = "data/raw/"
DATA_PROCESSED_PATH = "data/processed/"

ENGAGEMENT_FEATURES = [
    "hour_of_day",
    "day_of_week",
    "content_type_encoded",
    "hashtag_count",
    "caption_length",
    "follower_interaction_rate",
]

TARGET_COLUMN = "engagement_score"
MODEL_RANDOM_STATE = 42
TEST_SIZE = 0.2
