"""Serialize the Amazon Beauty five-core data used by LANE."""

import argparse
import ast
import concurrent.futures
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
        'user_id': record['reviewerID'],
        'product_id': record['asin'],
        'timestamp': record['unixReviewTime'],
    }


def load_metadata(record):
    return record['asin'], record['title']


def serialize(raw_dir, output_file):
    raw_dir = Path(raw_dir)
    output_file = Path(output_file)
    metadata_path = raw_dir / 'meta_Beauty.json.gz'
    reviews_path = raw_dir / 'reviews_Beauty_5.json.gz'
    for required_path in (metadata_path, reviews_path):
        if not required_path.is_file():
            raise FileNotFoundError(f'Required Beauty data file not found: {required_path}')

    with concurrent.futures.ThreadPoolExecutor(max_workers=10) as executor:
        futures = [
            executor.submit(load_metadata, record)
            for record in parse(metadata_path)
            if 'asin' in record and 'title' in record
        ]
        item_titles = {}
        for future in tqdm(
            concurrent.futures.as_completed(futures), total=len(futures)
        ):
            asin, title = future.result()
            item_titles[asin] = title

    with gzip.open(reviews_path, 'rt', encoding='utf-8') as source:
        review_records = [ast.literal_eval(line) for line in source]

    with concurrent.futures.ThreadPoolExecutor(max_workers=10) as executor:
        futures = [executor.submit(load_reviews, record) for record in review_records]
        rows = [future.result() for future in concurrent.futures.as_completed(futures)]

    frame = pd.DataFrame(rows).drop_duplicates()
    frame = frame.sort_values(by=['user_id', 'timestamp'])
    frame['title'] = frame['product_id'].map(
        lambda product_id: item_titles[product_id].replace('\n', '').replace('\t', ' ')
        if product_id in item_titles else None
    )
    frame = frame.dropna(subset=['title'])
    user_counts = frame['user_id'].value_counts()
    item_counts = frame['title'].value_counts()
    valid_users = user_counts[user_counts >= 5].index
    valid_items = item_counts[item_counts >= 5].index
    frame = frame[
        frame['user_id'].isin(valid_users) & frame['title'].isin(valid_items)
    ]
    user_ids = {key: index + 1 for index, key in enumerate(frame['user_id'].unique())}
    frame['uid'] = frame['user_id'].map(user_ids)

    output_file.parent.mkdir(parents=True, exist_ok=True)
    with output_file.open('w', encoding='utf-8') as target:
        for row in frame.itertuples():
            target.write(f"{row.uid}::{row.title.replace(chr(10), '')}\n")


def build_parser():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        '--raw_dir', default=str(PROJECT_ROOT / 'data/dataset/raw/Beauty')
    )
    parser.add_argument(
        '--output_file',
        default=str(PROJECT_ROOT / 'data/dataset/serialize/Beauty.txt'),
    )
    return parser


def main():
    args = build_parser().parse_args()
    serialize(args.raw_dir, args.output_file)


if __name__ == '__main__':
    main()
