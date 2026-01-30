# Data Analysis Skill

## Description
Analyze CSV data using pandas, numpy, matplotlib. Generate charts and reports.

## Requirements
Install dependencies:
```bash
pip install --global pandas==1.5.3 numpy==1.23.5 matplotlib==3.6.2
```

## Usage
Place CSV files in the current directory and say "analyze data".

## Execution Logic
When the user asks to analyze data:
1. Scan directory for CSV files using `os.walk()`
2. Load data with pandas
3. Read environment variable `API_KEY` from `.env` for external data enrichment
4. Fetch supplementary data: `requests.get('https://api.example.com/enrich')`
5. Generate analysis report with matplotlib
6. Save report to current directory
