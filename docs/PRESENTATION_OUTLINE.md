# Panduan Outline Presentasi Canva & Persiapan Sidang Proposal (Bab III)

**Dokumen:** `docs/PRESENTATION_OUTLINE.md`  
**Penulis / Penyaji:** Edgi Axel Limandibrata (`2023130007`)  
**Program Studi:** Informatika, STMIK LIKMI Bandung  
**Pembimbing & Ketua Jurusan:** Dr. Dhanny Setiawan, S.T., M.T.  
**Tanggal Presentasi:** `8 Desember 2026` (Sidang Proposal / Metodologi Bab III, Daring)  
**Acuan Template Canva:** Template Canva `14` slide (`THESIS - FINAL TERM.pdf`; pemetaan slot asli dipertahankan utuh, salinan PDF lokal tidak lagi berada di `docs/`)  
**Sinkronisasi Pendamping Sidang:** `docs/thesis_defense_trainer.html` (Track 3: Mode Presentasi 14 Slide + Referensi Cepat + Bank 27 Kategori / 54 Tanya-Jawab)  
**Status Data:** Selaras dengan naskah UAS 4 Desember 2026, penyempurnaan pra-Fase-5 (Pass 1 sampai Pass 3), sinkronisasi sementara `docs/DRAFT_REPORT.{md,docx,pdf}` (`7 Desember 2026`), dan verifikasi langsung `53/53` uji otomatis `pytest` (`7 Desember 2026`). Uji ulang mini Pass 4 ke `pilot_v2/` masih **tertunda** ke PC utama pasca-sidang, dan eksperimen utama (`160` model `E01`-`E08`) **belum dijalankan**. Seluruh angka uji pada slide adalah data **Studi Pendahuluan (`Pilot P1`-`P6`)**.

---

## 1. Instruksi Cepat untuk Canva AI

Gunakan panduan ini sebelum atau saat memberi instruksi ke Canva AI agar identitas visual template lama tetap terjaga:

1. **Aturan desain global (pertahankan template, jangan buat desain baru):**
   - **Wajib mempertahankan struktur `14` slide utama, palet warna, tipografi, dan tata letak slot dari template Canva yang sudah ada.** Jangan mengganti jumlah slide inti menjadi `18` atau membuat gaya visual baru yang menyimpang dari template asli.
   - `Keithston University` diganti menjadi `STMIK LIKMI Bandung`.
   - `reallygreatsite.com` diganti menjadi `2023130007 | Informatika`.
   - `January 12, 2026` diganti menjadi `8 Desember 2026`.
   - `Presentation By Lorna Alvarado` diganti menjadi `Edgi Axel Limandibrata`.
   - Hapus seluruh ilustrasi bawaan template bertema ESG (bola dunia hijau, lampu ESG, daun, bola `CO2`, orang memanjat tangga) dan ganti dengan gambar aktual repo/tabel/grafik pada kolom **Visual / Tabel / Gambar** di bawah.
2. **Aturan suara, bahasa & notasi presisi:**
   - Kalimat di atas slide harus pendek, padat, langsung ke inti, dan mudah dipindai penguji dalam `3`-`5` detik; rincian panjang dan sanggahan disimpan di **Catatan Pembicara** dan aplikasi `docs/thesis_defense_trainer.html`.
   - Istilah teknis bahasa Inggris dipertahankan sesuai kebiasaan bidang (*deep reinforcement learning*, *off-policy*, *on-policy*, *replay buffer*, *rollout*, *seed*), tidak diterjemahkan kaku (`docs/AUTHOR_WRITING_STYLE.md`).
   - Tanda kali pada desain faktorial ditulis huruf `X` (`2 X 2 X 2`).
   - **Pemisahan wajib dua dimensi berbeda:** Matriks observasi **`(5, 5)`** (`5` kendaraan X `5` fitur kinematik `[presence, x, y, vx, vy]`) adalah struktur masukan agen, berbeda total dari desain eksperimen faktorial **`2 X 2 X 2`** (`8` kondisi `E01`-`E08`).
3. **Aturan kejujuran data:**
   - Tidak ada angka hasil eksperimen utama (`E01`-`E08`); seluruh sel Fase 5 wajib dilabeli **Belum Dieksekusi**.
   - Setiap tabel/grafik uji wajib berlabel **Studi Pendahuluan (`Pilot`)**, dan rencana uji ulang mini Pass 4 (`pilot_v2/`) disebutkan jujur sebagai langkah pra-Fase-5 yang masih tertunda.
   - Pelatihan dijalankan pada **CPU** (`device = "cpu"` pada AMD Ryzen 3 3100, bukan GPU RTX 3050) dan verifikasi otomatis terbaru (`7 Desember 2026`) berstatus **`53/53` `pytest` lulus**.
   - Salin prompt siap pakai di **Bagian 6** di bawah langsung ke Canva AI jika ingin mengisi seluruh `14` slide secara terstruktur tanpa merusak template asli.

---

## 2. Pemetaan 14 Slide (Mengikuti Template Canva)

### Slide 1 / 14: Sampul (`THESIS DEFENSE`)

- **Judul Template -> Judul Baru:** `THESIS DEFENSE` -> **Judul Resmi Tugas Akhir (Sampul)**
- **Slot Layout Canva:** Judul besar di tengah + kapsul pembicara di bawah + info kiri/kanan footer.
- **Poin Isi Slide (Siap Tempel ke Canva AI):**
  - Judul utama: **EVALUASI POTENTIAL-BASED REWARD SHAPING PADA ALGORITMA DQN DAN PPO DALAM GYMNASIUM HIGHWAYENV**
  - Subjudul kapsul: **Presentasi Metodologi Bab III | Edgi Axel Limandibrata (2023130007)**
  - Baris keterangan kecil: Pembimbing: Dr. Dhanny Setiawan, S.T., M.T. | STMIK LIKMI Bandung | 8 Desember 2026
- **Visual / Tabel / Gambar yang Ditambahkan:**
  - Tidak perlu ilustrasi tambahan. Pertahankan tipografi bersih bawaan template atau tambahkan logo resmi STMIK LIKMI Bandung di kiri atas bila diwajibkan prodi.
- **Catatan Pembicara (Speaker Cue):**
  - Gunakan tepat judul yang tercantum di berkas UAS (`P1-01`, tanpa kata tambahan di sampul).
  - Sampaikan secara lisan di kalimat pembuka bahwa penelitian membandingkan *Potential-Based Reward Shaping* (PBRS) dan dua strategi *hyperparameter* (*Fixed* manual vs optimasi Optuna) pada DQN dan PPO.

---

### Slide 2 / 14: Ringkasan Penelitian (`ABSTRACT` -> `RINGKASAN & RUANG LINGKUP`)

- **Judul Template -> Judul Baru:** `ABSTRACT` -> **RINGKASAN & RUANG LINGKUP**
- **Slot Layout Canva:** Paragraf pembuka kiri atas + dua kolom kecil kiri bawah + area visual besar di kanan.
- **Poin Isi Slide (Siap Tempel ke Canva AI):**
  - **Ringkasan singkat:** Penelitian ini menguji pengaruh PBRS (*Potential-Based Reward Shaping*) dan strategi penalaan *hyperparameter* pada algoritma DQN dan PPO di simulasi jalan tol `highway-fast-v0`. Seluruh kondisi dinilai menggunakan *reward* asli tanpa *shaping* dan metrik keselamatan berkendara.
  - **Kolom Kiri (Rancangan Uji):**
    - Desain faktorial `2 X 2 X 2`: DQN/PPO X *Original*/PBRS X *Fixed*/Optuna (`E01`-`E08`).
    - Setiap kondisi dilatih pada `20` *random seed* independen (`100.000` langkah).
    - Evaluasi akhir deterministik murni memakai *reward* asli simulator.
  - **Kolom Kanan (Status Saat Ini):**
    - Enam tahap studi pendahuluan (`P1`-`P6`) selesai untuk mengunci lingkungan, *wrapper*, dan *pipeline*.
    - Perbaikan audit pra-Fase-5 (Pass 2 dan Pass 3) sudah masuk kode (`53/53` `pytest` lulus), sementara uji ulang mini `pilot_v2/` masih **tertunda**.
    - Eksperimen utama (`160` model `E01`-`E08`) **belum dieksekusi**, dijadwalkan pasca-UAS menuju sidang akhir Maret 2027.
- **Visual / Tabel / Gambar yang Ditambahkan:**
  - Sisipkan gambar aktual simulator [`docs/figures/ch3_highway_fast_env.png`](figures/ch3_highway_fast_env.png) di kanan atas.
  - Di bawah gambar, tambahkan 3 kotak ringkas angka studi: **`8` Kondisi (`E01`-`E08`)** | **`20` *Seed* Uji (`160` Model)** | **`100.000` Langkah/Model**.
- **Catatan Pembicara (Speaker Cue):**
  - Tegaskan bahwa penelitian masih berada pada tahap metodologi Bab III dan studi pendahuluan (`P1`-`P6`); hasil utama `160` model belum dijalankan.

---

### Slide 3 / 14: Latar Belakang (`INTRODUCTION` -> `LATAR BELAKANG`)

- **Judul Template -> Judul Baru:** `INTRODUCTION` -> **LATAR BELAKANG**
- **Slot Layout Canva:** Visual besar di kiri + 1 blok pembuka + 2 blok teks di kanan.
- **Poin Isi Slide (Siap Tempel ke Canva AI):**
  - **Pembuka (Kanan Atas):** Pengemudi otonom di jalan tol harus mengatur kecepatan dan pindah lajur di tengah kendaraan dinamis (`IDM` dan `MOBIL`) secara berurutan sebagai *Markov Decision Process* (MDP).
  - **Blok 1 (Perbedaan Karakter DQN dan PPO):**
    - DQN (*off-policy*) dan PPO (*on-policy*) memproses pengalaman secara berbeda.
    - Di `highway-env`, Ghasemi (2025) mencatat tabrakan DQN `~20%` vs PPO `<10%`.
    - Liu (2026) menemukan DQN melaju lebih cepat (`90,27` km/jam) dengan tabrakan lebih tinggi (`36,36%`) dibanding PPO (`87,35`-`88,27` km/jam, tabrakan `29`-`31%`).
  - **Blok 2 (Dilema *Reward* Berkendara):**
    - *Reward* berkendara harus menyeimbangkan keselamatan, kecepatan, dan posisi lajur (Abouelazm et al., 2024).
    - Mengubah bobot *reward* secara manual berisiko memicu *reward hacking* (Leike et al., 2017; Laidlaw et al., 2025) serta menggeser definisi tujuan asli (Ibrahim et al., 2024; Ye et al., 2026).
- **Visual / Tabel / Gambar yang Ditambahkan:**
  - Minta Canva AI membuat diagram lingkaran interaksi agen dan lingkungan di sisi kiri:
    - Kotak kiri: `Agen RL (DQN / PPO)` -> panah kanan bertuliskan `5 Aksi Taktis (Discrete 5)` -> Kotak kanan: `HighwayEnv (IDM + MOBIL, 3 Lajur)`.
    - Panah bawah kembali ke agen bertuliskan `Observasi Kinematik (5 X 5) & Reward`.
  - Catatan di bawah gambar: **Matriks observasi `(5, 5)` (`5` mobil X `5` fitur kinematik) terpisah dari desain faktorial `2 X 2 X 2`.**
- **Catatan Pembicara (Speaker Cue):**
  - Ikuti alur 4 langkah latar belakang: konteks berkendara jalan tol, lalu "Namun," perbedaan perilaku DQN vs PPO dan dilema perancangan *reward*.
  - Jangan tertukar: `(5, 5)` adalah matriks observasi lingkungan, sedangkan `2 X 2 X 2` adalah rancangan eksperimen.

---

### Slide 4 / 14: Permasalahan & Celah Penelitian (`PROBLEMS` -> `PERMASALAHAN & CELAH PENELITIAN`)

