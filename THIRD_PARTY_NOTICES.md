# Third-party notices

This archive retains attribution and licensing information for identifiable
third-party implementation sources referenced by the development snapshot.

## DiffuRec

`src/lane/step_sample.py` matches `src/step_sample.py` from
[WHUIR/DiffuRec](https://github.com/WHUIR/DiffuRec), and
`src/lane/diffurec.py` is adapted from that project. DiffuRec is distributed
under the MIT License:

> Copyright (c) 2023 Information Retrieval Group, Wuhan University, China

The complete license text is preserved in
[`licenses/DiffuRec-LICENSE`](licenses/DiffuRec-LICENSE).

## SASRec.pytorch

The `SASRec` implementation in `src/lane/model.py` and the
`PointWiseFeedForward` component in `src/lane/layers.py` are adapted from
[`pmixer/SASRec.pytorch`](https://github.com/pmixer/SASRec.pytorch). The
upstream project is distributed under the Apache License 2.0. The complete
license text is preserved in
[`licenses/SASRec-pytorch-LICENSE`](licenses/SASRec-pytorch-LICENSE).

## RecBole

The `GRU4Rec` and `BERT4Rec` implementations in `src/lane/model.py`, together
with the transformer and frequency-enhanced attention components in
`src/lane/layers.py`, are adapted from
[`RUCAIBox/RecBole`](https://github.com/RUCAIBox/RecBole), including its FEARec
implementation. RecBole is distributed under the MIT License:

> Copyright (c) 2020 RUCAIBox

The complete license text is preserved in
[`licenses/RecBole-LICENSE`](licenses/RecBole-LICENSE).

## Scope of this repository's license

The root MIT License covers only material for which the listed LANE authors can
grant those rights. It does not override the licenses or terms of third-party
code, datasets, pretrained models, or hosted services.
