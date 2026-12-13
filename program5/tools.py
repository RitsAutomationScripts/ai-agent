from datetime import datetime
import random, string, secrets

def get_current_time():
    """
    Returns the current date and time as a string in the format 'YYYY-MM-DD HH:MM:SS'.
    """
    return datetime.now().strftime('%Y-%m-%d %H:%M:%S')

def roll_dice():
    """
    Simulates rolling a six-sided die and returns the result as an integer between 1 and 6.
    """
    return random.randint(1, 6)

def genrate_password(length=12):
    """
    Generates a secure random password of the specified length (default is 12 characters).
    """

    characters = string.ascii_letters + string.digits + string.punctuation
    password = ""
    for _ in range(length):
        password += secrets.choice(characters)
    return password

def read_text_file(file_path):
    try:
        with open(file_path, 'r') as file:
            return file.read()
    except FileNotFoundError:
        return "File not found."