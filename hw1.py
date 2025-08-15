# FILL IN ALL THE FUNCTIONS IN THIS TEMPLATE
# MAKE SURE YOU TEST YOUR FUNCTIONS WITH MULTIPLE TEST CASES
# ASIDE FROM THE SAMPLE FILES PROVIDED TO YOU, TEST ON YOUR OWN FILES

# WHEN DONE, SUBMIT THIS FILE TO AUTOLAB

from collections import defaultdict
from collections import Counter

# YOU MAY NOT CODE ANY OTHER IMPORTS

# ------ TASK 1: READING DATA  --------

# 1.1
def read_ratings_data(f):
    # parameter f: movie ratings file name f (e.g. "movieRatingSample.txt")
    # return: dictionary that maps movie to ratings
    # WRITE YOUR CODE BELOW
    movie_ratings = defaultdict(list)
    with open(f, 'r') as file:
        for line in file:
            movie, rating, userid = line.strip().split('|')
            movie_ratings[movie].append(float(rating))
    return dict(movie_ratings)
    pass
    

# 1.2
def read_movie_genre(f):
    # parameter f: movies genre file name f (e.g. "genreMovieSample.txt")
    # return: dictionary that maps movie to genre
    # WRITE YOUR CODE BELOW
    movie_genres = {}
    with open(f, 'r') as file:
        for line in file:
            genre, movieid, movie = line.strip().split('|')
            movie_genres[movie] = genre
    return movie_genres
    pass

# ------ TASK 2: PROCESSING DATA --------

# 2.1
def create_genre_dict(d):
    # parameter d: dictionary that maps movie to genre
    # return: dictionary that maps genre to movies
    # WRITE YOUR CODE BELOW
    genre_to_movies = defaultdict(list)
    for key in d:
        genre_to_movies[d[key]].append(key)
    return dict(genre_to_movies)
    pass
    
# 2.2
def calculate_average_rating(d):
    # parameter d: dictionary that maps movie to ratings
    # return: dictionary that maps movie to average rating
    # WRITE YOUR CODE BELOW
    average_rating = {}
    for key in d:
        avg = sum(d[key]) / len(d[key])
        average_rating[key] = float(avg)
    return average_rating
    pass
    
# ------ TASK 3: RECOMMENDATION --------

# 3.1
def get_popular_movies(d, n=10):
    # parameter d: dictionary that maps movie to average rating
    # parameter n: integer (for top n), default value 10
    # return: dictionary that maps movie to average rating, 
    #         in ranked order from highest to lowest average rating
    # WRITE YOUR CODE BELOW
    sorted_movies = dict(sorted(d.items(), key=lambda item: item[1], reverse=True))
    return dict(list(sorted_movies.items())[:n])
    pass
    
# 3.2
def filter_movies(d, thres_rating=3):
    # parameter d: dictionary that maps movie to average rating
    # parameter thres_rating: threshold rating, default value 3
    # return: dictionary that maps movie to average rating
    # WRITE YOUR CODE BELOW
    filtered_movies = [(k, v) for k,v in d.items() if v >= thres_rating]
    return dict(filtered_movies)
    pass
    
# 3.3
def get_popular_in_genre(genre, genre_to_movies, movie_to_average_rating, n=5):
    # parameter genre: genre name (e.g. "Comedy")
    # parameter genre_to_movies: dictionary that maps genre to movies
    # parameter movie_to_average_rating: dictionary  that maps movie to average rating
    # parameter n: integer (for top n), default value 5
    # return: dictionary that maps movie to average rating
    # WRITE YOUR CODE BELOW
    genremovies = [(k, v) for k, v in genre_to_movies.items() if str(k) == genre]
    genremovies = dict(genremovies)
    ratingmovies = dict([(k, v) for k, v in movie_to_average_rating.items() if k in genremovies[genre]])
    ratingmovies = dict(sorted(ratingmovies.items(), key=lambda item: item[1], reverse=True))
    if len(ratingmovies) > n:
        ratingmovies = dict(list(ratingmovies.items())[:n])
    return ratingmovies
    pass
    
# 3.4
def get_genre_rating(genre, genre_to_movies, movie_to_average_rating):
    # parameter genre: genre name (e.g. "Comedy")
    # parameter genre_to_movies: dictionary that maps genre to movies
    # parameter movie_to_average_rating: dictionary  that maps movie to average rating
    # return: average rating of movies in genre
    # WRITE YOUR CODE BELOW
    genremovies = [(k, v) for k, v in genre_to_movies.items() if str(k) == genre]
    genremovies = dict(genremovies)
    ratingmovies = dict([(k, v) for k, v in movie_to_average_rating.items() if k in genremovies[genre]])
    avg = sum(ratingmovies.values()) / len(ratingmovies)
    return avg
    pass
    
