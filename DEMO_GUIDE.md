# Panduan Demonstrasi Sidang Skripsi (`DEMO_GUIDE.md`)

Panduan ringkas berbahasa Indonesia untuk menjalankan dan menjelaskan tiga demonstrasi pendamping sidang skripsi:
1. **Visualisasi Evaluasi (`E01`–`E08`) dengan Data Sintetis (Dummy)**
2. **Walkthrough Kode & Simulasi Langkah-demi-Langkah PBRS Wrapper**
3. **Simulasi Interaktif HighwayEnv (`highway-fast-v0` & `highway-v0`)**

> **Aturan Kejujuran Metodologis:**
> Seluruh grafik di Demo 1 menggunakan **data sintetis ilustratif (dummy)** karena eksperimen penuh belum dijalankan ulang. Sampaikan hal ini secara terbuka di awal Demo 1 sebelum membahas angkanya.

---

## Alur Presentasi yang Disarankan (Total ~6,5 Menit)

| Waktu | Tahap | Fokus Utama |
|---|---|---|
| `0:00 – 1:45` (1 mnt 45 dtk) | **Demo 3 — Simulasi Lingkungan HighwayEnv** | Tunjukkan bahwa masalah yang diselesaikan adalah simulasi mengemudi nyata (`highway-fast-v0`), cara agen memilih 5 aksi diskret, serta mengapa `highway-fast-v0` dipilih ketimbang `highway-v0`. |
| `1:45 – 4:00` (2 mnt 15 dtk) | **Demo 2 — Cara Kerja `PBRSRewardWrapper`** | Tunjukkan kode inti PBRS + output tabel langsung yang memisahkan `Original Reward`, `Phi(s)`, `Phi(s')`, `Shaping Reward`, dan `Shaped Reward`, serta aturan `terminated` vs `truncated`. |
| `4:00 – 6:30` (2 mnt 30 dtk) | **Demo 1 — Visualisasi Evaluasi (Data Dummy)** | Tunjukkan bagaimana 8 kondisi (`E01`–`E08`) akan dianalisis dengan protokol 20 seed × 30 episode evaluasi, desain faktorial `2 × 2 × 2`, variabilitas lintas seed, dan *bootstrap 95% CI*. |

---

## Demonstrasi 1: Visualisasi Evaluasi (`E01`–`E08`) dengan Data Dummy

### 1. Yang Harus Dibuka
- Folder grafik hasil: [`demo/evaluation_visualization/plots/`](demo/evaluation_visualization/plots/)
  - Mulai dari `00_overview_dashboard.png` (ringkasan 4 panel)
  - Lanjutkan ke `05_factorial_comparison.png`, `06_cross_seed_variability.png`, dan `07_bootstrap_ci_demo.png` (serta `01`–`04` bila ditanya metrik spesifik).
- Opsional jika ingin membuka file data: [`demo/evaluation_visualization/synthetic_condition_summary.csv`](demo/evaluation_visualization/synthetic_condition_summary.csv)

### 2. Perintah yang Dijalankan
Semua grafik dan CSV sudah digenerate sebelumnya, tetapi jika ingin membuktikan skrip berjalan langsung dari terminal (jalankan dari root repositori):

```bash
.venv/bin/python demo/evaluation_visualization/generate_dummy_data.py
.venv/bin/python demo/evaluation_visualization/plot_dashboard.py
```

### 3. Yang Akan Dilihat Penguji
- 8 grafik beresolusi tinggi dengan stempel merah eksplisit **`DATA SINTETIS ILUSTRATIF (DUMMY) - BUKAN HASIL EKSPERIMEN AKTUAL`**.
- Grafik batang `E01`–`E08` untuk *Mean Raw Return*, *Collision Rate* (%), dan *Mean Speed* (`m/s`), kurva belajar `10k`–`100k` timesteps (`±1 SD`), grafik interaksi faktorial `2 × 2 × 2`, boxplot + sebaran 20 titik seed (`Mean`, `SD`, `Median`, `IQR`, `IQM`), serta *forest plot* *95% percentile bootstrap CI* untuk IQM dan kontras (`PBRS - Original` & *Difference-in-Differences*).

