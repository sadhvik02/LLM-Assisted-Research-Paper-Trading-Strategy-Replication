"""Entry point for Streamlit app - runs the app from src/app.py."""
import sys
import os

# Add src to path so imports work
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from app import run_streamlit_app

if __name__ == "__main__":
    run_streamlit_app()

