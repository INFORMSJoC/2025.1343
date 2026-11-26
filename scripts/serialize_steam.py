"""Serialize the Steam review and game data used by LANE."""

import argparse
import ast
import concurrent.futures
from datetime import datetime
import gzip
from pathlib import Path

import pandas as pd
from tqdm import tqdm


PROJECT_ROOT = Path(__file__).resolve().parents[1]


def parse(path):
    with gzip.open(path, 'rt', encoding='utf-8') as source:
        for line in source:
            yield ast.literal_eval(line)


def load_reviews(record):
    return {
        'username': record['username'],
        'product_id': record['product_id'],
        'time': record['date'],
    }


def load_game(record):
    return record['id'], record['app_name']


def serialize(raw_dir, output_file):
    raw_dir = Path(raw_dir)
    output_file = Path(output_file)
    games_path = raw_dir / 'steam_games.json.gz'
    reviews_path = raw_dir / 'steam_reviews.json.gz'
    for required_path in (games_path, reviews_path):
        if not required_path.is_file():
            raise FileNotFoundError(f'Required Steam data file not found: {required_path}')

    with concurrent.futures.ThreadPoolExecutor(max_workers=10) as executor:
        futures = [
            executor.submit(load_game, record)
            for record in parse(games_path)
            if 'id' in record and 'app_name' in record
        ]
        game_titles = {}
        for future in tqdm(
            concurrent.futures.as_completed(futures), total=len(futures)
        ):
            game_id, title = future.result()
            game_titles[game_id] = title

    with gzip.open(reviews_path, 'rt', encoding='utf-8') as source:
        review_records = [ast.literal_eval(line) for line in source]
    with concurrent.futures.ThreadPoolExecutor(max_workers=10) as executor:
        futures = [executor.submit(load_reviews, record) for record in review_records]
        rows = [future.result() for future in concurrent.futures.as_completed(futures)]

    frame = pd.DataFrame(rows).drop_duplicates()
    frame['timestamp'] = frame['time'].map(
        lambda value: int(datetime.strptime(value, '%Y-%m-%d').timestamp())
    )
    frame = frame.sort_values(by=['username', 'timestamp'])
    frame['title'] = frame['product_id'].map(game_titles)
    frame = frame.dropna(subset=['title'])
    user_counts = frame['username'].value_counts()
    game_counts = frame['product_id'].value_counts()
    valid_users = user_counts[user_counts >= 20].index
    valid_games = game_counts[game_counts >= 20].index
    frame = frame[
        frame['username'].isin(valid_users) & frame['product_id'].isin(valid_games)
    ]
    user_ids = {name: index + 1 for index, name in enumerate(frame['username'].unique())}
    frame['uid'] = frame['username'].map(user_ids)

    output_file.parent.mkdir(parents=True, exist_ok=True)
    with output_file.open('w', encoding='utf-8') as target:
        for row in frame.itertuples():
            target.write(f'{row.uid}::{row.title}\n')


def build_parser():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        '--raw_dir', default=str(PROJECT_ROOT / 'data/dataset/raw/steam')
    )
    parser.add_argument(
        '--output_file',
        default=str(PROJECT_ROOT / 'data/dataset/serialize/steam.txt'),
    )
    return parser


def main():
    args = build_parser().parse_args()
    serialize(args.raw_dir, args.output_file)


if __name__ == '__main__':
    main()
