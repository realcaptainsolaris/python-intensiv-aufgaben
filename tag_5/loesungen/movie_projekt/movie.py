class Movie:
    def __init__(
        self,
        movie_id: int,
        title: str,
        year: int,
        genre: str,
        rating: float,
    ) -> None:
        self.movie_id = movie_id
        self.title = title
        self.year = year
        self.genre = genre
        self.rating = rating

    def __str__(self) -> str:
        return (
            f"[{self.movie_id}] {self.title} ({self.year}) "
            f"- {self.genre} - {self.rating}"
        )


# Bonusaufgabe: Vererbung
class Series(Movie):
    def __init__(
        self,
        movie_id: int,
        title: str,
        year: int,
        genre: str,
        rating: float,
        seasons: int,
    ) -> None:
        super().__init__(movie_id, title, year, genre, rating)
        self.seasons = seasons

    def __str__(self) -> str:
        return (
            f"[{self.movie_id}] {self.title} ({self.year}) "
            f"- {self.seasons} Staffeln - {self.rating}"
        )