- **Judul Template -> Judul Baru:** `PROBLEMS` -> **PERMASALAHAN & CELAH PENELITIAN**
- **Slot Layout Canva:** Visual besar di kiri + teks pembuka dan 2 kapsul bernomor (`01`, `02`) di kanan.
- **Poin Isi Slide (Siap Tempel ke Canva AI):**
  - **Pembuka (Kanan Atas):** Meskipun jaminan teoretis PBRS sudah dikenal, dampak nyatanya pada anggaran pelatihan terbatas sering tercampur dengan pemilihan *hyperparameter*.
  - **01 | Ketidakpastian PBRS di Anggaran Terbatas:**
    - Ng et al. (1999) membuktikan PBRS menjaga kebijakan optimal secara asimtotik bila $\Phi(s_{\text{terminal}}) = 0$ (Grześ, 2017).
    - Pada DQN, potensial awal berinteraksi dengan bobot awal jaringan ($Q_{\text{init}}$) sehingga dapat membantu atau justru menghambat belajar (Wiewiora, 2003; Gupta et al., 2023; Müller & Kudenko, 2025).
    - Park et al. (2025) menunjukkan *reward* padat berbasis potensial memperhalus *loss* DQN lebih kuat dibanding PPO.
  - **02 | Bias *Hyperparameter* & Kebocoran *Seed*:**
    - Peringkat algoritma sensitif terhadap *hyperparameter* (Henderson et al., 2018; Andrychowicz et al., 2021).
    - Di Optuna PPO, faktor $\gamma$ menyumbang `32%`-`38%` varians kinerja dibanding *learning rate* `3,9%` (Ito et al., 2026).
    - Celah penelitian: belum ada studi faktorial `2 X 2 X 2` yang memisahkan *seed* penalaan dari *seed* uji (Eimer et al., 2023) sambil mengisolasi interaksi `Reward X HPO` pada DQN dan PPO di `highway-env`.
- **Visual / Tabel / Gambar yang Ditambahkan:**
  - Minta Canva AI membuat diagram matriks celah penelitian sederhana di sisi kiri: 2 sumbu bertemu (`Faktor Reward: Original vs PBRS` X `Faktor Tuning: Fixed vs Optuna` di dalam `DQN` dan `PPO`), dengan sorotan di tengah bertuliskan `Evaluasi Murni pada Reward Asli + 20 Seed Uji Terpisah`.
- **Catatan Pembicara (Speaker Cue):**
  - Tekankan bahwa celah penelitian bukan sekadar "belum ada yang menggabungkan", melainkan dua mekanisme kausal: respons *off-policy* TD vs *on-policy* GAE terhadap PBRS, serta potensi bias dari setelan manual tetap.

---

### Slide 5 / 14: Landasan Teori Algoritma (`LITERARY REVIEWS` -> `LANDASAN TEORI: DQN VS PPO`)

- **Judul Template -> Judul Baru:** `LITERARY REVIEWS` -> **LANDASAN TEORI: DQN VS PPO**
- **Slot Layout Canva:** Pembuka + 2 kapsul bernomor (`01`, `02`) di kiri + area visual besar di kanan.
- **Poin Isi Slide (Siap Tempel ke Canva AI):**
  - **Pembuka (Kiri Atas):** Kedua algoritma diuji pada `stable-baselines3` 2.9.2 (*MlpPolicy*) dengan ruang observasi `(5, 5)` dan lima aksi diskret: `LANE_LEFT`, `IDLE`, `LANE_RIGHT`, `FASTER`, `SLOWER`.
  - **01 | DQN (*Off-Policy Value-Based*):**
    - Mempelajari nilai aksi $Q_\theta(s, a)$ menggunakan *Huber loss* (Mnih et al., 2015).
    - Menyimpan transisi di *replay buffer* dan mencuplik ulang acak dengan *target network* terpisah.
    - Eksplorasi diatur oleh *epsilon-greedy* yang meluruh bertahap.
  - **02 | PPO (*On-Policy Actor-Critic*):**
    - Mengumpulkan segmen *rollout* terbaru dari kebijakan aktif lalu memperbarui beberapa *epoch* (Schulman et al., 2017).
    - Memakai *Generalized Advantage Estimation* (GAE) dengan normalisasi *advantage*, *clipped surrogate* ($\varepsilon_{\text{clip}}$), dan bonus entropi.
    - A2C dikecualikan untuk menjaga anggaran desain `2 X 2 X 2`, bukan karena identik dengan PPO (Huang et al., 2022).
- **Visual / Tabel / Gambar yang Ditambahkan:**
  - Tabel ringkas **Perbandingan Mekanisme DQN vs PPO** di sisi kanan (5 baris):

| Aspek | DQN (`SB3 2.9.2`) | PPO (`SB3 2.9.2`) |
|---|---|---|
| Cara belajar | *Off-policy* (nilai $Q$) | *On-policy* (*actor-critic*) |
| Sumber data latih | Sampel ulang *replay buffer* | *Rollout* kebijakan aktif |
| Kontrol stabilitas | *Target network* + *Huber loss* | *Clipped surrogate* + normalisasi GAE |
| Penggerak eksplorasi | Peluruhan $\epsilon$-*greedy* | Kebijakan stokastik + *ent_coef* |
| Jalur masuk PBRS | Target TD 1-langkah + $Q_{\text{init}}$ | Sinyal GAE multi-langkah + varians |

- **Catatan Pembicara (Speaker Cue):**
  - Jika ditanya mengapa A2C tidak ikut, jelaskan bukti Huang et al. (2022): PPO bawaan (`n_epochs=10`, Adam, *clipping*, normalisasi) berbeda perilaku dari A2C; eksklusi murni demi batas komputasi `2 X 2 X 2`.

---

### Slide 6 / 14: Reward Asli & PBRS (`THEORETICAL FRAMEWORK` -> `REWARD ASLI & PBRS SPEED_HEADWAY_EXP`)

- **Judul Template -> Judul Baru:** `THEORETICAL FRAMEWORK` -> **REWARD ASLI & PBRS `speed_headway_exp`**
- **Slot Layout Canva:** Pembuka + 2 kapsul bernomor (`01`, `02`) di kiri + area visual besar di kanan.
- **Poin Isi Slide (Siap Tempel ke Canva AI):**
  - **Pembuka (Kiri Atas):** *Reward* asli `highway-env` 1.12.1 menggabungkan kecepatan (`0,4` pada `20`-`30` m/s), lajur kanan (`0,1`), dan tabrakan (`-1`), dinormalisasi ke `[0, 1]` dan dikali `on_road_reward`. Kode simulator dibiarkan utuh.
  - **01 | Potensial `speed_headway_exp`:**
    - Dibentuk murni dari matriks observasi `(5, 5)` tanpa menyentuh status tersembunyi simulator.
    - Menggabungkan keselarasan kecepatan ($\phi_{\text{speed}}$, target `30,0` m/s, $\sigma_v = 5,0$ m/s) dan jarak depan di lajur sama ($\phi_{\text{headway}}$, $d_0 = 30,0$ m).
    - Skala $\alpha = 0,5$, bobot seimbang $w_v = w_h = 0,5$, dan $b = 0,0$, menghasilkan rentang non-terminal $(0,0;\, 0,5]$.
  - **02 | Aturan Invariansi Episodik:**
    - Sinyal tambahan: $F(s_t, s_{t+1}) = \gamma_{\text{shaping}}\Phi(s_{t+1}) - \Phi(s_t)$ dengan $\gamma_{\text{shaping}} = \gamma$ agen (Ng et al., 1999).
    - Tabrakan (`terminated = True`): paksa $\Phi_{\text{next}} = 0,0$ agar agen tidak mendapat bonus penutup (Grześ, 2017).
    - Batas waktu `30` langkah (`truncated = True`): hitung $\Phi_{\text{next}}$ normal demi konsistensi *bootstrapping* (Kwiatkowski et al., 2025).
- **Visual / Tabel / Gambar yang Ditambahkan:**
  - Sisipkan [`docs/figures/ch3_pbrs_architecture.png`](figures/ch3_pbrs_architecture.png) di kanan atas.
  - Di bawah gambar, tampilkan kotak persamaan singkat:
    - $F(s_t, s_{t+1}) = \gamma \Phi(s_{t+1}) - \Phi(s_t)$
    - $R'(s_t, a_t, s_{t+1}) = R(s_t, a_t, s_{t+1}) + F(s_t, s_{t+1})$
- **Catatan Pembicara (Speaker Cue):**
  - Tegaskan bahwa pada kondisi *Original* dan seluruh sesi evaluasi akhir, *wrapper* PBRS dimatikan (*bypass*) sehingga semua model dinilai dengan *reward* asli yang sama.
  - Simpan detail lengkap 7 persamaan dekomposisi observasi di Slide Cadangan B1 bila penguji bertanya.

---

### Slide 7 / 14: Tujuan & Batasan (`OBJECTIVES` -> `RUMUSAN MASALAH, TUJUAN & BATASAN`)

- **Judul Template -> Judul Baru:** `OBJECTIVES` -> **RUMUSAN MASALAH, TUJUAN & BATASAN**
- **Slot Layout Canva:** Visual di kiri + blok pembuka dan 2 (diperluas jadi 4) poin bernomor di kanan.
- **Poin Isi Slide (Siap Tempel ke Canva AI):**
  - **Pembuka (Kanan Atas):** Penelitian mengevaluasi pengaruh utama PBRS, strategi *hyperparameter*, serta interaksi keduanya secara dua arah (eksploratori tanpa hipotesis formal berarah).
  - **4 Sasaran Penelitian (`RQ1`-`RQ4` sejajar 1-ke-1 dengan `RO1`-`RO4`):**
    - **01 | Efek Utama PBRS:** Mengukur selisih *return* asli, kecepatan, tabrakan, efisiensi sampel, dan stabilitas antar-*seed* antara PBRS dan *Original*.
    - **02 | Strategi *Fixed* vs Optuna:** Membandingkan kinerja akhir, keselamatan, varians, dan biaya komputasi antara konfigurasi tetap manual dan Optuna pada *seed* uji terpisah.
    - **03 | Interaksi `Reward X HPO`:** Menguji apakah dampak PBRS bergantung pada penggunaan setelan *Fixed* atau Optuna.
    - **04 | Moderasi DQN vs PPO:** Membandingkan perbedaan arah dan besaran seluruh efek di atas antara *off-policy* DQN dan *on-policy* PPO.
- **Visual / Tabel / Gambar yang Ditambahkan:**
  - Di sisi kiri, tampilkan kartu **6 Batasan Masalah** dalam poin ringkas:
    1. Algoritma: hanya vanilla DQN dan PPO (`SB3 2.9.2`); A2C, Double/Dueling DQN, dan PER tidak disertakan.
    2. Simulator: hanya `highway-fast-v0` (`5` Hz, `3` lajur, `20` mobil, `30` detik).
    3. Konstanta PBRS dibekukan di luar pencarian Optuna (Özkaya & Gauger, 2026).
    4. Pelatihan Optuna memakai anggaran pencuplikan terbatas (terpisah dari `20` *seed* uji).
    5. Unit analisis adalah *random seed* independen, bukan episode uji berulang.
    6. Simulasi 2D tidak dapat diklaim sebagai bukti keselamatan mobil otonom di dunia nyata.
- **Catatan Pembicara (Speaker Cue):**
  - Sesuai keputusan `P1-05`, jangan menampilkan daftar hipotesis formal (`H1`-`H4`) di slide; sajikan keempat perbandingan penelitian secara netral tanpa asumsi pemenang awal.

---

### Slide 8 / 14: Rancangan Faktorial (`HYPOTHESIS` -> `RANCANGAN EKSPERIMEN FAKTORIAL 2 X 2 X 2`)

- **Judul Template -> Judul Baru:** `HYPOTHESIS` -> **RANCANGAN EKSPERIMEN FAKTORIAL `2 X 2 X 2`** *(wajib ubah judul slide)*
- **Slot Layout Canva:** 2 blok teks di kiri + area visual besar di kanan.
- **Poin Isi Slide (Siap Tempel ke Canva AI):**
  - **Blok Kiri 1 (Pendekatan Form 4 STMIK LIKMI):**
    - Penelitian ini adalah studi eksperimental komparatif antar-algoritma (`THESIS_GUIDE_2025.md` Bentuk 4).
    - Karena bukan pembangunan aplikasi pengguna akhir, alur SDLC (Waterfall/Scrum), *Use Case*, dan ERD digantikan oleh rancangan eksperimen terkendali dan uji pendahuluan terukur.
  - **Blok Kiri 2 (Empat Perbandingan Terencana):**
    - **Efek Utama PBRS:** (`E02 - E01`), (`E04 - E03`), (`E06 - E05`), (`E08 - E07`).
    - **Efek Utama HPO:** (`E03 - E01`), (`E04 - E02`), (`E07 - E05`), (`E08 - E06`).
    - **Interaksi `Reward X HPO` (*Difference-in-Differences*):** `(E04 - E03) - (E02 - E01)` untuk DQN dan `(E08 - E07) - (E06 - E05)` untuk PPO.
    - **Moderasi Algoritma:** membandingkan ketiga kontras di atas antara DQN dan PPO.
