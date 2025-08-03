""" Dandre Jack
CIS261 Object Oriented Computer Programming I
Movie Guide Part 1"""

def display_menu():
    print("The Movie List Program")

    print("\nCOMMAND MENU")
    print("list - List All movies")
    print("add - Add a movie")
    print("del - Delete a movie")
    print("exit - Exit program")
  
def prepopulate_movies():
    return [
        "Monty Python and the Holy Grail",
        "On the Waterfront",
        "Cat on a Haot Tin Roof"
    ]

def list_movies(movies):
    for i, movie in enumerate(movies, start=1):
        print(f"{i}.{movie}")
    print()

def add_movie(movies):
      movie = input ("Name: ")
      movies.append(movie)
      print(f"{movies} was added.\n")

def delete_movie(movies):
    try:
        number = int(input("Number: "))
        if 1 <= number <= len(movies):
            deleted_movie = movies.pop(number-1)
            print(f"{deleted_movie} was deleted.\n")

        else:
            print("Invalid movie number.\n")
    except ValueError:
        print("Please enter a valid number.\n")

def main():
    movies = prepopulate_movies()
    display_menu()

    while True:
        command = input("Command: ").lower()

        if command =="list":
            list_movies(movies)
        elif command == "add":
            add_movie(movies)
        elif command == "del":
            delete_movie(movies)
        elif command == "exit":
            print("Bye!")
            break
        else:
            print("Not a valid command. Please try again.\n")

if __name__ == "__main__":
    main()
