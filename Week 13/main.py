
import sqlite3
from pathlib import Path

database = Path(__file__).parent / "games.db"


def show_all_games():
    connection = sqlite3.connect(database)
    cursor = connection.cursor()

    cursor.execute("SELECT title, release_year, rating FROM games")
    games = cursor.fetchall()

    for game in games:
        print(game[0], game[1], game[2])

    connection.close()


def search_games_by_title():
    title = input("Enter game title: ")

    connection = sqlite3.connect(database)
    cursor = connection.cursor()

    cursor.execute(
        "SELECT title, release_year, rating FROM games WHERE title LIKE ?",
        ("%" + title + "%",)
    )

    games = cursor.fetchall()

    for game in games:
        print(game[0], game[1], game[2])

    connection.close()


def show_games_by_rating():
    connection = sqlite3.connect(database)
    cursor = connection.cursor()

    cursor.execute(
        "SELECT title, release_year, rating FROM games ORDER BY rating DESC"
    )

    games = cursor.fetchall()

    for game in games:
        print(game[0], game[1], game[2])

    connection.close()


def main():
    while True:
        print("\nGame Library")
        print("1. Show all games")
        print("2. Search games by title")
        print("3. Show games sorted by rating")
        print("0. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            show_all_games()

        elif choice == "2":
            search_games_by_title()

        elif choice == "3":
            show_games_by_rating()

        elif choice == "0":
            print("Goodbye!")
            break

        else:
            print("Invalid option!")


main()