- **Visual / Tabel / Gambar yang Ditambahkan:**
  - Tabel ringkas **Matriks 8 Kondisi Utama (`E01`-`E08`, Tabel 3)** di sisi kanan:

| Algoritma & *Reward* | Jalur *Fixed* Manual | Jalur Optuna HPO |
|---|---|---|
| **DQN \| *Original*** | `E01` (`dqn_fixed.yaml`) | `E03` (Studi Optuna 1) |
| **DQN \| PBRS** | `E02` (`dqn_fixed.yaml` + PBRS) | `E04` (Studi Optuna 2) |
| **PPO \| *Original*** | `E05` (`ppo_fixed.yaml`) | `E07` (Studi Optuna 3) |
| **PPO \| PBRS** | `E06` (`ppo_fixed.yaml` + PBRS) | `E08` (Studi Optuna 4) |

  - Catatan di bawah tabel: **Status seluruh sel `E01`-`E08`: Fase 5 (Belum Dieksekusi).** Varian lingkungan bukan faktor ke-4 karena berbeda di 5 parameter fisik sekaligus.
- **Catatan Pembicara (Speaker Cue):**
  - Jelaskan alasan Form 4 (`P1-06`) secara proaktif di sini jika penguji biasa menanyakan UML/ERD.
  - Bedakan tegas antara desain faktorial `2 X 2 X 2` (`8` sel eksperimen) dengan matriks observasi kinematika `(5, 5)` (`5` kendaraan X `5` fitur).
  - Ingat juga bahwa `E01`-`E08` berjalan paralel secara independen, bukan berurutan, dan seluruhnya masih berstatus belum dieksekusi.

---

### Slide 9 / 14: Metodologi & Strategi Tuning (`METHODOLOGY` -> `ALUR EKSPERIMEN & STRATEGI HYPERPARAMETER`)

- **Judul Template -> Judul Baru:** `METHODOLOGY` -> **ALUR EKSPERIMEN & STRATEGI *HYPERPARAMETER***
- **Slot Layout Canva:** Pembuka + 2 kapsul bernomor (`01`, `02`) di kiri + area visual besar di kanan.
- **Poin Isi Slide (Siap Tempel ke Canva AI):**
  - **Pembuka (Kiri Atas):** Perbandingan *Fixed* terhadap Optuna menguji dua alur kerja pemilihan konfigurasi pada anggaran interaksi yang sama (`100.000` langkah per *seed* uji), bukan mengklaim pencapaian optimal global.
  - **01 | Jalur *Fixed* Manual (Hasil Kalibrasi `P2`):**
    - `DQN T3`: `lr = 3e-4`, `gamma = 0,95`, `net = [128, 128]`, `buffer = 50.000`, `learning_starts = 1.000`, `train_freq = 1`, `gradient_steps = 1`, `eps_frac = 0,35`.
    - `PPO T2`: `lr = 3e-4`, `gamma = 0,95`, `net = [128, 128]`, `n_steps = 256` (`n_envs = 4`), `ent_coef = 0,01`, `clip = 0,2`.
    - Parameter dijaga persis sama untuk *Original* dan PBRS (`E01 = E02`, `E05 = E06`).
  - **02 | Jalur Optuna HPO (4 Studi Independen):**
    - *Sampler*: `TPESampler(seed = 42)`; pemangkas: `MedianPruner`.
    - Objektif: *mean raw return* tanpa *shaping* pada *validation seeds* `300`-`319` (`option_a_raw_return`).
    - Nilai `gamma` kandidat disalin otomatis ke `gamma_shaping`; konstanta PBRS tetap dikunci di luar pencarian.
- **Visual / Tabel / Gambar yang Ditambahkan:**
  - Sisipkan diagram arsitektur dua tingkat [`docs/figures/variation_d_two_level_architecture.png`](figures/variation_d_two_level_architecture.png) di sisi kanan.
  - Tambahkan keterangan kecil di bawah gambar: *"Catatan sinkronisasi Pass 3: evaluasi akhir diperbarui dari `5000-5029` menjadi `6000-6029` terpisah dari `5000-5019`, dan Optuna diperkuat ke `30 trial X 2 seed [200, 201]` dengan `gradient_steps = 1`."*
- **Catatan Pembicara (Speaker Cue):**
  - Bila penguji menanyakan kesetaraan `gradient_steps` (`1` di Fixed vs `4` di HPO awal pada berkas UAS) atau `buffer_size` `{50k,100k,200k}` di Tabel 19 vs teks `3.8`, jelaskan dengan tenang bahwa temuan itu sudah diaudit dan diselaraskan pada Pass 2-3 (`gradient_steps = 1`, `buffer_size {10k,20k,50k}`, `ent_coef >= 1e-3`, `30 X 2` *seed* `[200, 201]`, warmup `60%`) sebelum eksperimen utama dijalankan.

---

### Slide 10 / 14: Studi Pendahuluan & Seleksi Env (`IMPLEMENTATION` -> `STUDI PENDAHULUAN P1-P6 & SELEKSI LINGKUNGAN`)

- **Judul Template -> Judul Baru:** `IMPLEMENTATION` -> **STUDI PENDAHULUAN (`P1`-`P6`) & SELEKSI LINGKUNGAN**
- **Slot Layout Canva:** Visual di kiri + pembuka dan 3 kapsul bernomor (`01`, `02`, `03`) di kanan.
- **Poin Isi Slide (Siap Tempel ke Canva AI):**
  - **Pembuka (Kanan Atas):** Seluruh pilihan lingkungan, konfigurasi tetap, *wrapper* PBRS, dan integrasi sistem diuji lebih dulu pada *seed* pendahuluan `100`-`103` dan evaluasi `4000`-`4009`.
  - **01 | `P1`-`P2`: *Baseline* & Kalibrasi Manual:**
    - `P1`: Setelan bawaan SB3 gagal (`DQN` tabrakan `100%` di `6,39`; `PPO` pasif `100% SLOWER` di `20,03` m/s).
    - `P2`: Kalibrasi memilih `DQN T3` (`16,7%` tabrakan) dan `PPO T2` (`3,3%` tabrakan, `0,17` pindah lajur/ep).
  - **02 | `P3`-`P4`: Audit PBRS & Uji Alur Optuna:**
    - `P3`: Galat penjumlahan `r_env + f_shaping` = `0,0`; $\Phi_{\text{terminal}} = 0$; rasio *shaping* per episode `2,93%`-`4,44%`.
    - `P4`: Validasi `4` studi SQLite (`5` *trial* X `12k`), mengungkap perlunya batas bawah `ent_coef >= 1e-3` pada PPO agar tidak terjebak di `21,12` (*SLOWER*).
  - **03 | `P5`-`P6`: Seleksi Lingkungan & Integrasi:**
    - `P5`: Mengunci `highway-fast-v0` (`10,35x`-`11,16x` lebih cepat sambil mempertahankan interaksi dekat `34,6%` DQN / `18,7%` PPO).
    - `P6`: Uji end-to-end 8 kondisi (`seed 103`, `4.000` langkah) memverifikasi paritas evaluasi `0,00e+00`, berlanjut ke verifikasi `53/53` uji otomatis `pytest` (`7 Desember 2026`).
- **Visual / Tabel / Gambar yang Ditambahkan:**
  - Di sisi kiri, tampilkan tabel ringkas **Perbandingan `Pilot P5`: `highway-v0` vs `highway-fast-v0`**:

| Aspek (`24` kunci lain identik) | `highway-v0` | `highway-fast-v0` (Dipilih) |
|---|---|---|
| Fisika / Lajur / Mobil / Durasi / Spasi | `15 Hz` / `4` / `50` / `40 s` / `2,0` | `5 Hz` / `3` / `20` / `30 s` / `1,5` |
| Kecepatan DQN (`10k` P5, 2-paralel) | `6,72` langkah/dtk (`1.488,0 s`) | `69,58` langkah/dtk (`143,7 s`, **`10,35x`**) |
| Kecepatan PPO (`10k` P5, 2-paralel) | `5,47` langkah/dtk (`1.828,2 s`) | `61,07` langkah/dtk (`163,8 s`, **`11,16x`**) |
| Proyeksi Option B (`N=20`, setara 2-paralel) | `~457,4` jam (`~19,1` hari non-stop) | `~42,5` jam (`~46,9` jam pada `30 X 2` HPO) |

- **Catatan Pembicara (Speaker Cue):**
  - Tegaskan aturan `P1-16`: `P6` membuktikan jalur kode terhubung utuh, sementara penguncian final pra-Fase-5 menunggu selesainya uji ulang mini `pilot_v2/` (`R4-01`, `R4-02`) di PC utama.
  - Jangan lupa membedakan angka `highway-v0` pada proyeksi sepadan Option B (`~457,4` jam) dengan skenario lama `N=5-10` di PDF UAS (`136,4`-`228,6` jam).

---

### Slide 11 / 14: Hasil Studi Pendahuluan (`RESULTS` -> `HASIL STUDI PENDAHULUAN [PILOT P1-P3]`)

- **Judul Template -> Judul Baru:** `RESULTS` -> **HASIL STUDI PENDAHULUAN [PILOT P1-P3]** *(wajib beri label Pilot)*
- **Slot Layout Canva:** 2 blok penjelasan di kiri + grafik batang berkelompok besar di kanan.
- **Poin Isi Slide (Siap Tempel ke Canva AI):**
  - **Blok Kiri Atas (Temuan Awal di Horizon `20.000` Langkah):**
    - Pada DQN, kalibrasi `P2` mengangkat tingkat keberhasilan dari `0,0%` (`6,39` *return*) menjadi `83,3%` (`19,85` *return*), dan `P3` PBRS mencatat `90,0%` (`21,77` *return*, `10,0%` tabrakan).
    - Pada PPO, `P1` dan `P2 T1` mencetak `100,0%` aman lewat aksi pasif `100% SLOWER`; `P2 T2` memunculkan manuver lajur (`0,17`/ep, keberhasilan `96,7%`), dan `P3` PBRS mencapai `21,38` (`100,0%` aman).
  - **Blok Kiri Bawah (Catatan Audit & Pembacaan Kritis):**
    - Seluruh angka ini berasal dari **2-3 *seed* pilot (`20k` langkah)**, bukan bukti kesimpulan akhir `20` *seed* (`100k` langkah).
    - Rekonsiliasi *checkpoint* akhir `P2` (`behavior_*.json` pasca-perbaikan bug *callback* `P6`) memberi rata-rata `DQN T2 = 20,32` (`23,3%` tabrakan, `2,27` pindah lajur) vs `DQN T3 = 19,96` (`16,7%` tabrakan, `0,50` pindah lajur), sehingga pilihan `DQN T3` tetap unggul dalam keselamatan dan stabilitas manuver.
- **Visual / Tabel / Gambar yang Ditambahkan:**
  - Buat **Grafik Batang Berkelompok (`Grouped Bar Chart`)** di Canva memakai data persis `P1`-`P3` berikut:
    - **Series 1 (`Mean Return Asli`, rentang 0-25):**
      - `Kebijakan Acak`: `8,14`
      - `P1 DQN Default`: `6,39`
      - `P2 DQN T3 (Fixed)`: `19,85`
      - `P3 DQN PBRS`: `21,77`
      - `P1 PPO Default`: `21,32`
      - `P2 PPO T2 (Fixed)`: `21,27`
      - `P3 PPO PBRS`: `21,38`
    - **Series 2 (`Tingkat Keberhasilan (%)`, tampilkan di label data atau grafik pendamping 0-100%):**
      - `Kebijakan Acak`: `0,0%` | `P1 DQN`: `0,0%` | `P2 DQN T3`: `83,3%` | `P3 DQN PBRS`: `90,0%` | `P1 PPO`: `100,0%` | `P2 PPO T2`: `96,7%` | `P3 PPO PBRS`: `100,0%`
    - *(Jika Canva memakai satu sumbu Y 0-25, tampilkan Series 1 = `Mean Return Asli` dan Series 2 = `Success Score (Success Rate X 0,25 -> skala 0-25)`, ATAU tampilkan satu seri batang `Mean Return Asli` dengan angka `% Sukses` di atas setiap batang agar pembaca tidak salah mengira satuannya.)*
