# TMDB Analysis

This was a quick analysis of the TMDB dataset in regards to the movies `ID`, `Title`, and `Popularity`.

TMDB stands for The Movie Database, [more information can be found here](https://www.themoviedb.org/?language=en-AU).

## Dataset Used

The json file ws taken from TMDBs daily ID exports, [which can be found here](https://developer.themoviedb.org/docs/daily-id-exports)

## Movie Analysis

### Colour Mapping

A red to green mapping was taken.

- Each pixel represents a movie
- The movies are sorted in order from left to right and top to bottom
- Red represents low rated movies, green represented higher rated movies
- The min and max are the 2nd and 98th percentile to prevent outliers from skewing the result
- I've also squared the final value to make the differences more vibrant

![mapping](images/movies_colour_map.png)

### Charts

#### Average Movie Popularity by Title Length

![chart1](images/title_length_vs_avg_popularity.png)

#### Average Movie Popularity by Number of Words

![chart2](images/avg_popularity_by_title_word_count.png)