# simple reccomendation system 

import pandas as pd 

movies = pd.read_csv("lesson 10 /movies_metadata.csv")
print(movies.info())
print(movies.head())

movies_data = pd.read_csv("lesson 10 /movies_metadata.csv")
print(movies_data.head())


"""
IMDb rating system 
(v/v+m)*R +(m/v+m)*C

v is number of votes
m is minimum votes required to be listed in chart
R is the average rating for the movie (vote average)
C is the mean vote across the whole report
"""

C = movies_data["vote_average"].mean()
print(C)

m = movies_data["vote_count"].quantile(0.90)
print(m)

#filter all of the qualified movies into a new data frame 

#qualified movies make a copy of the data set and loc filters this condition 
#condition is vote_count should be more than minimum numbers of votes needed
#this will ensure that only above 90th percentile will be considered
q_movies = movies_data.copy().loc[movies_data["vote_count"] >= m]
print(q_movies.shape)

#calculates the rating
def weighted_rating(x,m = m, C=C):
    v = x["vote_count"]
    R = x["vote_average"]

    return (v/(v+m)*R) + (m/(m+v)*C)

q_movies["score"] = q_movies.apply(weighted_rating, axis = 1)
q_movies = q_movies.sort_values("score",ascending = False)

#printing top 20 movies 
print(q_movies[["title","vote_count","vote_average","score"]].head(20))