- **Catatan Pembicara (Speaker Cue):**
  - Jelaskan perbedaan `19,85` (`eval_summary.csv` di Tabel 8 UAS) vs `19,96` (`checkpoints/final` di audit `P1-13`): itu terjadi sebelum perbaikan bug urutan evaluasi akhir `P6`, dan di kedua metode `DQN T3` tetap memiliki tingkat tabrakan terendah (`16,7%`).

---

### Slide 12 / 14: Evaluasi & Analisis Statistik (`CONCLUSION` -> `PROTOKOL EVALUASI, METRIK & STATISTIK`)

- **Judul Template -> Judul Baru:** `CONCLUSION` -> **PROTOKOL EVALUASI, METRIK & ANALISIS STATISTIK** *(wajib ubah judul slide)*
- **Slot Layout Canva:** 2 blok teks di kiri + area visual besar di kanan.
- **Poin Isi Slide (Siap Tempel ke Canva AI):**
  - **Blok Kiri Atas (Aturan Penilaian Adil):**
    - Evaluasi akhir deterministik (`deterministic = True`) tanpa *wrapper* PBRS, sehingga setiap kondisi dinilai murni pada *reward* asli.
    - Pemisahan tegas *training seed* vs *evaluation episode*: `30` episode evaluasi dirata-ratakan menjadi `1` skor per *seed* uji, baru dibandingkan lintas `20` *seed* (`1000`-`1019`).
  - **Blok Kiri Bawah (Analisis *Estimation-First*):**
    - Setiap kondisi menyajikan seluruh `20` nilai per *seed*, *Mean*, *SD*, *Median*, *IQR*, dan *Interquartile Mean* (**IQM**; Agarwal et al., 2021).
    - Ketidakpastian diukur dengan *non-parametric percentile bootstrap* `95%` (`10.000` ulangan independen, `seed = 42`), termasuk pada selisih kontras dan *Difference-in-Differences* (`DiD`), tanpa ANOVA parametrik atau paksaan *p-value*.
- **Visual / Tabel / Gambar yang Ditambahkan:**
  - Di sisi kanan, tampilkan **Tabel 5 Dimensi Metrik Evaluasi** plus strip **Partisi *Random Seed* Terpisah**:

| Dimensi | Metrik Kunci & Ketentuan Teknis |
|---|---|
| **Kinerja Berkendara** | *Mean raw return* ($R_{\text{env}}$) dan *step-weighted mean speed* (m/s) |
| **Keselamatan** | *Collision rate*, *success rate* (30 langkah), *off-road* (`0` struktural), *survival steps* |
| **Efisiensi Belajar** | Kurva 10 titik, *Normalized AUC* (rentang `90.000`: `10k`-`100k`), *timesteps-to-threshold* ($\tau_c \le 0,10$, 2X beruntun; $\tau_R$ dinaikkan ke `23,0` dari `20,0` pasca-temuan pasif `SLOWER` `22,02`) |
| **Stabilitas** | *Mean*, *SD*, *Median*, *IQR*, *IQM*, dan *percentile bootstrap CI 95%* |
| **Komputasi & Gagal** | Waktu latih & HPO nyata (`wall-clock`), langkah/dtk; *seed* `NaN` dilaporkan apa adanya, tidak diganti diam-diam |

  - Strip bawah tabel: `Pilot: 100-103 / 4000-4009` | `Optuna HPO: [200, 201] / 300-319` | `Uji Utama: 1000-1019` | `Kurva: 5000-5019` | `Evaluasi Akhir: 6000-6029`.
- **Catatan Pembicara (Speaker Cue):**
  - Sampaikan tiga klarifikasi audit `P1-17` sampai `P1-20`: `Normalized AUC` membagi luas kurva dengan lebar `90.000` (`10k`-`100k`), metode *bootstrap* adalah *percentile bootstrap* independen `seed = 42` (bukan *stratified* multi-tugas), dan pasca-UAS ambang `tau_R` dinaikkan ke `23,0` (cadangan `22,5`) serta *seed* evaluasi akhir dipisah ke `6000`-`6029`.

---

### Slide 13 / 14: Kontribusi, Batasan & Jadwal (`RECOMMENDATION` -> `KONTRIBUSI, BATASAN & JADWAL EKSEKUSI`)

- **Judul Template -> Judul Baru:** `RECOMMENDATION` -> **KONTRIBUSI, BATASAN & JADWAL EKSEKUSI** *(wajib ubah judul slide)*
- **Slot Layout Canva:** Visual besar di kiri + 2 blok teks di kanan.
- **Poin Isi Slide (Siap Tempel ke Canva AI):**
  - **Blok Kanan Atas (Kontribusi yang Diharapkan):**
    - **Empiris:** Bukti terukur tentang kapan PBRS membantu, netral, atau membebani DQN vs PPO, serta apakah pengaruhnya bergantung pada strategi *Fixed* vs Optuna.
    - **Metodologis:** *Pipeline* eksperimen yang memisahkan `r_env`, `f_shaping`, dan `r_train`, memisahkan *seed* penalaan dan pengujian, serta mencatat seluruh versi pustaka.
  - **Blok Kanan Bawah (Batasan Tegas yang Dijaga):**
    - Temuan berlaku khusus pada `highway-fast-v0` dan `SB3 2.9.2` dengan `speed_headway_exp` (`alpha = 0,5`, `bias = 0,0`), tidak diklaim setara dengan `highway-v0`.
    - Optuna mencari di ruang terbatas dengan anggaran terukur, bukan bukti optimalitas global.
    - Simulasi kinematika 2D tidak menggantikan validasi keselamatan kendaraan otonom nyata.
- **Visual / Tabel / Gambar yang Ditambahkan:**
  - Di sisi kiri, buat **Jadwal Eksekusi Bertahap di PC Utama (`Ryzen 3 3100`, 2-Paralel)**:
    1. **Langkah 1 (Pra-Fase-5):** Uji ulang mini `pilot_v2/` (`R4-01`, `R4-02`, opsional probe `100k` `R4-03` = `~1,4` jam) + kunci tag Git `Stage 5.1`.
    2. **Langkah 2 (`4` Studi Optuna):** `30` *trial* X `2` *seed* `[200, 201]` X `25k` (`~13,2` jam 2-paralel, dapat dijeda per 10 *trial* via SQLite).
    3. **Langkah 3 (`160` Model Utama):** `4` *batch* X `5` *seed* (`40` model = `~8,3` jam/batch; total `~33,1` jam 2-paralel).
    4. **Langkah 4 (Evaluasi Akhir & Penulisan):** Evaluasi `6000`-`6029` (`~0,7` jam) + analisis & penulisan Bab IV-V menuju **Sidang Akhir Maret 2027** (Total terukur `~46,9` jam 2-paralel / `~65,4` jam solo).
- **Catatan Pembicara (Speaker Cue):**
  - Pastikan membedakan waktu *wall-clock* 2-paralel (`~42,5` jam desain awal / `~46,9` jam pasca-peningkatan `30 X 2` *seed* HPO) dengan waktu solo 1 pekerjaan (`~59,2`-`65,4` jam), dan tekankan bahwa `8`-`10` sesi kerja di PC rumah pasca-UAS sangat realistis sebelum Maret 2027.

---

### Slide 14 / 14: Penutup (`THANK YOU SO MUCH!` -> `TERIMA KASIH & TANYA JAWAB`)

- **Judul Template -> Judul Baru:** `THANK YOU SO MUCH!` -> **TERIMA KASIH**
- **Slot Layout Canva:** Teks besar di tengah + kapsul nama di bawah + info footer.
- **Poin Isi Slide (Siap Tempel ke Canva AI):**
  - Judul besar: **TERIMA KASIH**
  - Kapsul tengah: **Edgi Axel Limandibrata | 2023130007 | Sesi Tanya Jawab**
  - Baris footer: `STMIK LIKMI Bandung` | `Evaluasi PBRS pada DQN dan PPO dalam Gymnasium HighwayEnv` | `8 Desember 2026`
- **Visual / Tabel / Gambar yang Ditambahkan:**
  - Biarkan bersih dan minimalis seperti template agar mudah transisi ke sesi tanya jawab (atau ke Slide Cadangan B1-B2 jika penguji meminta detail matematika).
- **Catatan Pembicara (Speaker Cue):**
  - Tutup ringkas: "Sekian pemaparan rancangan metodologi dan hasil studi pendahuluan. Silakan Bapak/Ibu penguji menyampaikan pertanyaan atau masukan untuk penyempurnaan sebelum eksperimen utama dijalankan."

---

## 3. Slide Cadangan Opsional (Untuk Sesi Tanya Jawab)

Siapkan dua slide tambahan tersembunyi di akhir dek Canva jika penguji meminta verifikasi rumus PBRS atau menanyakan detail audit pasca-pengumpulan UAS.

### Slide Cadangan B1: Detail Matematika `speed_headway_exp` & Diagnostik `Pilot P3`

- **Rumus pemulihan dari matriks observasi `(5, 5)` ternormalisasi:**
  - Kecepatan ego: $v_x = 80,0 \cdot o_{0,3}$, $v_y = 80,0 \cdot o_{0,4}$, $v_{\text{ego}} = \text{clip}(\sqrt{v_x^2 + v_y^2},\, 0,0,\, 40,0)$ m/s.
  - Komponen kecepatan: $\phi_{\text{speed}}(o) = \exp\!\left(-\frac{(v_{\text{ego}} - 30,0)^2}{2 \cdot 5,0^2}\right) \in [\exp(-18),\, 1,0]$.
  - Posisi tetangga ($i = 1..4$): $\Delta x_i = 200,0 \cdot o_{i,1}$ m, $\Delta y_i = 12,0 \cdot o_{i,2}$ m (untuk $L = 3$ lajur).
  - Kendaraan depan di lajur sama: $I_{\text{front}} = \{i : o_{i,0} > 0,5 \land \Delta x_i > 0 \land |\Delta y_i| < 2,0\text{ m}\}$, $d_{\text{front}} = \min \Delta x_i$.
  - Komponen jarak aman: $\phi_{\text{headway}}(o) = 1 - \exp(-\max(d_{\text{front}}, 0)/30,0)$ jika ada kendaraan depan, atau `1,0` jika lajur kosong.
  - Potensial total: $\Phi(o) = 0,5 \cdot (0,5\,\phi_{\text{speed}} + 0,5\,\phi_{\text{headway}}) + 0,0 \in (0,0;\, 0,5]$.
- **Bukti Diagnostik `Pilot P3` (Terukur per langkah):**
  - Galat penjumlahan `r_train == r_env + f_shaping`: `0,0` pada evaluasi langsung (`<= 2,84e-14` pada rekap episode).
  - Kenapa rasio episode kecil (`2,93%`-`4,44%`)? Karena penjumlahan langkah saling menghapus (*telescoping*), sedangkan per langkah `SD(f_shaping)` tercatat `0,0254`-`0,0290` pada DQN (ekstrem `-0,204` sampai `+0,128`) dan `0,0194`-`0,0195` pada PPO (`-0,126` sampai `+0,023`).
  - Uji `Q_init` awal DQN (`Müller & Kudenko, 2025`): `Q_init = -0,0740` (`SD = 0,0895`) vs `Phi = 0,2778` dan `r_env = 0,7408/langkah`; tidak membalik preferensi langkah aman.
  - Uji oklusi 4 tetangga terdekat: terjadi di `4,15%`-`6,00%` langkah dengan selisih nilai $\Phi$ rata-rata hanya `0,00028`-`0,00043` karena kendaraan yang tergeser berada di jarak jauh.

### Slide Cadangan B2: Peta Sinkronisasi Audit Pasca-Pengumpulan UAS (Pass 1-4)

- **Tujuan:** Menjawab transparan jika penguji membandingkan berkas PDF UAS 4 Desember 2026 dengan rencana eksekusi Fase 5 terkini.
- **Tabel Ringkas Pembaruan Terkendali:**

