from movie import Movie


class MovieCatalog:
    def __init__(self) -> None:
        self.movies: list[Movie] = []

    def add_movie(self, movie: Movie) -> None:
        self.movies.append(movie)

    def get_movie_by_id(self, movie_id: int) -> Movie | None:
        for movie in self.movies:
            if movie.movie_id == movie_id:
                return movie

        return None

    def get_movies_by_genre(self, genre: str) -> list[Movie]:
        result = []

        for movie in self.movies:
            if movie.genre == genre:
                result.append(movie)

        return result
