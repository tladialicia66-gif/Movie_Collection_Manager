from movie import Movie
from moviecollection import MovieCollection

def main():
    name=input("Enter the name of your collection: ")
    collection = MovieCollection(name)

    while True:
        print("\nMenu: ")
        print("1.Add a movie")
        print("2.View all the movies")
        print("3.Exit")

        choice = input("Please choose:")

        if choice == '1':
            title =input("Please enter the movie title: ")
            year=input("Please enter the movie year: ")
            genre = input("Please enter the movie genre: ")

            #Creating the movie object
            movie = Movie(title,year,genre)
            #Adding the movie object to the collection
            collection.add_movie(movie)
            #Letting the user aware that the movie has been added
            print("Movie Added")

        elif choice=='2':
            collection.displaymovies()

        elif choice=='3':
            print("You have exited the program!")
            break

        else:
            print("You have picked an invalid option")

if __name__ == '__main__':
    main()