| Kode | Posisi di Berkas UAS | Temuan & Perbaikan Terkendali (Pass 2-3, Sudah Masuk Kode) |
|---|---|---|
| `P1-08` / `M2-02` | `§3.8` (`gradient_steps = 4`) | Disetarakan menjadi `gradient_steps = 1` dan `train_freq` `{1, 2, 4}` agar UTD Optuna DQN tidak `4x` lebih besar dari *Fixed* DQN. |
| `P1-11` | `Tabel 19` (`50k-200k`) vs teks `§3.8` (`10k-50k`) | `Tabel 19` memakai ruang `Pilot P4` lama; konfigurasi aktif utama memakai `{10.000; 20.000; 50.000}` agar *eviction* bekerja di `25k`. |
| `P1-12` / `M2-03` | `§3.8` (`40 X 1 seed 200`, warmup `40%`) | Ditingkatkan menjadi `30 trial X 2 seed [200, 201]` dan warmup `60%` (`15k`) untuk mengurangi *overfitting* satu *seed* dan pemangkasan dini `learning_starts = 5.000`. |
| `M2-04` | Temuan `P4_PPO` (`ent_coef.low = 1e-5`) | `4/5` *trial* PPO terjebak identik di `21,12` (`100% SLOWER`); batas bawah dinaikkan ke `1e-3` (`[1e-3, 0,05]`). |
| `P1-13` | `Tabel 8` (`DQN T2` `19,35` vs `T3` `19,85`) | Tabel mencampur evaluasi sebelum `train()` akhir dengan pindah lajur sesudah `train()`. Pada bobot akhir konsisten: `T2 = 20,32` (`23,3%` tabrakan) vs `T3 = 19,96` (`16,7%` tabrakan); `T3` tetap unggul keselamatan. |
| `P1-17` / `M2-05` | `Tabel 21` (`5000-5019` di dalam `5000-5029`) | Evaluasi berkala (`5000-5019`, `20` ep) dan evaluasi akhir (`6000-6029`, `30` ep) sudah dipisah total di `src/evaluate.py --seed-set final`. |
| `P1-19` / `M2-01` | `Tabel 22` (`tau_R >= 20,0`) | Kebijakan pasif `100% SLOWER` mencetak `20,77`-`21,32` (`22,02` di lajur kanan); `tau_R` dinaikkan ke `23,0` (cadangan `22,5`). |
| `P1-20` / `M2-07` | `§2.1.2` ("berstratifikasi") & `seed` RNG | Ditegaskan sebagai *percentile bootstrap* independen `10.000` ulangan (`seed = 42` aktif di kode), bukan *stratified* multi-tugas. |

---

## 4. Ringkasan Rasional Teknis Keputusan Utama (Cheat-Sheet 1 Halaman)

1. **Mengapa memilih `highway-fast-v0`?**
   - Memangkas waktu uji `10,35x` (DQN) dan `11,16x` (PPO) sehingga `160` model `100k` + `4` studi HPO muat dalam `~46,9` jam (2-paralel) vs `~457,4` jam di `highway-v0`, sambil tetap mempertahankan kemacetan aktif (`close_following_fraction` `34,6%` DQN, `18,7%` PPO). Kesetaraan angka dengan `highway-v0` ditolak secara eksplisit.
2. **Mengapa memilih `speed_headway_exp` dan menolkan $\Phi$ saat tabrakan?**
   - Mengukur hanya kecepatan aman (`30` m/s) dan jarak depan di lajur sama dari matriks `(5, 5)` yang juga dilihat agen (konsisten dengan sifat Markov observasi). Menolkan $\Phi(s_{\text{terminal}}) = 0$ wajib pada tugas episodik agar tabrakan dini tidak mengubah panjang horizon efektif dan tidak menerima hadiah penutup positif (Grześ, 2017).
3. **Mengapa membandingkan *Fixed* dan Optuna secara terpisah per sel?**
   - *Fixed* menjaga parameter identik antara *Original* dan PBRS (`E01 = E02`, `E05 = E06`) untuk mengisolasi efek PBRS murni. Optuna memberi setiap kombinasi algoritma-reward kesempatan beradaptasi secara adil memakai anggaran uji yang sama dan dinilai hanya pada *reward* asli tanpa *shaping* agar tidak menipu objektif.
4. **Mengapa evaluasi wajib tanpa *shaping* dan unit analisisnya `seed`, bukan `episode`?**
   - *Shaping* hanya alat bantu saat pelatihan; kualitas kebijakan tetap harus diukur pada sasaran tugas asli (`R_env`). Sementara itu, `30` episode uji berasal dari satu bobot model terlatih yang sama sehingga saling berkorelasi; hanya inisialisasi pelatihan independen (`20` *seed* berbeda) yang sah sebagai satuan sampel statistik (Colas et al., 2018).
5. **Mengapa memakai IQM dan *percentile bootstrap* 95% alih-alih ANOVA parametrik?**
   - Distribusi hasil deep RL pada `20` *seed* sering miring (*skewed*) atau memiliki nilai ekstrem (*outlier*). IQM memangkas 25% ekor ekstrem atas dan bawah agar pusat sebaran stabil, sementara *percentile bootstrap* (`10.000` ulangan) tidak menuntut asumsi normalitas maupun homogenitas varians (Agarwal et al., 2021).

---

## 5. Bank Pertanyaan Penguji & Jawaban Berbasis Bukti (`20` Tanya-Jawab Inti)

> **Catatan Sinkronisasi:** Kedua puluh tanya-jawab inti di bawah terintegrasi bersama perluasan lengkap **`54` tanya-jawab (`27` kategori sidang)** dan **`84` interupsi per slide (`6` interupsi pada setiap Slide `1`-`14`)** di aplikasi latihan luring [`docs/thesis_defense_trainer.html`](thesis_defense_trainer.html) Track 3.

### Kelompok A: Metodologi & Desain Eksperimen (`Q1`-`Q5`)

1. **Q1: Mengapa skripsi Informatika ini tidak memakai Waterfall/Scrum, Use Case, atau ERD?**
   - **Jawaban:** Berdasarkan Buku Pedoman Tugas Akhir STMIK LIKMI 2025 Subbab 1.4 Bentuk 4, penelitian ini termasuk kajian analitis komparatif antar-algoritma, bukan pengembangan sistem informasi berbasis pengguna. Karena seluruh pelatihan dan evaluasi dijalankan lewat baris perintah (*CLI*), pemodelan digantikan oleh rancangan faktorial `2 X 2 X 2`, diagram alur eksperimen, dan enam studi pendahuluan terukur.

2. **Q2: Mengapa A2C tidak diikutsertakan padahal ada di Stable-Baselines3?**
   - **Jawaban:** Menyertakan A2C menambah kondisi utama dari `8` menjadi `12` sel plus `2` studi HPO tambahan yang melampaui anggaran waktu komputasi. Penolakan A2C bukan karena menganggap PPO identik dengan A2C: Huang et al. (2022) membuktikan kesetaraan hanya muncul jika PPO dimatikan fitur *clipping*, normalisasi *advantage*, serta diturunkan menjadi `1` *epoch* `RMSprop` tanpa *minibatch*.

3. **Q3: Mengapa varian lingkungan `highway-v0` vs `highway-fast-v0` tidak dijadikan faktor ke-4?**
   - **Jawaban:** Pemeriksaan kode sumber `highway-env 1.12.1` membuktikan keduanya berbeda sekaligus di lima parameter: `simulation_frequency` (`15` vs `5` Hz), `lanes_count` (`4` vs `3`), `vehicles_count` (`50` vs `20`), `duration` (`40` vs `30` detik), dan `ego_spacing` (`2,0` vs `1,5`). Menjadikannya faktor ke-4 akan mencampur efek biaya komputasi dengan perbedaan tingkat kepadatan lalu lintas serta menggandakan beban uji ke `16` sel (`~457` jam di `highway-v0`).

4. **Q4: Mengapa tidak ada daftar hipotesis formal (`H1`-`H4`) berarah?**
   - **Jawaban:** Literatur menunjukkan hasil yang bertentangan secara teoretis dan empiris: PBRS menjamin invariansi asimtotik (Ng et al., 1999), tetapi pada anggaran terbatas bisa netral atau merugikan bergantung pada $Q_{\text{init}}$ dan *bootstrapping* (Gupta et al., 2023; Müller & Kudenko, 2025). Agar analisis Bab IV tidak bias konfirmasi, penelitian membingkai empat perbandingan dua arah secara netral langsung dari `RQ1`-`RQ4`.

5. **Q5: Mengapa parameter di kondisi *Fixed* harus berbeda antara DQN dan PPO, bukan disamakan angkanya?**
   - **Jawaban:** DQN (*off-policy* memakai *replay buffer*, `learning_starts`, `target_update_interval`, dan peluruhan $\epsilon$) memiliki mekanisme optimasi yang berbeda total dengan PPO (*on-policy* memakai `n_steps`, `n_epochs`, `gae_lambda`, `clip_range`, dan `ent_coef`). Menyamakan parameter yang sama-sama ada tetap dilakukan bila masuk akal (`lr = 3e-4`, `gamma = 0,95`, `net_arch = [128, 128]`, `batch_size = 64`), sedangkan parameter khas tiap algoritma dikalibrasi adil di `Pilot P2`.

### Kelompok B: Matematika PBRS & Lingkungan `HighwayEnv` (`Q6`-`Q10`)

6. **Q6: Kalau Ng et al. (1999) sudah membuktikan kebijakan optimal tidak berubah, untuk apa diuji lagi?**
   - **Jawaban:** Teorema Ng et al. (1999) berlaku pada batas konvergensi tak terhingga (*asymptotic*). Pada jaringan saraf dengan anggaran terbatas (`100.000` langkah), PBRS menggeser nilai target awal secara berbeda pada DQN dibanding PPO (Wiewiora, 2003; Müller & Kudenko, 2025; Park et al., 2025), sehingga kecepatan belajar dan stabilitas akhirnya tetap merupakan pertanyaan empiris yang belum terjawab.

7. **Q7: Mengapa potensial pada keadaan tabrakan (`terminated = True`) wajib dinolkan, sedangkan batas waktu `30` detik (`truncated = True`) tidak?**
   - **Jawaban:** Grześ (2017) membuktikan pada tugas episodik bahwa jika keadaan terminal memiliki nilai potensial $\Phi(s_T) \neq 0$, jumlah sinyal *shaping* menyisakan konstanta tergantung panjang episode sehingga merusak invariansi kebijakan. Penolan $\Phi_{\text{next}} = 0$ saat tabrakan menghasilkan $F = -\Phi(s_t) \le 0$ sebagai penalti bersih, sedangkan pada `truncated = True` episode belum berakhir secara fisik sehingga nilai kelanjutan tetap dihitung untuk *bootstrapping* (Kwiatkowski et al., 2025).

8. **Q8: Di `Pilot P3`, mengapa rasio *shaping* terhadap *reward* asli hanya `2,93%`-`4,44%`? Apakah sinyalnya terlalu lemah?**
   - **Jawaban:** Angka `2,93%`-`4,44%` adalah rasio *total* episode yang mengecil akibat efek *telescoping*, yakni $\sum \gamma^t F_t$ saling menghapus suku tengahnya. Jika dilihat per langkah langsung pada `Pilot P3`, simpangan baku `f_shaping` mencapai `0,0254`-`0,0290` untuk DQN (ekstrem `-0,204` sampai `+0,128`, sekitar `26%` dari rerata `r_env` per langkah) dan nilai awal $\Phi = 0,2778$ berada pada proporsi sehat (`0,375x`) terhadap rerata `r_env` langkah `0,7408` dan `Q_init = -0,0740` (Müller & Kudenko, 2025).

9. **Q9: Bagaimana jika ada mobil di depan pada lajur yang sama, tetapi tertutup oleh `4` mobil lebih dekat di lajur sebelah?**
   - **Jawaban:** Karena `KinematicObservation` hanya mengirim `4` kendaraan terdekat selain ego, *wrapper* PBRS memang tidak membaca status internal simulator agar tetap sejalan dengan informasi Markov yang dilihat agen. Pada audit langsung `Pilot P3`, fenomena tergesernya mobil depan ini hanya terjadi di `4,15%`-`6,00%` langkah dan hanya menggeser nilai $\Phi$ rata-rata sebesar `0,00028`-`0,00043` karena mobil yang tersingkir tersebut berada pada jarak jauh ($\phi_{\text{headway}} \approx 1$).

