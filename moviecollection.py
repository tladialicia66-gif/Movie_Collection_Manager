from movie import Movie

class MovieCollection:
    def __init__(self,name):
        self.name =name
        self.movies = []

    def add_movie(self,movie):
        self.movies.append(movie)



    def displaymovies(self):
        if not self.movies:
            print("The movie collection is empty")
            return


        for i,m in enumerate(self.movies,1):
                print(f"{i}. {m.title} ({m.year}) - {m.genre}")



