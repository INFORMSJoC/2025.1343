# Data acquisition and placement

No third-party dataset is redistributed in this repository. Download each
dataset from its provider, review its terms, and place the files exactly as
shown below. The repository's MIT License applies only to the authors' code.

## MovieLens 1M

Provider: [GroupLens MovieLens 1M](https://grouplens.org/datasets/movielens/1m/)

Download `ml-1m.zip`, extract it, and arrange the required files as:

```text
data/dataset/raw/ml-1m/movies.dat
data/dataset/raw/ml-1m/ratings.dat
```

Serialize it with:

```bash
python scripts/serialize_movielens.py
```

The [MovieLens 1M README](https://files.grouplens.org/datasets/movielens/ml-1m-README.txt)
permits research use subject to conditions including attribution, no
redistribution without permission, and no commercial or revenue-bearing use
without permission. Cite:

> F. Maxwell Harper and Joseph A. Konstan. 2015. The MovieLens Datasets:
> History and Context. ACM Transactions on Interactive Intelligent Systems 5,
> 4, Article 19. <https://doi.org/10.1145/2827872>.

## Amazon Beauty

Provider: [Amazon product data](https://snap.stanford.edu/data/amazon/productGraph/)

The snapshot's serializer uses the 5-core Beauty reviews and matching product
metadata. Download:

- [`reviews_Beauty_5.json.gz`](https://snap.stanford.edu/data/amazon/productGraph/categoryFiles/reviews_Beauty_5.json.gz)
- [`meta_Beauty.json.gz`](https://snap.stanford.edu/data/amazon/productGraph/categoryFiles/meta_Beauty.json.gz)

Place them as:

```text
data/dataset/raw/Beauty/reviews_Beauty_5.json.gz
data/dataset/raw/Beauty/meta_Beauty.json.gz
```

Serialize them with:

```bash
python scripts/serialize_beauty.py
```

The provider requests the following citation for use of these data:

> Julian McAuley, Christopher Targett, Qinfeng Shi, and Anton van den Hengel.
> 2015. Image-based Recommendations on Styles and Substitutes. Proceedings of
> SIGIR 2015.

The provider page does not state that the dataset is covered by this
repository's MIT License. Review the provider's current terms before use.

## Steam

Provider: [UC San Diego McAuley Lab Recommender Systems
Datasets](https://mcauleylab.ucsd.edu/public_datasets/data/datasets.html)

The archived serializer expects the legacy flat files used by the development
snapshot. They are available from the McAuley Lab's [official Steam data
directory](https://mcauleylab.ucsd.edu/public_datasets/data/steam/):

- [`steam_reviews.json.gz`](https://mcauleylab.ucsd.edu/public_datasets/data/steam/steam_reviews.json.gz)
- [`steam_games.json.gz`](https://mcauleylab.ucsd.edu/public_datasets/data/steam/steam_games.json.gz)

Place them as:

```text
data/dataset/raw/steam/steam_reviews.json.gz
data/dataset/raw/steam/steam_games.json.gz
```

Serialize them with:

```bash
python scripts/serialize_steam.py
```

For the recommendation interactions, cite:

> Wang-Cheng Kang and Julian McAuley. 2018. Self-Attentive Sequential
> Recommendation. Proceedings of ICDM 2018.

The provider page does not grant these files the repository's MIT License.
Review the provider's current terms before use.

## Generated files

Serialization writes `Beauty.txt`, `ml-1m.txt`, or `steam.txt` below
`data/dataset/serialize/`. Preprocessing then writes `itemdict.pkl`,
`embeddings.pkl`, and `preccesed_data_num_p=<N>.pkl` below
`data/preprocessed/<dataset>/`. These generated artifacts are intentionally
ignored by Git.
