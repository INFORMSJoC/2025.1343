"""Serialize MovieLens 1M interactions used by LANE."""

import argparse
from pathlib import Path

import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[1]


def serialize(raw_dir, output_file):
    raw_dir = Path(raw_dir)
    output_file = Path(output_file)
    movies_path = raw_dir / 'movies.dat'
    ratings_path = raw_dir / 'ratings.dat'
    for required_path in (movies_path, ratings_path):
        if not required_path.is_file():
            raise FileNotFoundError(f'Required MovieLens data file not found: {required_path}')

    movies = pd.read_csv(
        movies_path,
        sep='::',
        header=None,
        names=['movie_id', 'title', 'genres'],
        engine='python',
        encoding='ISO-8859-1',
    )
    ratings = pd.read_csv(
        ratings_path,
        sep='::',
        header=None,
        names=['user_id', 'movie_id', 'rating', 'timestamp'],
        engine='python',
    )
    interactions = pd.merge(ratings, movies, on='movie_id')
    interactions = interactions.sort_values(by=['user_id', 'timestamp'])
    user_counts = interactions['user_id'].value_counts()
    movie_counts = interactions['movie_id'].value_counts()
    valid_users = user_counts[user_counts >= 5].index
    valid_movies = movie_counts[movie_counts >= 5].index
    interactions = interactions[
        interactions['user_id'].isin(valid_users)
        & interactions['movie_id'].isin(valid_movies)
    ]

    output_file.parent.mkdir(parents=True, exist_ok=True)
    with output_file.open('w', encoding='utf-8') as target:
        for row in interactions.itertuples():
            target.write(f'{row.user_id}::{row.title}\n')


def build_parser():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        '--raw_dir', default=str(PROJECT_ROOT / 'data/dataset/raw/ml-1m')
    )
    parser.add_argument(
        '--output_file',
        default=str(PROJECT_ROOT / 'data/dataset/serialize/ml-1m.txt'),
    )
    return parser


def main():
    args = build_parser().parse_args()
    serialize(args.raw_dir, args.output_file)


if __name__ == '__main__':
    main()
