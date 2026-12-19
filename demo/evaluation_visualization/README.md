# Demonstrasi Visualisasi Evaluasi (Data Sintetis / Dummy)

> **PERINGATAN METODOLOGIS:**  
> Seluruh angka dan grafik di folder ini berasal dari **DATA SINTETIS ILUSTRATIF (DUMMY)**, **bukan** hasil eksperimen utama yang sebenarnya (`results/` dan `experiments/` tidak diubah). Folder ini digunakan untuk menunjukkan kepada penguji bagaimana hasil evaluasi 8 kondisi eksperimen (`E01`–`E08`) dianalisis, divisualisasikan, dan diinterpretasikan.

## Struktur Berkas

- `generate_dummy_data.py`: Menghasilkan data sintetis per-seed (`N = 20` seed latih × `8` kondisi = `160` baris, mencerminkan `30` episode evaluasi per model pada reward asli `HighwayEnv`) serta kurva belajar sintetis (`10k`–`100k` timesteps).
- `plot_dashboard.py`: Membaca CSV sintetis dan memakai fungsi statistik aktual proyek (`src/evaluation/analysis.py`: `compute_iqm`, `bootstrap_ci`, `bootstrap_contrast_ci`, `bootstrap_did_ci`, `summarize_condition_seeds`) untuk menghasilkan 7 grafik tematik + 1 dashboard ringkas.
- `synthetic_eval_results.csv`: Dataset evaluasi sintetis per-seed.
- `synthetic_learning_curves.csv`: Dataset kurva belajar sintetis (`10k`–`100k`).
- `synthetic_condition_summary.csv`: Ringkasan statistik per kondisi (`Mean`, `SD`, `Median`, `IQR`, `IQM`, `95% CI`).
- `plots/*.png`: Grafik hasil visualisasi.

## Cara Menjalankan

Jalankan dari root repositori:

```bash
# 1. Generate ulang data sintetis (opsional, CSV sudah tersedia)
.venv/bin/python demo/evaluation_visualization/generate_dummy_data.py

# 2. Generate seluruh grafik visualisasi evaluasi
.venv/bin/python demo/evaluation_visualization/plot_dashboard.py
```

## Daftar Grafik yang Dihasilkan (`plots/`)

1. `00_overview_dashboard.png` — Ringkasan 4 panel untuk tampilan 1 slide.
2. `01_mean_return_comparison.png` — Perbandingan *Mean Raw Return* `E01`–`E08` dengan *95% bootstrap CI* dan penanda `IQM`.
3. `02_collision_rate_comparison.png` — Perbandingan *Collision Rate* (lebih rendah = lebih aman), dilengkapi catatan bahwa `offroad_rate = 0.0%` pada `highway-fast-v0` (`offroad_terminal=False`).
4. `03_mean_speed_comparison.png` — Perbandingan kecepatan rata-rata (`m/s`) terhadap batas referensi `20 m/s` dan target PBRS `30 m/s`.
5. `04_learning_curves.png` — Kurva belajar sintetis (`10k`–`100k` timesteps) beserta pita variabilitas `±1 SD`.
6. `05_factorial_comparison.png` — Perbandingan desain faktorial `2 × 2 × 2` (Algoritma × Reward × Strategi HPO) untuk menjelaskan efek utama dan interaksi.
7. `06_cross_seed_variability.png` — Sebaran lintas 20 seed (*median*, *IQR*, *mean*, *SD*, dan *IQM*) untuk menunjukkan pentingnya multi-seed pada RL stokastik.
8. `07_bootstrap_ci_demo.png` — Demonstrasi *95% percentile bootstrap CI* untuk IQM, kontras `PBRS - Original`, dan *Difference-in-Differences* (tanpa mengklaim signifikansi statistik nyata).