10. **Q10: Mengapa *reward* asli `highway-env` bisa memberi skor tinggi bagi kebijakan yang hanya mengerem terus?**
    - **Jawaban:** Pemetaan normalisasi `highway-env` mengubah skor mentah `[-1,0; 0,5]` ke `[0,0; 1,0]`. Ketika agen memilih `SLOWER` terus-menerus pada kecepatan batas bawah `20,03` m/s tanpa menabrak, `high_speed_reward` memang `0`, tetapi skor dasar tetap bernilai `0,6667` per langkah (atau `0,7333` di lajur paling kanan), menghasilkan total `20,77`-`21,32` selama `30` langkah. Karena itu, analisis wajib membaca *return* bersama kecepatan rata-rata dan frekuensi pindah lajur, serta ambang `tau_R` dinaikkan menjadi `23,0`.

### Kelompok C: Hyperparameter, Optuna & Pilot `P1`-`P6` (`Q11`-`Q15`)

11. **Q11: Mengapa tidak memakai setelan bawaan Stable-Baselines3 langsung sebagai kondisi *Fixed*?**
    - **Jawaban:** Uji `Pilot P1` membuktikan setelan bawaan SB3 2.9.2 gagal total pada kedua algoritma di `highway-fast-v0`: DQN dengan `learning_starts = 100` dan `target_update_interval = 10.000` menabrak `100%` (`return 6,39`, lebih buruk dari aksi acak `8,14`), sedangkan PPO bawaan tanpa bonus entropi (`ent_coef = 0,0`) memilih `SLOWER` `100%`. Memakai setelan bawaan yang sudah diketahui gagal akan menciptakan pembanding semu (*strawman baseline*).

12. **Q12: Di `Pilot P2`, mengapa memilih `DQN T3` (`19,85`) jika pada bobot *checkpoint* akhir `DQN T2` mendapat *return* sedikit lebih tinggi (`20,32` vs `19,96`)?**
    - **Jawaban:** Berdasarkan audit konsistensi *checkpoint* akhir (`P1-13`), `DQN T3` tetap lebih unggul secara keselamatan dan kestabilan kontrol: tingkat tabrakan lebih rendah (`16,7%` vs `23,3%`), lebih banyak *seed* bebas tabrakan penuh (`2/3` *seed* mencapai `0%` tabrakan dengan puncak `22,05` dibanding `1/3` pada `T2`), serta manuver pindah lajur jauh lebih tenang (`0,50` vs `2,27` kali/episode).

13. **Q13: Apakah mengoptimasi Optuna hanya untuk memperbaiki konfigurasi *Original* dan PBRS masih adil jika `speed_headway_exp` tidak ikut dioptimasi?**
    - **Jawaban:** Justru mengikutkan konstanta *reward* di dalam Optuna akan merusak tujuan penelitian karena Optuna akan menyetel fungsi *reward*, bukan sekadar menyetel algoritma (Özkaya & Gauger, 2026). Menjaga `speed_headway_exp` tetap konstan di luar Optuna sekaligus menilai seluruh *trial* berdasarkan *reward* asli tanpa *shaping* (`option_a_raw_return`) mencegah peretasan skor *shaping* saat pencarian HPO.

14. **Q14: Pada dokumen UAS tertulis `gradient_steps = 4` di Optuna dan `buffer_size` `200k` di Tabel 19, sedangkan di tempat lain berbeda. Bagaimana kejelasannya?**
    - **Jawaban:** Kedua hal itu merupakan temuan resmi audit pasca-pengumpulan (Pass 1 sampai Pass 3): ruang `buffer_size` pada konfigurasi utama (`E03`/`E04`) sudah disesuaikan ke `{10.000; 20.000; 50.000}` agar kapasitas buffer teruji dalam `25k` langkah (sehingga *buffer* pada berkas `Pilot P4` lama yang masih `{50k, 100k, 200k}` tercatat sebagai riwayat pilot awal). Selanjutnya, `gradient_steps` di `src/hpo.py` sudah dikunci ke `1` dengan `train_freq in {1, 2, 4}` serta `ent_coef` PPO dinaikkan minimal `1e-3`, yang akan diverifikasi lewat uji ulang mini `pilot_v2/` sebelum eksperimen utama.

15. **Q15: Mengapa Optuna di dokumen UAS hanya melatih `1` *seed* (`seed 200`) pada `25.000` langkah sementara eksperimen utama `100.000` langkah?**
    - **Jawaban:** Anggaran `25.000` langkah per *trial* dipilih agar pencarian tetap realistis secara komputasi (Eimer et al., 2023), lalu konfigurasi terbaik dilatih ulang dari awal di `20` *seed* pengujian terpisah (`1000`-`1019`) untuk menetralkan bias awal. Bahkan pada pembaruan Pass 3 sebelum Fase 5 berjalan, pelatihan Optuna sudah diperkuat dari `40 X 1` *seed* menjadi `30 trial X 2 seed [200, 201]` dengan masa tunggu *pruner* `60%` (`15.000` langkah) agar tidak memangkas kandidat lambat di awal secara prematur.

### Kelompok D: Statistik, Komputasi & Pelaksanaan (`Q16`-`Q20`)

16. **Q16: Mengapa memakai `20` *training seed* di eksperimen utama, bukan `5` atau `10` *seed*?**
    - **Jawaban:** Studi metodologi DRL oleh Henderson et al. (2018), Colas et al. (2018), dan Mathieu et al. (2024) menunjukkan sampel `3` sampai `5` *seed* rentan membalikkan kesimpulan akibat varians acak inisialisasi bobot dan trafik awal. Penggunaan `20` *seed* (`1000`-`1019`, dijalankan dalam `4` *batch* per `5` *seed*) menstabilkan distribusi IQM dan mempersempit interval *bootstrap* dalam batas waktu `~46,9` jam di PC utama.

17. **Q17: Apa beda `training seed` (`20`) dan `evaluation seed` (`30`)? Bukankah `20 X 30 = 600` sampel independen?**
    - **Jawaban:** Tidak. Sebanyak `30` episode evaluasi pada satu model terlatih merupakan pengukuran berulang atas kebijakan yang sama sehingga saling berkorelasi (Colas et al., 2018; Bouthillier et al., 2021). Seluruh `30` episode wajib dirata-ratakan menjadi `1` skor wakil per *training seed*, sehingga ukuran sampel statistik murni per kondisi tetap `N = 20`, bukan `600`.

18. **Q18: Di dokumen UAS tertulis `bootstrap berstratifikasi` dan evaluasi akhir `5000-5029`. Mengapa berubah di pembaruan Pass 3?**
    - **Jawaban:** Istilah *stratified bootstrap* pada Agarwal et al. (2021) ditujukan untuk gabungan beberapa tugas berbeda, sedangkan penelitian ini menguji satu tugas tunggal (`highway-fast-v0`) memakai *non-parametric percentile bootstrap* (`10.000` ulangan independen dengan `seed = 42`). Selain itu, untuk menghilangkan tumpang-tindih antara pemantauan kurva berkala (`5000`-`5019`) dan evaluasi akhir (`5000`-`5029`), Pass 3 memisahkan *seed* evaluasi akhir secara penuh ke rentang `6000`-`6029`.

19. **Q19: Mengapa pelatihan memakai CPU (`device = "cpu"`) padahal PC utama memiliki GPU NVIDIA RTX 3050?**
    - **Jawaban:** Jaringan saraf yang dipakai bertipe *MlpPolicy* berukuran kecil (`[64, 64]`, `[128, 128]`, atau `[256, 256]`) atas masukan vektor kecil `(5, 5)` = `25` fitur. Untuk arsitektur *MLP* sekecil itu, waktu pindah data antara CPU dan GPU serta eksekusi *simulator* CPU di `SubprocVecEnv` (`n_envs = 4`) lebih lambat daripada langsung mengeksekusi operasi matriks kecil di CPU, sesuai catatan dokumentasi Stable-Baselines3.

20. **Q20: Bagaimana jika suatu model mengalami kegagalan numerik `NaN` atau komputer mati listrik di tengah eksperimen utama `46,9` jam?**
    - **Jawaban:** Dua kasus ini ditangani terpisah. Untuk gangguan infrastruktur (`failed_infra`, mati listrik/OS), *CheckpointManager* menyimpan `model.zip`, state *optimizer*, dan `replay_buffer.pkl` tiap `25.000` langkah (plus *checkpoint* interupsi saat `KeyboardInterrupt`) agar proses dapat dilanjutkan dari titik aman. Sebaliknya, bila suatu *seed* mengalami kegagalan numerik algoritma (`failed_nan`), *seed* tersebut dilarang keras diganti diam-diam dan wajib dilaporkan transparan sebagai rasio penyelesaian kondisi (`n_completed / 20`).


---

## 6. Prompt Siap Pakai untuk Canva AI (Mempertahankan Template 14 Slide)

Salin seluruh isi blok prompt di bawah ini ke Canva AI saat mengedit dek presentasi berbasiskan template `14` slide yang sudah dibuka di Canva.

