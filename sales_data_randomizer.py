import csv
import shutil
import random
import os
import time
from datetime import datetime
import logging  # For logging events

# Set up logging
logging.basicConfig(filename='file_shuffle.log', level=logging.INFO,
                    format='%(asctime)s - %(levelname)s - %(message)s')

# Function to backup CSV file (only once per day)
def backup_csv(file_path, backup_dir, last_backup_date):
    """Creates a backup of the original CSV file, but only if it's not already backed up today."""
    current_date = datetime.now().date()

    # Check if the file has already been backed up today
    if last_backup_date == current_date:
        logging.info(f"Backup already done for today ({last_backup_date}). Skipping backup.")
        return last_backup_date

    try:
        # Create the backup directory if it doesn't exist
        if not os.path.exists(backup_dir):
            os.makedirs(backup_dir)

        # Backup file path
        backup_path = os.path.join(backup_dir, os.path.basename(file_path))

        # Copy file to the backup directory
        shutil.copy(file_path, backup_path)
        logging.info(f"Backup created successfully at: {backup_path}")
        return current_date  # Update the last backup date
    except Exception as e:
        logging.error(f"Error creating backup: {e}")
        return last_backup_date  # Return the last known valid backup date

# Function to shuffle CSV rows (excluding the header)
def shuffle_csv(file_path):
    """Reads, shuffles, and writes the rows of the CSV file."""
    try:
        with open(file_path, mode='r', newline='') as csv_file:
            csv_reader = csv.reader(csv_file)
            sales_data = list(csv_reader)  # Convert CSV data to list

        header = sales_data[0]  # First row is the header
        data_rows = sales_data[1:]  # Remaining rows are the data

        random.shuffle(data_rows)  # Shuffle data rows

        # Write the shuffled data back to the CSV file
        with open(file_path, mode='w', newline='') as csv_file:
            csv_writer = csv.writer(csv_file)
            csv_writer.writerow(header)  # Write the header first
            csv_writer.writerows(data_rows)  # Write shuffled rows

        logging.info(f"Shuffled rows written back to: {file_path}")
    except Exception as e:
        logging.error(f"Error shuffling CSV data: {e}")

# Scheduler to run every interval_seconds for shuffling, and backup once per day
def run_scheduler(file_path, backup_dir, interval_seconds):
    """Runs the backup (once per day) and shuffle process (every interval_seconds)."""
    last_backup_date = None  # Initialize the last backup date

    while True:
        logging.info("Starting CSV shuffle and backup process...")

        # Step 1: Backup the original CSV file (once per day)
        last_backup_date = backup_csv(file_path, backup_dir, last_backup_date)

        # Step 2: Shuffle the rows of the CSV file (every interval_seconds)
        shuffle_csv(file_path)

        # Wait for the specified interval before running the operation again
        logging.info(f"Waiting for {interval_seconds} seconds before next shuffle...\n")
        time.sleep(interval_seconds)

# Run the scheduler with a configurable interval and CSV file
if __name__ == "__main__":
    
    # Allow user to configure the file path and interval
    file_path = input("Enter the path to the CSV file (default: 'sales_data.csv'): ") or 'sales_data.csv'
    backup_dir = input("Enter the path to the backup directory (default: 'backup'): ") or 'backup'
    interval_seconds = input("Enter the time interval in seconds for shuffling (default: 10 seconds): ") or 10

    # Convert interval_seconds to integer
    interval_seconds = int(interval_seconds)

    # Run the scheduler with user-configured values
    run_scheduler(file_path, backup_dir, interval_seconds)