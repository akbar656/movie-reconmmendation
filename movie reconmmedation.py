import pandas as pd
import sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from textblob import TextBlob
from colorama import init, Fore
import time
import sys

##initialize colorama
init(autoreset=True)

##load and preprocess the dataset

def load_data(file_path='imdb_top_1000.csv'):
    try:
        df = pd.read_csv(file_Path)
        df['combined_features'] = df['Genre'].fillna('') + ' ' + df['Overview'].fillna('')
        return df
    except FileNotFoundError:
        print(Fore.RED + f"Erros: The file '{file_path}' was not found ")
        exit()

movies_df = load_data()

tfidf = TfidfVectorizer(stop_words='english')
tfidf_matrix = tfidf.fit_transform(movies_df['combined_features'])
cosine_sim = cosine_similarity(tfidf_matrix, tfidf_matrix)

##list all unique genres
def list_genres(df):
    return sorted(set(genre.strip() for sublist in df['genre'].dropna().str.split(', ') for genre in sublist))

genres = list_genres(movies_df)

def reconmmend_movies(genre=None, moood=None, rating=None, top_n=5 ):
    if genre:
        filtered_df = filtered_df[filtered_df['genre'].str.contains(genre, case=False, na=False)]
    if rating:
        filtered_df = filtered_df.sample(frac=1).reset_index(drop=True) #randonize the order

    recommendations = []
    for idx, row in filtered_df.iterrows():
        overview = row ['Overview']
        if pd.isna(overview):
            continue
        polarity = TextBlob(overview).sentiment.polarity
        if (mood and ((TextBlob(mood).sentiment.polarity < 0 and polarity >0) or polarity >= 0)) or not mood:
            recommendations.append((row['Series_Title'], polarity))
        if len(recommendations) == top_n:
            break
