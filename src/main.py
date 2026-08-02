from datetime import date
from utils import add, subtract, multiply, divide

NAME = "Sumiya Haider Risa"

def main():
    print(f"Name: {NAME}")
    print(f"Today's date: {date.today()}")
    print(f"add(5, 3) = {add(5, 3)}")
    print(f"subtract(5, 3) = {subtract(5, 3)}")
    print(f"multiply(5, 3) = {multiply(5, 3)}")
    print(f"divide(5, 3) = {divide(5, 3)}")
    print(f"divide(5, 0) = {divide(5, 0)}")
if __name__ == "__main__":
    main()