"""
main.py
Entry point for the Social Media Reach Analysis pipeline.
"""

import logging
import os
from src.api_client import SocialMediaAPIClient
from src.data_processor import DataProcessor
from src.model import EngagementModel
from src.visualizer import DashboardVisualizer

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s — %(message)s",
)
logger = logging.getLogger(__name__)

os.makedirs("data/raw", exist_ok=True)
os.makedirs("data/processed", exist_ok=True)


def run_pipeline(limit: int = 500):
    logger.info("=== Social Media Reach Analysis Pipeline ===")

    # 1. Extract
    client = SocialMediaAPIClient()
    raw_posts = client.fetch_posts(limit=limit)

    # 2. Process
    processor = DataProcessor(raw_posts)
    clean_df = (
        processor
        .clean()
        .normalize()
        .engineer_features()
        .get_dataframe()
    )
    processor.save("processed_posts.csv")
    logger.info(f"Processed dataframe shape: {clean_df.shape}")

    # 3. Model
    model = EngagementModel(clean_df)
    metrics = model.train()
    logger.info(f"Model metrics — MAE: {metrics['mae']}, R²: {metrics['r2']}")
    predictions = model.predict()

    # 4. Visualize
    viz = DashboardVisualizer(clean_df, predictions, metrics)
    viz.save_html("dashboard.html")
    viz.show_dashboard()

    logger.info("Pipeline complete.")
    return metrics


if __name__ == "__main__":
    run_pipeline()