# 3.5
def genre_popularity(genre_to_movies, movie_to_average_rating, n=5):
    # parameter genre_to_movies: dictionary that maps genre to movies
    # parameter movie_to_average_rating: dictionary  that maps movie to average rating
    # parameter n: integer (for top n), default value 5
    # return: dictionary that maps genre to average rating
    # WRITE YOUR CODE BELOW
    average_rating = {}
    for key in genre_to_movies:
        avg = 0
        for value in genre_to_movies[key]:
            avg += movie_to_average_rating[value]
        avg = avg / len(genre_to_movies[key])
        average_rating[key] = float(avg)
    average_rating = dict(sorted(average_rating.items(), key=lambda item: item[1], reverse=True))
    if len(average_rating) > n:
        average_rating = dict(list(average_rating.items())[:n])
    return average_rating
    pass

# ------ TASK 4: USER FOCUSED  --------

# 4.1
def read_user_ratings(f):
    # parameter f: movie ratings file name (e.g. "movieRatingSample.txt")
    # return: dictionary that maps user to list of (movie,rating)
    # WRITE YOUR CODE BELOW
    user_ratings = defaultdict(list)
    with open(f, 'r') as file:
        for line in file:
            movie, rating, userid = line.strip().split('|')
            user_ratings[userid].append((movie, rating))
    return dict(user_ratings)
    pass
    
# 4.2
def get_user_genre(user_id, user_to_movies, movie_to_genre):
    # parameter user_id: user id
    # parameter user_to_movies: dictionary that maps user to movies and ratings
    # parameter movie_to_genre: dictionary that maps movie to genre
    # return: top genre that user likes
    # WRITE YOUR CODE BELOW
    if user_id not in user_to_movies or not user_to_movies[user_id]:
        return None
    genre_ratings = defaultdict(float)
    genre_freq = defaultdict(int)
    avg_genre = {}
    for (m, r) in dict(user_to_movies[user_id]).items():
        genre = movie_to_genre[m]
        genre_ratings[genre] += float(r)
        genre_freq[genre] += 1
    for genre in genre_ratings:
        avg_genre[genre] = genre_ratings[genre] / genre_freq[genre]
    
    return max(avg_genre, key = avg_genre.get)
    pass
    
# 4.3    
def recommend_movies(user_id, user_to_movies, movie_to_genre, movie_to_average_rating):
    # parameter user_id: user id
    # parameter user_to_movies: dictionary that maps user to movies and ratings
    # parameter movie_to_genre: dictionary that maps movie to genre
    # parameter movie_to_average_rating: dictionary that maps movie to average rating
    # return: dictionary that maps movie to average rating
    # WRITE YOUR CODE BELOW
    if user_id not in user_to_movies:
        return {}
    genre_ratings = defaultdict(float)
    genre_freq = defaultdict(int)
    avg_genre = {}
    top_recs = {}
    for (m, r) in dict(user_to_movies[user_id]).items():
        genre = movie_to_genre[m]
        genre_ratings[genre] += float(r)
        genre_freq[genre] += 1
    for genre in genre_ratings:
        avg_genre[genre] = genre_ratings[genre] / genre_freq[genre]
    
    top_genre = max(avg_genre, key = avg_genre.get)
    for movie in movie_to_genre:
        if movie_to_genre[movie] == top_genre and movie not in dict(user_to_movies[user_id]).keys():
            top_recs[movie] = movie_to_average_rating[movie]
    
    top_recs = dict(sorted(top_recs.items(), key=lambda item: item[1], reverse=True))
    if len(top_recs) > 3:
        top_recs = dict(list(top_recs.items())[:3])
    return top_recs

    pass

# -------- main function for your testing -----
def main():
    # write all your test code here
    # this function will be ignored by us when grading
    ratings = read_ratings_data("ratings.txt")
    genres = read_movie_genre("movies.txt")
    genre_to_movies = create_genre_dict(genres)
    avg_ratings = calculate_average_rating(ratings)
    top = get_popular_movies(avg_ratings)
    filter = filter_movies(top)
    top_genre = get_popular_in_genre("Comedy", genre_to_movies, avg_ratings, n=5)
    genre_rating = get_genre_rating("Comedy", genre_to_movies, avg_ratings)
    gen_pop = genre_popularity(genre_to_movies, avg_ratings, n=5)
    user_ratings = read_user_ratings("ratings.txt")
    user_top_genre = get_user_genre("18", user_ratings, genres)
    tops = recommend_movies("18", user_ratings, genres, avg_ratings)
    print(tops)

    
    pass
    
# DO NOT write ANY CODE (including variable names) outside of any of the above functions
# In other words, ALL code your write (including variable names) MUST be inside one of
# the above functions
    
# program will start at the following main() function call
# when you execute hw1.py
main()