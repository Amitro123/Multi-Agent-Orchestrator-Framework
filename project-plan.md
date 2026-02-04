# Project: Example Multi-Agent System

## Agent 1: Data Fetcher
- Fetch data from API endpoint https://api.example.com/users
- Validate API response format
- Save raw data to data/raw/users.json

## Agent 2: Data Processor
- Load raw data from data/raw/users.json
- Clean and validate user records
- Transform data to required format
- Save processed data to data/processed/users.json

## Agent 3: Data Analyzer
- Load processed data from data/processed/users.json
- Calculate user statistics
- Generate summary report
- Save report to reports/user_analysis.txt

## Agent 4: Report Generator
- Compile all analysis results
- Create visualizations
- Generate final PDF report
- Send report via email
