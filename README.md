# Reproduksi SDDF-S pada OVCOD-D

Haydar Rafi’ Sultansyah · 24060124120023 · Informatika, Universitas Diponegoro

Reproduksi evaluasi [SDDF, CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Liang_SDDF_Specificity-Driven_Dynamic_Focusing_for_Open-Vocabulary_Camouflaged_Object_Detection_CVPR_2026_paper.html) menggunakan checkpoint resmi [Zh1fen/SDDF](https://github.com/Zh1fen/SDDF) pada dataset [OVCOD-D](https://huggingface.co/datasets/Zhan1fen/OVCOD-D). Proyek ini **tidak melatih ulang model**.

## Hasil utama

| Pengukuran | Hasil |
|---|---:|
| Gambar test | 4.354 |
| AP | 48,6 |
| AP50 | 71,2 |
| AP75 | 51,7 |

AP adalah metrik deteksi LVIS, berbeda dari akurasi label top-1. Notebook membahas audit 20 gambar tetap dan contoh visual. Contoh di bawah dipilih setelah inferensi dan **bukan** ukuran performa seluruh dataset.

![Gambar asli, ground truth, dan prediksi](figures/contoh_deteksi.jpg)

## Isi repo

```text
sddf-s-ovcod-d-evaluation.ipynb     Notebook evaluasi dan analisis
scripts/prepare.py                  Persiapan opsional lingkungan, bobot, dan data uji
figures/contoh_deteksi.jpg          Contoh visual kualitatif
requirements-notebook.txt           Dependensi pembaca notebook
.gitignore                          Pengecualian data dan artefak besar
```

## Membaca notebook

```bash
python -m pip install -r requirements-notebook.txt
jupyter notebook sddf-s-ovcod-d-evaluation.ipynb
```

Bagian hasil dapat dibaca tanpa GPU. Tabel benchmark berasal dari eksperimen Kaggle yang sudah selesai. Sakelar komputasi ulang di bagian akhir notebook nonaktif secara default; membuka notebook **tidak menghitung ulang AP**.

## Reproduksi GPU

Ikuti [petunjuk implementasi resmi](https://github.com/Zh1fen/SDDF) untuk GPU dan perintah evaluasi. `scripts/prepare.py` menyiapkan checkpoint dan test split pada direktori `SDDF_HOME`; skrip membutuhkan internet serta ruang disk yang cukup. Instalasi dari sesi bersih belum diuji ulang untuk paket ini, sehingga hasil pada perangkat lain perlu diverifikasi.

## Dataset dan bobot

**Dataset tidak perlu dimasukkan ke GitHub.** Unduh OVCOD-D dari [sumber resmi](https://huggingface.co/datasets/Zhan1fen/OVCOD-D) dan checkpoint SDDF-S dari [halaman model resmi](https://huggingface.co/Zhan1fen/SDDF). Dataset, checkpoint, log, dan keluaran besar tidak disertakan dalam repo. Periksa lisensi sumber masing-masing sebelum mendistribusikan ulang.

## Batasan dan atribusi

Benchmark 4.354 gambar, audit 20 gambar, serta contoh visual memiliki tujuan dan protokol berbeda. Contoh yang dipilih tidak merepresentasikan akurasi umum. Kode resmi dan checkpoint milik penulis SDDF. Sitasi: Liang dkk., *Specificity-Driven Dynamic Focusing for Open-Vocabulary Camouflaged Object Detection*, CVPR 2026.