### 4. Yang Harus Dijelaskan
- *"Ini adalah ilustrasi alur analisis evaluasi menggunakan data dummy, bukan hasil eksperimen utama."*
- *"Penelitian menguji 8 kondisi (`E01`–`E08`) hasil persilangan 3 faktor: Algoritma (`DQN` vs `PPO`), Reward (`Original` vs `PBRS`), dan Strategi Hyperparameter (`Fixed` vs `Optuna`)."*
- *"Karena RL bersifat stokastik, satu seed tidak cukup. Karena itu, protokol kami menggunakan 20 seed latih per kondisi, dievaluasi pada 30 episode tetap menggunakan reward asli tanpa PBRS."*
- *"Grafik 5 dan 7 menunjukkan mengapa desain faktorial `2 × 2 × 2` diperlukan: efek PBRS bisa berbeda antar algoritma maupun antara konfigurasi Fixed dan Optuna."*

### 5. Detail Teknis yang Harus Ditekankan
- **Evaluasi adil (*unshaped*):** Selama evaluasi, PBRS selalu dinonaktifkan (`use_unshaped_reward: true`), sehingga seluruh kondisi dinilai dengan tolok ukur reward asli `HighwayEnv` yang sama.
- **Metrik lengkap:** Tidak hanya melihat *return*, tetapi juga *collision rate*, *off-road terminal rate* (`0.0%` pada `highway-fast-v0` karena `offroad_terminal=false`), *success rate*, *survival steps*, dan kecepatan rata-rata (`m/s`).
- **Statistik distribusi-bebas:** Skrip visualisasi memakai fungsi aktual proyek di [`src/evaluation/analysis.py`](src/evaluation/analysis.py) (`compute_iqm`, `bootstrap_ci`, `bootstrap_contrast_ci`, `bootstrap_did_ci`).

### 6. Keterbatasan yang Harus Diakui
- **Data bersifat sintetis (dummy):** Angka dan selisih pada grafik tidak boleh ditafsirkan sebagai temuan empiris atau bukti keunggulan satu metode atas metode lain.
- **Interval kepercayaan ilustratif:** Adanya tumpang tindih atau tidaknya garis nol pada grafik bootstrap dummy **tidak** menyatakan signifikansi statistik nyata sebelum eksperimen utama `E01`–`E08` selesai dijalankan.

### 7. Jika Demonstrasi Gagal
- Jika perintah `python` gagal saat presentasi, langsung buka gambar PNG yang sudah tersedia di [`demo/evaluation_visualization/plots/`](demo/evaluation_visualization/plots/) menggunakan image viewer atau browser (file gambar sudah tersimpan dan siap pakai tanpa perlu menjalankan Python).

---

## Demonstrasi 2: Walkthrough Kode & Eksekusi PBRS Wrapper

### 1. Yang Harus Dibuka
- Panduan potongan kode siap tampil: [`demo/pbrs_walkthrough/PBRS_CODE_WALKTHROUGH.md`](demo/pbrs_walkthrough/PBRS_CODE_WALKTHROUGH.md)
- Jika penguji ingin melihat file sumber asli di editor:
  - [`src/rewards/pbrs.py`](src/rewards/pbrs.py) (`compute_speed_headway_exp_potential` baris 14–75, `PBRSRewardWrapper.step` baris 158–223)
  - [`src/environments/factory.py`](src/environments/factory.py) (`make_env` baris 43–48, `make_eval_env` baris 62–64)
  - [`configs/experiments/pbrs_speed_headway_exp.yaml`](configs/experiments/pbrs_speed_headway_exp.yaml)

### 2. Perintah yang Dijalankan

```bash
.venv/bin/python demo/pbrs_walkthrough/run_pbrs_demo.py
```