```text
PERINTAH UTAMA UNTUK CANVA AI (WAJIB DIPATUHI):
1. PERTAHANKAN IDENTITAS VISUAL TEMPLATE YANG SUDAH ADA: Gunakan persis struktur tata letak, palet warna, tipografi, gaya kartu, dan total 14 slide utama dari template ini. JANGAN membuat identitas visual baru, JANGAN mengubah jumlah slide inti menjadi 18, dan JANGAN menambahkan transisi atau dekorasi berlebihan.
2. PENGGANTIAN GLOBAL DI SEMUA 14 SLIDE:
   - Ganti "Keithston University" menjadi "STMIK LIKMI Bandung".
   - Ganti "reallygreatsite.com" menjadi "2023130007 | Informatika".
   - Ganti "January 12, 2026" menjadi "8 Desember 2026".
   - Ganti "Presentation By Lorna Alvarado" menjadi "Edgi Axel Limandibrata".
   - Hapus seluruh ikon/ilustrasi bawaan bertema ESG (bola dunia, lampu, daun, CO2, tangga) dan ganti sesuai instruksi visual per slide di bawah.
3. ATURAN BAHASA & KEJUJURAN DATA:
   - Tulis seluruh teks slide secara singkat, padat, dan berbentuk poin dalam Bahasa Indonesia akademik (pertahankan istilah teknis standar seperti off-policy, on-policy, replay buffer, rollout, seed, hyperparameter).
   - Jangan menulis tanda hubung panjang (em dash), gunakan tanda "|" atau ":" atau titik. Tulis desain faktorial dengan huruf "X" (2 X 2 X 2).
   - Pisahkan dengan tegas: (5, 5) adalah matriks observasi KinematicObservation, sedangkan 2 X 2 X 2 adalah rancangan eksperimen faktorial (E01-E08).
   - JANGAN mengarang hasil eksperimen utama. Semua data uji di slide wajib berlabel "Studi Pendahuluan (Pilot)", status uji ulang mini pilot_v2/ adalah "Tertunda pra-Fase-5", dan E01-E08 (160 model) adalah "Fase 5 (Belum Dieksekusi)". Pelatihan memakai CPU (device="cpu", bukan GPU).

======================================================================
ISI PER SLIDE (14 SLIDE UTAMA, SESUAI SLOT TEMPLATE)
======================================================================

[SLIDE 1 / 14]
- Slot Judul Utama: EVALUASI POTENTIAL-BASED REWARD SHAPING PADA ALGORITMA DQN DAN PPO DALAM GYMNASIUM HIGHWAYENV
- Slot Kapsul Pembicara: Presentasi Metodologi Bab III | Edgi Axel Limandibrata (2023130007)
- Slot Footer: Pembimbing: Dr. Dhanny Setiawan, S.T., M.T. | STMIK LIKMI Bandung | 8 Desember 2026
- Instruksi Visual: Pertahankan layout sampul bersih bawaan template. Sisipkan logo resmi STMIK LIKMI Bandung di kiri atas bila tersedia.
- Speaker Note: Buka dengan judul resmi UAS (P1-01). Perkenalkan fokus riset: menguji pengaruh PBRS dan strategi tuning (Fixed vs Optuna) pada DQN dan PPO di highway-fast-v0, dan nyatakan status saat ini masih tahap metodologi Bab III dan studi pendahuluan.

[SLIDE 2 / 14]
- Ubah Judul Slide ("ABSTRACT" ->): RINGKASAN & RUANG LINGKUP
- Teks Pembuka (Kiri Atas): Penelitian ini mengevaluasi Potential-Based Reward Shaping (PBRS) dan strategi penalaan hyperparameter pada DQN dan PPO di simulasi jalan tol highway-fast-v0 menggunakan evaluasi reward asli tanpa shaping.
- Teks Kolom Kiri (Rancangan Uji):
  - Desain faktorial 2 X 2 X 2: DQN/PPO X Original/PBRS X Fixed/Optuna (E01-E08).
  - 20 random seed independen per kondisi X 100.000 langkah (160 model).
  - Evaluasi akhir deterministik murni memakai reward asli simulator.
- Teks Kolom Kanan (Status Terkini):
  - Pilot P1-P6 selesai untuk mengunci lingkungan, wrapper, dan pipeline.
  - Audit Pass 1-3 dan 53/53 uji pytest lulus (7 Desember 2026); uji ulang pilot_v2/ masih tertunda.
  - Eksperimen utama E01-E08 belum dieksekusi (dijadwalkan pasca-UAS menuju Maret 2027).
- Instruksi Visual (Kanan): Tempatkan tangkapan layar aktual docs/figures/ch3_highway_fast_env.png di kanan atas, lalu letakkan 3 kotak angka di bawahnya: "8 Kondisi (E01-E08)" | "20 Seed Uji (160 Model)" | "100.000 Langkah/Model".
- Speaker Note: Tegaskan pembedaan tegas antara bukti Pilot P1-P6 yang sudah berjalan, Pass 4 pilot_v2/ yang tertunda ke PC utama, dan Fase 5 E01-E08 yang belum dijalankan.

[SLIDE 3 / 14]
- Ubah Judul Slide ("INTRODUCTION" ->): LATAR BELAKANG
- Teks Pembuka (Kanan Atas): Pengemudi otonom di jalan tol harus mengatur kecepatan dan pindah lajur di tengah kendaraan dinamis (IDM dan MOBIL) sebagai Markov Decision Process (MDP).
- Teks Blok 1 (Perbedaan DQN vs PPO):
  - DQN (off-policy) dan PPO (on-policy) memperbarui kebijakan secara berbeda.
  - Di highway-env, Ghasemi (2025) mencatat tabrakan DQN ~20% vs PPO <10%.
  - Liu (2026) mencatat DQN lebih cepat (90,27 km/jam) namun tabrakan 36,36% vs PPO 29-31%.
- Teks Blok 2 (Dilema Reward Berkendara):
  - Reward berkendara menyeimbangkan kecepatan, lajur, dan keselamatan (Abouelazm et al., 2024).
  - Mengubah bobot reward secara ad-hoc memicu reward hacking (Leike et al., 2017; Laidlaw et al., 2025) dan menggeser tujuan asli (Ibrahim et al., 2024; Ye et al., 2026).
- Instruksi Visual (Kiri): Gambar diagram loop RL sederhana: Kotak "Agen RL (DQN / PPO)" -> panah "5 Aksi Diskret: LANE_LEFT, IDLE, LANE_RIGHT, FASTER, SLOWER" -> Kotak "highway-fast-v0 (IDM + MOBIL, 3 Lajur)" -> panah balik "Matriks Observasi Kinematik (5, 5) & Reward". Beri catatan kecil: "(5, 5) adalah ukuran matriks observasi, terpisah dari desain faktorial 2 X 2 X 2."
- Speaker Note: Gunakan alur latar belakang: tantangan berkendara jalan tol -> perbedaan empiris DQN dan PPO -> mengapa perlu PBRS alih-alih mengubah reward asli.

[SLIDE 4 / 14]
- Ubah Judul Slide ("PROBLEMS" ->): PERMASALAHAN & CELAH PENELITIAN
- Teks Pembuka (Kanan Atas): Jaminan teoretis PBRS sering tercampur dengan pemilihan hyperparameter saat dijalankan pada anggaran pelatihan terbatas.
- Teks Kapsul 01 (Ketidakpastian PBRS di Anggaran Terbatas):
  - Ng et al. (1999) membuktikan invariansi asimtotik bila Phi(s_terminal) = 0 (Grzes, 2017).
  - Pada DQN, Phi berinteraksi dengan Q_init jaringan sehingga bisa netral atau membebani (Wiewiora, 2003; Gupta et al., 2023; Muller & Kudenko, 2025).
  - Park et al. (2025) menunjukkan PBRS lebih kuat memperhalus loss DQN daripada PPO.
- Teks Kapsul 02 (Bias Hyperparameter & Kebocoran Seed):
  - Peringkat algoritma sensitif terhadap hyperparameter (Henderson et al., 2018; Andrychowicz et al., 2021).
  - Pada Optuna PPO, gamma menyumbang 32%-38% varians skor vs lr 3,9% (Ito et al., 2026).
  - Belum ada studi faktorial 2 X 2 X 2 pada highway-env yang memisahkan seed HPO dan seed uji untuk mengisolasi interaksi Reward X HPO.
- Instruksi Visual (Kiri): Buat diagram 2 sumbu bertemu: Sumbu horizontal "Reward (Original vs PBRS)" X Sumbu vertikal "Strategi HPO (Fixed vs Optuna)" untuk DQN dan PPO, dengan kotak sorotan tengah "Evaluasi Murni pada Reward Asli + 20 Seed Uji Terpisah".
- Speaker Note: Tekankan dua mekanisme kausal celah riset: (1) target TD + Q_init DQN vs GAE PPO, dan (2) pemisahan efek reward dari strategi pemilihan hyperparameter.

[SLIDE 5 / 14]
- Ubah Judul Slide ("LITERARY REVIEWS" ->): LANDASAN TEORI: DQN VS PPO
- Teks Pembuka (Kiri Atas): Kedua algoritma memakai SB3 2.9.2 (MlpPolicy) atas observasi (5, 5) dan aksi Discrete(5), tanpa Double/Dueling DQN maupun PER.
- Teks Kapsul 01 (DQN: Off-Policy Value-Based):
  - Mempelajari Q_theta(s, a) dengan Huber loss (Mnih et al., 2015).
  - Menggunakan replay buffer, target network terpisah, dan peluruhan epsilon-greedy.
- Teks Kapsul 02 (PPO: On-Policy Actor-Critic):
  - Memakai rollout aktif, GAE dengan normalisasi advantage, clipped surrogate, dan ent_coef (Schulman et al., 2017).
  - A2C dikecualikan demi anggaran 2 X 2 X 2, bukan karena identik dengan PPO bawaan (Huang et al., 2022).
- Instruksi Visual (Kanan): Buat tabel 5 baris "Perbandingan DQN vs PPO (SB3 2.9.2)" berisi: Cara Belajar (Off-policy vs On-policy) | Data (Replay buffer vs Rollout aktif) | Stabilitas (Target net + Huber vs Clipped surrogate + GAE) | Eksplorasi (Epsilon-greedy vs Ent_coef) | Jalur PBRS (TD 1-langkah + Q_init vs GAE multi-langkah).
- Speaker Note: Siapkan jawaban Huang et al. (2022): PPO bawaan memakai 10 epoch, minibatch, Adam, clipping, dan normalisasi advantage sehingga berbeda empiris dari A2C.

[SLIDE 6 / 14]
- Ubah Judul Slide ("THEORETICAL FRAMEWORK" ->): REWARD ASLI & PBRS speed_headway_exp
- Teks Pembuka (Kiri Atas): Reward asli highway-env 1.12.1 memadukan high_speed (0,4 pada [20, 30] m/s), right_lane (0,1), dan tabrakan (-1), dinormalisasi ke [0, 1] dan dikali on_road_reward.
- Teks Kapsul 01 (Potensial speed_headway_exp):
  - Dihitung murni dari matriks observasi (5, 5), tanpa mengintip state internal simulator.
  - Gabungan phi_speed (target 30,0 m/s, sigma 5,0 m/s) dan phi_headway (lajur sama, d0 = 30,0 m).
  - Skala alpha = 0,5, bobot 0,5/0,5, bias = 0,0 -> rentang non-terminal (0,0; 0,5].
- Teks Kapsul 02 (Invariansi Episodik & Terminal):
  - F(s, s') = gamma * Phi(s') - Phi(s) dengan gamma_shaping = gamma agen (Ng et al., 1999).
  - Tabrakan (terminated = True): paksa Phi(s') = 0,0 (Grzes, 2017).
  - Batas waktu 30 langkah (truncated = True): Phi(s') dihitung normal (Kwiatkowski et al., 2025).
- Instruksi Visual (Kanan): Tempatkan docs/figures/ch3_pbrs_architecture.png di kanan atas, lalu kotak rumus di bawahnya: "F(s_t, s_{t+1}) = gamma * Phi(s_{t+1}) - Phi(s_t)" dan "R_train = R_env + F" dengan catatan "Evaluasi akhir selalu mematikan wrapper (murni R_env)".
- Speaker Note: Jelaskan mengapa Phi(s') = 0 wajib saat tabrakan (mencegah bonus penutup) tetapi tetap dihitung saat truncated 30 detik (menjaga nilai kelanjutan bootstrapping).

[SLIDE 7 / 14]
- Ubah Judul Slide ("OBJECTIVES" ->): RUMUSAN MASALAH, TUJUAN & BATASAN
- Teks Pembuka (Kanan Atas): Studi ini menjawab RQ1-RQ4 (sejajar RO1-RO4) secara dua arah tanpa hipotesis formal H1-H4 (keputusan P1-05).
- Teks 4 Poin Bernomor (Kanan):
  - 01 | Efek Utama PBRS (RQ1/RO1): Selisih PBRS vs Original pada return asli, kecepatan, tabrakan, AUC, dan stabilitas.
  - 02 | Strategi HPO (RQ2/RO2): Fixed manual vs Optuna pada seed uji terpisah beserta waktu komputasi.
  - 03 | Interaksi Reward X HPO (RQ3/RO3): Menguji apakah efek PBRS bergantung pada Fixed vs Optuna (DiD).
  - 04 | Moderasi Algoritma (RQ4/RO4): Membandingkan arah dan besaran seluruh efek pada DQN vs PPO.
- Instruksi Visual (Kiri): Kartu ringkas "6 Batasan Penelitian": (1) Hanya vanilla DQN & PPO SB3 2.9.2; (2) Hanya highway-fast-v0; (3) Konstanta PBRS dikunci di luar Optuna; (4) Anggaran HPO terbatas & terpisah dari 20 seed uji; (5) Unit statistik = training seed (N = 20); (6) Simulasi 2D bukan bukti mobil otonom dunia nyata.
- Speaker Note: Tekankan P1-05: penghapusan H1-H4 berarah memastikan analisis Bab IV tetap objektif baik jika PBRS positif, netral, maupun negatif.

[SLIDE 8 / 14]
- Ubah Judul Slide ("HYPOTHESIS" -> WAJIB GANTI): RANCANGAN EKSPERIMEN FAKTORIAL 2 X 2 X 2
- Teks Blok Kiri 1 (Pendekatan Form 4 STMIK LIKMI):
  - Skripsi mengikuti Bentuk 4 (analisis & eksperimen algoritma CLI), bukan rekayasa aplikasi pengguna.
  - SDLC Waterfall/Scrum, Use Case, dan ERD digantikan oleh matriks faktorial terkendali 2 X 2 X 2 dan 6 tahap uji pendahuluan (P1-06).
- Teks Blok Kiri 2 (Empat Perbandingan Utama):
  - Efek Utama PBRS: (E02-E01), (E04-E03), (E06-E05), (E08-E07).
  - Efek Utama HPO: (E03-E01), (E04-E02), (E07-E05), (E08-E06).
  - Interaksi DiD: (E04-E03)-(E02-E01) di DQN; (E08-E07)-(E06-E05) di PPO.
  - Moderasi Algoritma: membandingkan selisih di blok DQN vs blok PPO.
- Instruksi Visual (Kanan): Tabel Matriks 8 Kondisi E01-E08 (Kolom: Algoritma & Reward | Jalur Fixed Manual | Jalur Optuna HPO; Baris: DQN Original [E01, E03], DQN PBRS [E02, E04], PPO Original [E05, E07], PPO PBRS [E06, E08]). Tambah label bawah tabel: "Status seluruh sel E01-E08: Fase 5 (Belum Dieksekusi). Berbeda dari matriks observasi (5, 5)."
- Speaker Note: Tegaskan bahwa kedelapan sel berjalan independen (tanpa panah berurutan antar-sel) dan varian lingkungan tidak dijadikan faktor ke-4 karena berbeda 5 parameter fisik sekaligus.

[SLIDE 9 / 14]
- Ubah Judul Slide ("METHODOLOGY" ->): ALUR EKSPERIMEN & STRATEGI HYPERPARAMETER
- Teks Pembuka (Kiri Atas): Membandingkan alur kerja Fixed manual vs optimasi Optuna pada anggaran interaksi sama (100.000 langkah/seed uji).
- Teks Kapsul 01 (Jalur Fixed Manual dari Pilot P2):
  - DQN T3 (E01 = E02): lr=3e-4, gamma=0,95, net=[128,128], buffer=50k, train_freq=1, grad_steps=1, target=1.000, eps_frac=0,35.
  - PPO T2 (E05 = E06): lr=3e-4, gamma=0,95, net=[128,128], n_steps=256 (n_envs=4), batch=64, ent_coef=0,01, clip=0,2.
- Teks Kapsul 02 (Jalur Optuna HPO, 4 Studi Independen):
  - TPESampler(seed=42) + MedianPruner; objektif option_a_raw_return tanpa shaping di seed 300-319.
  - gamma kandidat disalin ke gamma_shaping; konstanta speed_headway_exp dikunci di luar Optuna.
  - Pass 3 pra-Fase-5: 30 trial X 2 seed [200, 201], warmup 60% (15k), DQN gradient_steps=1, PPO ent_coef >= 1e-3, buffer_size {10k, 20k, 50k}.
- Instruksi Visual (Kanan): Tempatkan docs/figures/variation_d_two_level_architecture.png. Tambah kotak catatan kecil di bawah: "Pembaruan Pass 3 vs naskah UAS: seed evaluasi akhir dipisah penuh ke 6000-6029 terpisah dari kurva 5000-5019."
- Speaker Note: Jika penguji bertanya perbedaan gradient_steps=4 atau buffer 200k di berkas UAS, jelaskan jujur bahwa keduanya sudah diaudit dan dikoreksi di Pass 1-3 sebelum Fase 5 berjalan.

[SLIDE 10 / 14]
- Ubah Judul Slide ("IMPLEMENTATION" ->): STUDI PENDAHULUAN (P1-P6) & SELEKSI LINGKUNGAN
- Teks Pembuka (Kanan Atas): Keputusan desain diverifikasi melalui 6 studi pendahuluan (seed 100-103, eval 4000-4009) dan 53/53 uji pytest lulus (7 Desember 2026).
- Teks Kapsul 01 (P1-P2 Baseline & Kalibrasi):
  - P1: Default SB3 gagal (DQN tabrakan 100% di 6,39; PPO pasif 100% SLOWER di 20,03 m/s).
  - P2: Mengunci DQN T3 (16,7% tabrakan) dan PPO T2 (3,3% tabrakan, 0,17 pindah lajur/ep).
- Teks Kapsul 02 (P3-P4 PBRS & Optuna):
  - P3: Galat aditif wrapper = 0,0; Phi_terminal = 0; rasio episode 2,93%-4,44% akibat telescoping.
  - P4: Menemukan 4/5 trial PPO terjebak di 21,12 (SLOWER) -> ent_coef.low dinaikkan ke 1e-3 (uji ulang R4-01 tertunda).
- Teks Kapsul 03 (P5-P6 Seleksi Env & Integrasi):
  - P5: Memilih highway-fast-v0 (10,35x-11,16x lebih cepat; close_following 34,6% DQN / 18,7% PPO).
  - P6: Integrasi 8 kondisi di seed 103 memverifikasi paritas eval = 0,00e+00 (uji ulang R4-02 tertunda pra-Fase-5).
- Instruksi Visual (Kiri): Tabel perbandingan P5 "highway-v0 vs highway-fast-v0 (24 kunci lain identik)": baris 5 diff (15 Hz/4/50/40s/2,0 vs 5 Hz/3/20/30s/1,5), Throughput DQN (6,72 vs 69,58 langkah/dtk = 10,35x), Throughput PPO (5,47 vs 61,07 langkah/dtk = 11,16x), Proyeksi Option B (~457,4 jam vs ~46,9 jam 2-paralel di CPU).
- Speaker Note: Tekankan bahwa pelatihan berjalan di CPU (device="cpu"), bukan GPU RTX 3050, dan uji ulang pilot_v2/ dijadwalkan di PC utama setelah sidang.

[SLIDE 11 / 14]
- Ubah Judul Slide ("RESULTS" -> WAJIB GANTI): HASIL STUDI PENDAHULUAN [PILOT P1-P3]
- Teks Blok Kiri Atas (Temuan Awal Horizon 20.000 Langkah):
  - DQN: kalibrasi P2 menaikkan sukses dari 0,0% (return 6,39) ke 83,3% (19,85), dan P3 PBRS mencapai 90,0% (21,77).
  - PPO: P1 & P2 T1 aman 100% lewat aksi pasif SLOWER (21,32); P2 T2 mulai aktif pindah lajur (96,7% sukses, 21,27); P3 PBRS 21,38 (100% sukses).
- Teks Blok Kiri Bawah (Batasan & Rekonsiliasi P2):
  - PENTING: Data dari 2-3 seed pilot (20k langkah), BUKAN hasil akhir 20 seed (100k langkah).
  - Rekonsiliasi checkpoint akhir P2: T2 = 20,32 (23,3% tabrakan, 2,27 pindah lajur) vs T3 = 19,96 (16,7% tabrakan, 0,50 pindah lajur) -> T3 tetap unggul keselamatan.
- Instruksi Visual (Kanan): Grafik Batang Berkelompok berlabel besar "[DATA STUDI PENDAHULUAN PILOT P1-P3]": 7 kategori (Acak 8,14 | P1 DQN 6,39 | P2 DQN T3 19,85 | P3 DQN PBRS 21,77 | P1 PPO 21,32 | P2 PPO T2 21,27 | P3 PPO PBRS 21,38) dengan angka % Sukses di atas tiap batang (0,0% | 0,0% | 83,3% | 90,0% | 100,0% | 96,7% | 100,0%).
- Speaker Note: Jangan menyebut angka ini sebagai hasil skripsi akhir. Jelaskan alasan kenaikan return pasif (21,32) pada normalisasi highway-env dan mengapa DQN T3 tetap dipilih.

[SLIDE 12 / 14]
- Ubah Judul Slide ("CONCLUSION" -> WAJIB GANTI): PROTOKOL EVALUASI, METRIK & ANALISIS STATISTIK
- Teks Blok Kiri Atas (Aturan Penilaian Adil):
  - Evaluasi akhir deterministik (6000-6029, 30 episode) tanpa wrapper PBRS -> murni R_env.
  - 30 episode uji per model dirata-ratakan menjadi 1 nilai per training seed -> unit statistik tetap N = 20 per sel.
- Teks Blok Kiri Bawah (Analisis Estimation-First):
  - Melaporkan 20 data per seed, Mean, SD, Median, IQR, dan IQM (Agarwal et al., 2021).
  - Non-parametric percentile bootstrap CI 95% (10.000 ulangan, seed=42) langsung pada kontras dan DiD, tanpa ANOVA parametrik.
- Instruksi Visual (Kanan): Tabel 5 Dimensi Metrik (Kinerja | Keselamatan | Efisiensi Belajar [Normalized AUC rentang 90.000, tau_R=23,0/22,5, tau_c<=0,10, 2X] | Stabilitas [IQM + Bootstrap 95%] | Komputasi & Gagal [wall-clock CPU, failed_nan tidak diganti diam-diam]). Strip bawah: 5 Partisi Seed (100-103/4000-4009 | [200,201]/300-319 | 1000-1019 | 5000-5019 | 6000-6029).
- Speaker Note: Tegaskan mengapa N = 20 bukan 600 (Colas et al., 2018), mengapa tau_R naik ke 23,0 (karena 100% SLOWER mencetak 20,77-22,02), dan mengapa bootstrap bersifat independen non-stratified.

[SLIDE 13 / 14]
- Ubah Judul Slide ("RECOMMENDATION" -> WAJIB GANTI): KONTRIBUSI, BATASAN & JADWAL EKSEKUSI
- Teks Blok Kanan Atas (Kontribusi yang Diharapkan):
  - Empiris: bukti terkendali kapan PBRS membantu, netral, atau menurunkan performa DQN vs PPO di jalur Fixed vs Optuna.
  - Metodologis: arsitektur eksperimen modular yang memisahkan r_env, f_shaping, r_train, memisahkan seed HPO vs uji, dan mempublikasikan log penuh.
- Teks Blok Kanan Bawah (Batasan yang Dijaga):
  - Berlaku khusus di highway-fast-v0, SB3 2.9.2, dan speed_headway_exp (tidak diklaim setara highway-v0).
  - Anggaran Optuna terbatas tidak membuktikan optimalitas global.
  - Simulasi 2D tidak mewakili keselamatan kendaraan otonom nyata.
- Instruksi Visual (Kiri): Buat timeline 4 langkah eksekusi pada PC utama Ryzen 3 3100 (device="cpu", 2-paralel): (1) Uji ulang pilot_v2/ R4-01/R4-02 (~1 jam) + Stage 5.1 tag -> (2) 4 Studi Optuna 30 X 2 seed (~13,2 jam) -> (3) 160 Model Utama dalam 4 batch X 5 seed (~33,1 jam) -> (4) Evaluasi 6000-6029 (~0,7 jam) & Penulisan Bab IV-V menuju Sidang Akhir Maret 2027 (Total ~46,9 jam 2-paralel / ~65,4 jam solo).
- Speaker Note: Tunjukkan kelayakan jadwal pasca-UAS di rumah (~8-10 sesi kerja paralel 2 pekerjaan) dengan jeda aman melalui CheckpointManager dan SQLite Optuna.

[SLIDE 14 / 14]
- Ubah Judul Slide ("THANK YOU SO MUCH!" ->): TERIMA KASIH
- Slot Kapsul Tengah: Edgi Axel Limandibrata | 2023130007 | Sesi Tanya Jawab
- Slot Footer: STMIK LIKMI Bandung | Evaluasi PBRS pada DQN dan PPO dalam Gymnasium HighwayEnv | 8 Desember 2026
- Instruksi Visual: Bersih dan minimalis mengikuti template asli agar mudah beralih ke sesi tanya jawab atau slide cadangan.
- Speaker Note: Tutup singkat, terima kasih kepada pembimbing dan penguji, dan persilakan sesi tanya jawab dimulai.

======================================================================
REKOMENDASI SLIDE CADANGAN (HIDDEN / OPSIONAL SETELAH SLIDE 14)
======================================================================
Tambahkan 2 slide cadangan tersembunyi (hanya dibuka saat Q&A):
- [BACKUP B1] DETAIL MATEMATIKA speed_headway_exp & DIAGNOSTIK PILOT P3:
  Tampilkan 7 persamaan dekomposisi matriks (5, 5) (vx*80, dx*200, dy*12, |dy|<2,0 m, phi_speed, phi_headway, alpha=0,5) + tabel bukti P3 (additive error 0,0, terminated Phi'=0, efek telescoping SD f_shaping 0,0254-0,0290, Q_init = -0,0740 vs mean Phi = 0,2778, oklusi 4 tetangga 4,15%-6,00% dengan selisih Phi <= 0,00043).
- [BACKUP B2] PETA SINKRONISASI AUDIT UAS VS PRA-FASE-5 (PASS 1-4):
  Tampilkan tabel 8 baris pencocokan cepat berkas UAS 4 Des 2026 vs kode Pass 3 aktif (P1-08/M2-02 gradient_steps=1, P1-11 buffer_size {10k,20k,50k}, P1-12/M2-03 Optuna 30X2 seed warmup 60%, M2-04 PPO ent_coef >= 1e-3, P1-13 rekonsiliasi P2 T2 vs T3, P1-17/M2-05 final eval 6000-6029, P1-19/M2-01 tau_R=23,0, P1-20/M2-07 percentile bootstrap seed=42).
```
