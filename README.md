# SDDF-S Reproduction on OVCOD-D

Haydar Rafi’ Sultansyah · 24060124120023 · Informatics, Universitas Diponegoro

This repository reproduces the evaluation of [SDDF (CVPR 2026)](https://openaccess.thecvf.com/content/CVPR2026/html/Liang_SDDF_Specificity-Driven_Dynamic_Focusing_for_Open-Vocabulary_Camouflaged_Object_Detection_CVPR_2026_paper.html) on [OVCOD-D](https://huggingface.co/datasets/Zhan1fen/OVCOD-D) using the official checkpoint and implementation from [Zh1fen/SDDF](https://github.com/Zh1fen/SDDF). **The model was not retrained.**

## Main results

| Metric | Result |
|---|---:|
| Test images | 4,354 |
| AP | 48.6 |
| AP50 | 71.2 |
| AP75 | 51.7 |

AP is an LVIS detection metric, not top-1 classification accuracy. The notebook also analyzes a fixed set of 20 images and presents qualitative examples. The example below was selected after inference and **does not** represent performance across the full dataset.

![Original image, ground truth, and prediction](figures/contoh_deteksi.jpg)

## Repository contents

```text
sddf-s-ovcod-d-evaluation.ipynb  Evaluation and analysis notebook
scripts/prepare.py             Optional preparation of the environment, weights, and test data
figures/contoh_deteksi.jpg     Qualitative example
requirements-notebook.txt      Dependencies for viewing the notebook
.gitignore                     Excludes datasets and large artifacts
```

## View the notebook

```bash
python -m pip install -r requirements-notebook.txt
jupyter notebook sddf-s-ovcod-d-evaluation.ipynb
```

The saved results can be viewed without a GPU. The benchmark table comes from a completed Kaggle experiment. The recomputation switch near the end of the notebook is off by default; simply opening the notebook **does not rerun the AP evaluation**.

## GPU reproduction

Follow the [official implementation instructions](https://github.com/Zh1fen/SDDF) for GPU setup and evaluation commands. `scripts/prepare.py` prepares the checkpoint and test split under `SDDF_HOME`; it requires an internet connection and sufficient disk space. A clean-session installation of this repository package has not been retested, so results on another machine should be verified.

## Dataset and weights

**The dataset does not need to be uploaded to GitHub.** Download OVCOD-D from the [official dataset page](https://huggingface.co/datasets/Zhan1fen/OVCOD-D) and the SDDF-S checkpoint from the [official model page](https://huggingface.co/Zhan1fen/SDDF). The dataset, checkpoint, logs, and large outputs are not included in this repository. Check the respective source licenses before redistributing them.

## Limitations and attribution

The 4,354-image benchmark, 20-image audit, and selected visual examples serve different purposes and follow different protocols. Selected examples do not indicate overall accuracy. The original code and checkpoint belong to the SDDF authors. Citation: Liang et al., *Specificity-Driven Dynamic Focusing for Open-Vocabulary Camouflaged Object Detection*, CVPR 2026.
