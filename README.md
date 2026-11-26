[![INFORMS Journal on Computing Logo](https://INFORMSJoC.github.io/logos/INFORMS_Journal_on_Computing_Header.jpg)](https://pubsonline.informs.org/journal/ijoc)

# LANE: Logic Alignment for Explainable Recommendation

This archive is distributed in association with the [INFORMS Journal on
Computing](https://pubsonline.informs.org/journal/ijoc) under the [MIT
License](LICENSE).

The software in this repository is a snapshot of the software used in the
research reported in the paper [Can Non-tuned Large Language Models Achieve
Logic Alignment? An Explainable Reason Generation Method for Recommendation
Systems](https://doi.org/10.1287/ijoc.2025.1343) by Hongke Zhao, Songming
Zheng, Likang Wu, Bowen Yu, and Jing Wang. The snapshot is based on [this
SHA](https://github.com/Ming209/LANE/commit/05410a1685561fe6056da7e00865247425e40817)
in the development repository.

**Important: This code is being developed on an ongoing basis at
https://github.com/Ming209/LANE. Please go there if you would like a more
recent version or support.**

## Cite

To cite the contents of this repository, please cite both the paper and this
repository using their respective DOIs.

https://doi.org/10.1287/ijoc.2025.1343

https://doi.org/10.1287/ijoc.2025.1343.cd

Below is the BibTeX for citing this snapshot of the repository.

```bibtex
@misc{ZhaoEtAl2026LANE,
  author =        {Hongke Zhao and Songming Zheng and Likang Wu and Bowen Yu and Jing Wang},
  publisher =     {INFORMS Journal on Computing},
  title =         {{Can Non-tuned Large Language Models Achieve Logic Alignment? An Explainable Reason Generation Method for Recommendation Systems}},
  year =          {2026},
  doi =           {10.1287/ijoc.2025.1343.cd},
  url =           {https://github.com/INFORMSJoC/2025.1343},
  note =          {Available for download at https://github.com/INFORMSJoC/2025.1343},
}
```

## Description

LANE aligns textual preference representations produced by a non-tuned large
language model with representations learned by sequential recommendation
models. The implementation supports SASRec, BERT4Rec, GRU4Rec, and DiffuRec
backbones. It provides data serialization, LLM-assisted preference generation,
training and evaluation, and optional post-ranking explanation generation.

The repository is organized as follows:

- `src/lane/` contains reusable model, layer, sampling, evaluation, and API
  utilities.
- `scripts/` contains dataset serialization, preprocessing, training, and
  evaluation entry points.
- `config/` contains JSON configurations for the four recommendation
  backbones.
- `data/` contains dataset acquisition and placement instructions.
- `results/` is the default location for generated logs, arguments,
  checkpoints, metrics, and explanations.
- `licenses/` contains license text retained for incorporated third-party
  code.

The repository does not include third-party datasets, generated preferences,
model checkpoints, experiment outputs, or API credentials. The authors'
software is distributed under the [MIT License](LICENSE). See
[THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) for incorporated-code
attributions and license status.

## Building

The pinned environment targets Python 3.9--3.11 and was designed for a
CUDA-capable system. CPU execution can be selected with `--device cpu`, but
training will be substantially slower. Preprocessing downloads the
`all-MiniLM-L6-v2` SentenceTransformer model on first use.

From the repository root, create an isolated environment and install the
dependencies and the local package:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m pip install -e .
```

## Results

The recommendation performance and generation-efficiency results reported in
the paper are provided as Markdown tables in
[`results/README.md`](results/README.md). Training scripts write newly generated
runs to `results/<dataset>_<train_dir>/<model>/`; these local run artifacts are
ignored by Git and can be reproduced using the workflow below after obtaining
the required third-party datasets.

## Replicating

Run the commands in this section from the repository root. Default data and
output paths are resolved from the script locations and therefore do not
depend on the current working directory.

### Data preparation

Read [data/README.md](data/README.md) before downloading any data. It lists the
source, expected filenames, citations, and third-party terms for MovieLens 1M,
Amazon Beauty, and Steam.

Serialize one of the datasets:

```bash
python scripts/serialize_beauty.py
python scripts/serialize_movielens.py
python scripts/serialize_steam.py
```

Each command writes one interaction file below `data/dataset/serialize/`.

Preference generation uses the OpenAI API and may incur cost. Export the key
only in your shell; never place it in a tracked file:

```bash
export OPENAI_API_KEY="your-api-key"
python scripts/preprocess.py --dataset Beauty --num_preference 5
```

Use `--dataset ml-1m` or `--dataset steam` for the other datasets.
Preprocessed pickles are written below `data/preprocessed/<dataset>/`.

### Training and evaluation

The following commands reproduce the default Beauty/SASRec workflows:

```bash
python scripts/train_baseline.py \
  --dataset Beauty \
  --model SASRec \
  --config_path config/sasrec.json \
  --maxlen 50

python scripts/train_lane.py \
  --dataset Beauty \
  --inte_model SASRec \
  --inte_model_config_path config/sasrec.json \
  --maxlen 50
```

For another backbone, use the corresponding model/configuration pair:

| Model | Configuration |
| --- | --- |
| `BERT4Rec` | `config/bert4rec.json` |
| `SASRec` | `config/sasrec.json` |
| `GRU4Rec` | `config/gru4rec.json` |
| `DiffuRec` | `config/diffurec.json` |

Use `--state_dict_path` for a saved model, `--inference_only` for LANE
evaluation, or `--inference_inte_model` to evaluate its backbone. Run any
command with `--help` for all path and hyperparameter overrides.

### Explanation generation

To generate explanations after a LANE run, provide the API key and add
`--generate_explanation`:

```bash
export OPENAI_API_KEY="your-api-key"
python scripts/train_lane.py \
  --dataset Beauty \
  --inte_model SASRec \
  --inte_model_config_path config/sasrec.json \
  --generate_explanation
```

The command samples 100 users, matching the development snapshot, and writes
`explanation_examples.json` inside that run's result directory.

### Reproducibility notes

- The pinned Python packages are listed in `requirements.txt`.
- Random sampling uses the snapshot's `--seed` setting; GPU kernels and
  multiprocessing can still introduce platform-dependent variation.
- Preference and explanation text comes from a hosted external model and may
  change across dates or service versions. The code preserves the snapshot's
  `gpt-3.5-turbo` model identifier.
- Full reproduction requires the third-party datasets, a compatible GPU for
  the reported-scale experiments, internet access for model acquisition, and
  an API key for LLM-dependent stages.

## Ongoing Development

This code is being developed on an ongoing basis at the authors' [GitHub
repository](https://github.com/Ming209/LANE).

## Support

For support in using this software, submit an
[issue](https://github.com/Ming209/LANE/issues/new).
