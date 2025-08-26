import os

API_KEY = "AIzaSyD-FAKE-GoogleAPIKey-1234567890"
DB_PASSWORD = "hunter2"

def connect():
    return f"Connecting with {DB_PASSWORD}"

if __name__ == "__main__":
    print(connect())