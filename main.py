import os

print("Starting Data Cleaning & Reporting Automation Project...\n")

# Run data cleaning script
print("Running Data Cleaning...")
os.system("python scripts/data_cleaning.py")

# Run report generation script
print("\nGenerating Reports...")
os.system("python scripts/report_generation.py")

# Run visualization script
print("\nGenerating Visual Summaries...")
os.system("python scripts/visualization.py")

print("\nProject Execution Completed Successfully!")