# implementation/ — 時点つきの核の参照実装 / Reference implementation of the time-stamped core

本フォルダは，[組み込みの手引き](../docs/implementation-guide.ja.md)の手続きを，Python 3.8 以上の標準の機能だけで書いた参照実装である。設計案の説明のためのものであり，運用の系での安全性，性能，規模は評価していない。利用者や運用の系での実装，比較，測定は行っていない。実演の数値は『NBIES』表8の仮の値の一部（確認の強さ，一項目の軟らかい射影，三段の振り分け，逸脱と変化の区別）である。軟らかい射影は一項目だけに対応し，複数の項目の式(6′)は実装していない。MIT License により提供する。

This folder holds a reference implementation of the procedures in the [implementation guide](../docs/implementation-guide.md), written with the Python 3.8+ standard library only. It is for explaining the design proposal; its safety, performance, and scale in an operational system have not been evaluated, and no implementation, comparison, or measurement with users or in an operational system has been carried out. The numbers in the demonstration are part of the toy values of Table 8 of the NBIES document (confirmation strength, single-item soft projector, three-tier triage, drift versus change). The soft projector handles a single item only; Equation (6') for several items is not implemented. Provided under the MIT License.

| ファイル（File） | 内容（Content） |
|---|---|
| [tcore.py](tcore.py) | 核の記録，確認の強さの減衰と保留，三段の振り分け，問いの帳，逸脱と変化の区別，軟らかい射影，前置きの並べ方と文への書き出し / Core record, decay of confirmation strength and hold, three-tier triage, question ledger, drift-versus-change rule, soft projector, prefix ordering and rendering |
| [test_tcore.py](test_tcore.py) | 『NBIES』表8の値の一部と記録の規則の検査 / Tests of part of the values of NBIES Table 8 and of the record rules |

```
python tcore.py                       # 実演 / demonstration
python -m unittest test_tcore.py      # 検査 / tests
```
