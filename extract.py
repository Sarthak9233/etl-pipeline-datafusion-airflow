
import csv
import random
import string
import os

from faker import Faker
from google.cloud import storage

# Number of employees
num_employees = 200

# Initialize Faker
fake = Faker()

# GCS configuration
bucket_name = "etl-bucket-dev"
source_file_name = "/tmp/employee_data.csv"
destination_blob_name = "employee_data.csv"

# Department list
departments = [
    "IT",
    "HR",
    "Finance",
    "Marketing",
    "Sales",
    "Operations"
]

# Generate synthetic employee data
def generate_employee_data():

    fieldnames = [
        "employee_id",
        "first_name",
        "last_name",
        "job_title",
        "department",
        "email",
        "address",
        "phone_number",
        "salary",
        "password"
    ]

    with open(source_file_name, mode="w", newline="", encoding="utf-8") as file:

        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()

        for employee_id in range(1, num_employees + 1):

            password_characters = (
                string.ascii_letters + string.digits
            )

            writer.writerow({
                "employee_id": employee_id,
                "first_name": fake.first_name(),
                "last_name": fake.last_name(),
                "job_title": fake.job(),
                "department": random.choice(departments),
                "email": fake.email(),
                "address": fake.address().replace("\n", ", "),
                "phone_number": fake.phone_number(),
                "salary": random.randint(20000, 100000),
                "password": "".join(
                    random.choices(password_characters, k=8)
                )
            })

    print(f"{num_employees} employee records generated successfully.")


# Upload CSV file to GCS
def upload_to_gcs():

    try:
        storage_client = storage.Client()

        bucket = storage_client.bucket(bucket_name)

        blob = bucket.blob(destination_blob_name)

        blob.upload_from_filename(source_file_name)

        print(
            f"File uploaded successfully to "
            f"gs://{bucket_name}/{destination_blob_name}"
        )

    except Exception as e:
        print(f"GCS upload failed: {e}")
        raise


# Main execution
if __name__ == "__main__":

    generate_employee_data()

    upload_to_gcs()