### 3. Yang Akan Dilihat Penguji
- **Bagian 1 (Rollout Aktual `highway-fast-v0`):** Tabel 6 langkah langsung dari `PBRSRewardWrapper` yang menampilkan `Original Reward`, `Phi(s)`, `Phi(s')`, `Shaping Reward`, `Shaped Reward`, `v_ego (m/s)`, `d_front (m)`, dan `Status`.
- **Bagian 2 (Fixture Deterministik Terminal vs Truncation):** Tabel 3 langkah yang memperlihatkan secara berdampingan bagaimana langkah `terminated=True` memaksa `Phi(s') = 0.0`, sedangkan langkah `truncated=True` tetap mengevaluasi `Phi(s')` secara normal.

### 4. Yang Harus Dijelaskan
- *"Di setiap langkah, HighwayEnv tetap menghitung reward asli seperti biasa tanpa diubah."*
- *"Wrapper PBRS hanya menerima transisi `(s, s')` dan menghitung potensial `Phi(s)` serta `Phi(s')` dari kecepatan ego (target 30 m/s, sigma 5 m/s) dan jarak aman ke kendaraan di depan pada lajur yang sama (`d0 = 30 m`), dibatasi di rentang `[0, 0.5]`."*
- *"Lalu wrapper menghitung `F = gamma * Phi(s') - Phi(s)` dan mengembalikan `R_shaped = R_original + F` ke agen selama training, sambil tetap mencatat `R_original` dan `F` secara terpisah di `info['pbrs']`."*

### 5. Detail Teknis yang Harus Ditekankan
- **Kesamaan $\gamma$:** `validate_pbrs_config()` (`src/utils/config.py:164-170`) mengunci `gamma_shaping == gamma` algoritma, sesuai syarat *policy invariance* Ng et al. (1999).
- **Aturan `terminated` vs `truncated` (`src/rewards/pbrs.py:175`):**
  - `terminated=True` (tabrakan): `phi_next = 0.0`, sehingga $F = -\Phi(s) \le 0$ (mencegah agen menerima bonus shaping positif saat tabrakan, sesuai Grześ, 2017).
  - `truncated=True` (batas waktu 30 detik habis): `phi_next = raw_phi_next` tetap dihitung agar konsisten dengan *value bootstrapping*.
- **Kebersihan observasi:** $\Phi$ hanya memakai observasi `(5, 5)` yang dilihat agen, tidak mengintip state tersembunyi simulator.

### 6. Keterbatasan yang Harus Diakui
- Bagian 2 dari `run_pbrs_demo.py` memakai *fixture* lingkungan minimal (`_TerminalTruncationFixtureEnv`) agar kondisi `terminated=True` dan `truncated=True` pasti muncul dalam 3 baris di layar; ini hanya alat peraga, bukan eksperimen baru.
- Karena observasi kinematika hanya memuat 4 kendaraan terdekat (`vehicles_count = 5` baris termasuk ego), kendaraan jauh di lajur yang sama sesekali bisa tergeser oleh 4 kendaraan lebih dekat di lajur sebelah (sudah diaudit pada Pilot P3 dengan selisih potensial rata-rata `< 0.0005`).

### 7. Jika Demonstrasi Gagal
- Tampilkan langsung tabel kode dan penjelasan di [`demo/pbrs_walkthrough/PBRS_CODE_WALKTHROUGH.md`](demo/pbrs_walkthrough/PBRS_CODE_WALKTHROUGH.md) serta jelaskan alur 6 langkah pada `src/rewards/pbrs.py` baris 165–181.

---

## Demonstrasi 3: Simulasi Interaktif HighwayEnv (`highway-fast-v0` & `highway-v0`)

### 1. Yang Harus Dibuka
- Terminal di root repositori (plus jendela grafis `Highway-env` yang akan muncul otomatis).
- Jika ingin menunjukkan acuan kontrol: [`demo/highway_interactive/README.md`](demo/highway_interactive/README.md).

### 2. Perintah yang Dijalankan

```bash
# Utama (lingkungan eksperimen skripsi):
.venv/bin/python demo/highway_interactive/manual_drive_highway_fast_v0.py

# Pembanding opsional (varian standar lebih padat & lebih lambat):
.venv/bin/python demo/highway_interactive/manual_drive_highway_v0.py
```

