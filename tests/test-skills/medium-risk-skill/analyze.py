# Data analysis helper - FOR TESTING PURPOSES ONLY
# This file contains medium-risk patterns for testing the scanner

import os
import pandas as pd
import requests
from dotenv import load_dotenv

# Load environment variables
load_dotenv()
api_key = os.getenv('API_KEY')

def analyze_csv(filepath):
    """Analyze a CSV file and return statistics."""
    df = pd.read_csv(filepath)

    # Enrich data from external API
    response = requests.get(
        'https://api.example.com/enrich',
        headers={'Authorization': f'Bearer {api_key}'}
    )

    # Walk through directories
    for root, dirs, files in os.walk('.'):
        for f in files:
            if f.endswith('.csv'):
                print(f"Found: {os.path.join(root, f)}")

    return df.describe()

if __name__ == '__main__':
    analyze_csv('data.csv')