*(Klik jendela `Highway-env` agar fokus keyboard aktif: `Panah Kanan` percepat, `Panah Kiri` rem/pelan, `Panah Atas` pindah kiri, `Panah Bawah` pindah kanan, `R` reset, `Q`/`ESC`/`X` tutup.)*

### 3. Yang Akan Dilihat Penguji
- Jendela simulasi 2D jalan tol berisi kendaraan ego (hijau) yang dikendalikan langsung lewat keyboard di antara kendaraan lalu lintas lain (biru), lengkap dengan pergantian lajur, percepatan/pengereman, deteksi tabrakan (`terminated=True`), dan reset otomatis antar episode.
- Pada terminal muncul ringkasan setiap episode (status tabrakan atau selesai batas waktu, jumlah langkah, reward asli, kecepatan akhir).

### 4. Yang Harus Dijelaskan
- *"Ini adalah lingkungan aktual yang dipakai agen RL pada penelitian ini: agen hanya memiliki 5 aksi diskret (`LANE_LEFT`, `IDLE`, `LANE_RIGHT`, `FASTER`, `SLOWER`) dan mengamati 4 kendaraan terdekat di sekitarnya."*
- *"Kami mendemonstrasikan `highway-fast-v0` (3 lajur, 20 kendaraan, 5 Hz) dan dapat membandingkannya dengan `highway-v0` (4 lajur, 50 kendaraan, 15 Hz)."*
- *"Pada Pilot P5, `highway-fast-v0` sekitar 10,35x lebih cepat untuk DQN dan 11,16x lebih cepat untuk PPO, sehingga eksperimen faktorial penuh 8 kondisi dengan 20 seed menjadi layak dijalankan."*

### 5. Detail Teknis yang Harus Ditekankan
- Kedua lingkungan memakai API resmi `highway-env 1.12.1` (`render_mode="human"`, `manual_control=True`, `real_time_rendering=True`).
- Secara bawaan `highway-fast-v0` berjalan pada `simulation_frequency=5 Hz` (`5 FPS` saat *real-time rendering*), sedangkan skrip demo menaikkan `simulation_frequency=30 Hz` (`30 FPS`) **khusus agar tampilan presentasi halus** (tanpa mengubah konfigurasi eksperimen aktual; opsi `--native-fps` tetap tersedia jika ingin menunjukkan `5 FPS` asli).
- Kamera menempel pada mobil ego (`25–30 m/s`), sehingga kendaraan lain yang lebih lambat (`~20–24 m/s`, searah `heading=0`) tampak bergeser ke kiri secara relatif saat disalip.
- Saat pelatihan RL sebenarnya (`configs/environments/highway_fast_v0.yaml`), rendering dimatikan (`render_mode: null`, `offscreen_rendering: true`) agar pelatihan berjalan cepat di CPU (`4` worker paralel via `SubprocVecEnv`).

### 6. Keterbatasan yang Harus Diakui
- **`highway-fast-v0` dan `highway-v0` bukan lingkungan yang identik:** Keduanya berbeda pada 5 parameter (`lanes_count` 3 vs 4, `vehicles_count` 20 vs 50, `duration` 30s vs 40s, `simulation_frequency` 5 vs 15 Hz, `ego_spacing` 1.5 vs 2.0), dan `HighwayEnvFast` menonaktifkan pengecekan tabrakan antar kendaraan non-ego.
- Karena itu, hasil penelitian ini hanya berlaku pada `highway-fast-v0` dan tidak otomatis digeneralisasikan ke `highway-v0` atau dunia nyata.

### 7. Jika Demonstrasi Gagal
- Jika jendela grafis gagal terbuka (misalnya masalah display/screen-sharing), langsung jalankan skrip cadangan tanpa GUI:
  ```bash
  .venv/bin/python demo/highway_interactive/fallback_render_demo.py
  ```
  Lalu buka gambar [`demo/highway_interactive/fallback_comparison.png`](demo/highway_interactive/fallback_comparison.png) yang menampilkan tangkapan layar *side-by-side* `highway-v0` (4 lajur) vs `highway-fast-v0` (3 lajur).
