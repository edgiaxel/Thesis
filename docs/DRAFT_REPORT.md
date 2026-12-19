EVALUASI POTENTIAL-BASED REWARD SHAPING PADA ALGORITMA DQN DAN PPO DALAM GYMNASIUM HIGHWAYENV

TUGAS AKHIR
Diajukan untuk Memenuhi Salah Satu Syarat Kelulusan Program Pendidikan Sarjana

Oleh:
Edgi Axel Limandibrata
2023130007

JURUSAN INFORMATIKA
SEKOLAH TINGGI MANAJEMEN INFORMATIKA & KOMPUTER
LIKMI, BANDUNG
2027

Pembimbing & Ketua Jurusan:
Dr. Dhanny Setiawan, S.T., M.T.

## ABSTRAK

[TBD: Disusun setelah eksperimen utama dan analisis statistik selesai.]

## KATA PENGANTAR

[TBD: Disusun pada tahap finalisasi naskah Tugas Akhir.]

## DAFTAR ISI

[TBD: Diperbarui otomatis pada Microsoft Word atau LibreOffice setelah seluruh bab lengkap.]

## DAFTAR GAMBAR

Gambar 1 Diagram Alur Kerja Eksperimen Penelitian (Bab III)
Gambar 2 Diagram Interaksi Agen RL, *Wrapper* PBRS, dan HighwayEnv (Bab III)
Gambar 3 Tangkapan Layar Aktual Simulasi `highway-fast-v0` (Bab III)
[TBD: Daftar gambar diperbarui lengkap bersama gambar hasil pengujian setelah Bab IV selesai.]

## DAFTAR TABEL

Tabel 1 Spesifikasi Perangkat Keras Komputer Utama Eksperimen (Bab III)
Tabel 2 Inventarisasi Perangkat Lunak dan Versi Pustaka Eksperimen (Bab III)
Tabel 3 Matriks Eksperimen Faktorial 2 X 2 X 2 (`E01`-`E08`) (Bab III)
Tabel 4 Hasil Kinerja *Pilot P1* Melawan Kebijakan Acak (Bab III)
Tabel 5 Perilaku Aksi *Pilot P1* dan Kebijakan Acak (Bab III)
Tabel 6 Kandidat Konfigurasi DQN pada *Pilot P2* (Bab III)
Tabel 7 Kandidat Konfigurasi PPO pada *Pilot P2* (Bab III)
Tabel 8 Hasil Kalibrasi Kandidat DQN pada *Pilot P2* (Bab III)
Tabel 9 Hasil Kalibrasi Kandidat PPO pada *Pilot P2* (Bab III)
Tabel 10 Hasil Uji *Pilot P3* pada Kondisi PBRS (Bab III)
Tabel 11 Pengaturan Studi Pendahuluan Optuna pada *Pilot P4* (Bab III)
Tabel 12 Hasil Studi Pendahuluan Optuna pada *Pilot P4* (Bab III)
Tabel 13 Perbandingan Parameter Varian `highway-v0` dan `highway-fast-v0` (Bab III)
Tabel 14 Perbandingan Kecepatan Eksekusi *Pilot P5* (Bab III)
Tabel 15 Perbandingan Kinerja Berkendara *Pilot P5* (Bab III)
Tabel 16 Perbandingan Setelan Bawaan dan Konfigurasi Tetap DQN (Bab III)
Tabel 17 Perbandingan Setelan Bawaan dan Konfigurasi Tetap PPO (Bab III)
Tabel 18 Konstanta Fungsi Potensial `speed_headway_exp` (Bab III)
Tabel 19 Ruang Pencarian Optuna untuk Eksperimen DQN (Bab III)
Tabel 20 Ruang Pencarian Optuna untuk Eksperimen PPO (Bab III)
Tabel 21 Pembagian *Random Seed* di Seluruh Tahap Eksperimen (Bab III)
Tabel 22 Definisi Metrik Evaluasi Penelitian (Bab III)
[TBD: Daftar tabel diperbarui lengkap bersama tabel hasil setelah Bab IV selesai.]

## DAFTAR SIMBOL

| Simbol | Nama Simbol | Deskripsi Simbol |
|---|---|---|
| Persegi Panjang Ujung Bulat | Tahap Proses | Menunjukkan tahapan eksekusi atau modul sistem pada `Gambar 1` dan `Gambar 2` |
| Panah | Aliran Eksekusi | Menunjukkan arah urutan proses atau aliran data pada `Gambar 1` dan `Gambar 2` |
| $F(s_t, s_{t+1})$ | Suku *Shaping* PBRS | *Reward* tambahan berbasis selisih potensial antar-keadaan berurutan |
| $\gamma$ | *Discount Factor* | Bobot nilai masa depan yang nilainya disamakan antara agen dan modul PBRS |
| $\Phi(s)$ | *Potential Function* | Nilai potensial terbatas keadaan yang bernilai nol pada terminasi tabrakan |
| $R$ dan $R'$ | *Reward* Asli dan Latih | $R$ merupakan *reward* asli simulator, sedangkan $R'$ adalah jumlah $R$ dan $F$ saat pelatihan |

## DAFTAR LAMPIRAN

[TBD: Diisi pada tahap finalisasi naskah.]

## BAB I PENDAHULUAN

### 1.1 Latar Belakang

Pengambilan keputusan taktis pada kendaraan otonom di jalan tol menuntut agen pengemudi otonom mengatur kecepatan longitudinal sekaligus melakukan perpindahan lajur lateral secara berkelanjutan di tengah lalu lintas yang dinamis (Kiran et al., 2021; Li et al., 2026). Persoalan kendali berurutan tersebut lazim dimodelkan sebagai *Markov Decision Process* (MDP) agar agen *reinforcement learning* (RL) dapat mempelajari kebijakan berkendara (*policy*) jangka panjang melalui interaksi langsung dengan lingkungan simulasi (*environment*), tanpa bergantung pada aturan tetap yang disusun secara manual (Sutton & Barto, 2016; Bécsi et al., 2018; Leurent, 2018). Simulator lalu lintas berbasis kinematika dua dimensi seperti HighwayEnv menyediakan lingkungan jalan tol multi-lajur ringan dengan perilaku kendaraan sekitar berbasis *Intelligent Driver Model* (IDM) dan model perpindahan lajur MOBIL, sehingga pengujian terkendali lintas banyak inisialisasi acak (*random seed*) serta perbandingan antar-algoritma dapat dijalankan jauh lebih hemat komputasi dibandingkan simulator visual tiga dimensi (Berta et al., 2024; Liu, 2026).

Namun, penerapan *deep reinforcement learning* (DRL) pada simulasi berkendara dihadapkan pada empat persoalan teknis yang saling memengaruhi. Pertama, algoritma DRL berbeda memproses pengalaman interaksi dengan cara pembaruan yang tidak seragam. *Deep Q-Network* (DQN) mempelajari nilai kebergunaan setiap aksi secara *off-policy* dengan mencuplik ulang pengalaman lama dari *replay buffer* serta memakai jaringan target terpisah yang diperbarui secara berkala (Mnih et al., 2013, 2015). Sebaliknya, *Proximal Policy Optimization* (PPO) memperbarui kebijakan stokastik secara *on-policy* langsung dari kumpulan pengalaman terkini (*rollout*) sambil membatasi lonjakan pembaruan kebijakan agar proses belajar tetap stabil (Schulman et al., 2017). Pada simulasi HighwayEnv, penelitian terdahulu mencatat perbedaan karakter keselamatan dan kecepatan kedua algoritma tersebut: Ghasemi (2025) melaporkan tingkat tabrakan sekitar 20% pada DQN dengan kecenderungan berpindah lajur lebih sering dibandingkan di bawah 10% pada PPO di `highway-fast-v0`, sedangkan Liu (2026) mendapati DQN menghasilkan kecepatan rata-rata tertinggi sebesar 90,27 km/jam namun disertai tingkat tabrakan tertinggi sebesar 36,36% dibandingkan PPO sebesar 87,35-88,27 km/jam dengan tabrakan 29-31%. Setiawan et al. (2024) juga menunjukkan bahwa tingginya rasio penyelesaian episode pada DQN (90,75-95,88%) tidak selalu sejalan dengan akumulasi *reward*, sementara Yildiz et al. (2026) mengamati perbedaan biaya waktu komputasi per langkah serta pembalikan peringkat kinerja antar-tugas antara DQN dan PPO.

Kedua, perancangan fungsi *reward* berkendara harus menyeimbangkan beberapa sasaran yang saling bertentangan, yaitu menghindari tabrakan, menjaga kecepatan laju, mempertahankan disiplin lajur, dan menjaga kenyamanan manuver (Abouelazm et al., 2024). Penambahan suku bonus atau penalti maupun perubahan bobot *reward* secara langsung berisiko menggeser perilaku agen ke arah yang tidak diinginkan (Ibrahim et al., 2024; Roy, 2024; Ye et al., 2026), memicu perilaku menyimpang (*reward hacking*) saat agen mengejar sinyal proksi tanpa menuntaskan tujuan keselamatan (Leike et al., 2017; Laidlaw et al., 2025), serta mengganggu stabilitas pembaruan PPO ketika ukuran *minibatch* diperbesar (Jaeger et al., 2025). Di samping itu, mengubah fungsi *reward* dasar secara langsung turut mengubah definisi masalah asli, sehingga perbandingan antar-metode menjadi bias apabila hasil akhirnya tidak dievaluasi menggunakan tujuan tugas asli yang sama (Ibrahim et al., 2024).

Ketiga, *Potential-Based Reward Shaping* (PBRS) memberikan pendekatan formal untuk memperkaya sinyal umpan balik tanpa mengubah kebijakan optimal jangka panjang. Ng et al. (1999) membuktikan secara teoretis bahwa selisih fungsi potensial keadaan antar-langkah dapat ditambahkan ke *reward* pelatihan tanpa menggeser kebijakan optimal pada masalah stasioner, asalkan keadaan terminal sejati pada tugas episodik diberi nilai potensial nol (Grześ, 2017). Walaupun demikian, jaminan teoretis jangka panjang tersebut tidak otomatis menjamin peningkatan kinerja pada anggaran pelatihan terbatas. Pemberian potensial keadaan pada dasarnya setara dengan menggeser estimasi nilai awal agen (Wiewiora, 2003), yang pada jaringan saraf DQN berinteraksi langsung dengan keluaran bobot acak awal dan skala *reward* langkah dasar sehingga dapat mempercepat ataupun justru menghambat eksplorasi awal (Müller & Kudenko, 2025). Gupta et al. (2023) juga menunjukkan bahwa keterbatasan anggaran optimasi dapat membuat PBRS justru menurunkan capaian empiris dibandingkan pelatihan tanpa *shaping*, sedangkan Park et al. (2025) menemukan bahwa *reward* padat berbasis potensial memperhalus permukaan pelatihan DQN jauh lebih kuat dibandingkan PPO, sehingga respons kedua algoritma berpotensi berbeda.

Keempat, hasil perbandingan algoritma maupun perlakuan *reward* sangat dipengaruhi oleh setelan *hyperparameter* dan tata cara evaluasi. Pilihan *hyperparameter* terbukti dapat menentukan peringkat kinerja sama besarnya dengan perubahan algoritma itu sendiri (Henderson et al., 2018; Andrychowicz et al., 2021). Dalam 408 percobaan penalaan Optuna pada PPO, Ito et al. (2026) menemukan bahwa faktor diskonto menyumbang 32-38% keragaman kinerja, jauh melampaui pengaruh laju belajar (*learning rate*) sebesar 3,9%, sementara Becktepe et al. (2026) melalui 4.096 eksekusi benchmark memperlihatkan bentuk permukaan *hyperparameter* yang sangat berbeda antar-algoritma. Penelitian Özkaya dan Gauger (2026) juga memperlihatkan keterkaitan erat antara parameter *reward shaping* dan setelan *hyperparameter* DQN pada tugas parkir otonom, sedangkan Eimer et al. (2023) membuktikan bahwa mengoptimasi *hyperparameter* pada *random seed* yang sama dengan evaluasi akhir menyebabkan model terlalu menyesuaikan diri terhadap kebetulan *seed*. Oleh karena itu, perbandingan berbasis satu konfigurasi manual saja berisiko mencampuradukkan efek PBRS dengan kecocokan *hyperparameter* bawaan, sehingga optimasi otomatis menggunakan Optuna (Akiba et al., 2019) menuntut pemisahan penuh antara *seed* penalaan dan *seed* uji serta pelaporan sebaran hasil dari banyak *random seed* independen (Colas et al., 2018; Pineau et al., 2020; Agarwal et al., 2021; Bouthillier et al., 2021; Patterson et al., 2024; Mathieu et al., 2024).

Berdasarkan rangkaian temuan tersebut, penelitian ini merancang studi eksperimental komparatif berpola faktorial 2 X 2 X 2 yang membandingkan faktor algoritma (DQN dan PPO pada `stable-baselines3` 2.9.2), faktor kondisi *reward* (*Original* tanpa *shaping* dan *Original* ditambah PBRS kanonik), serta faktor strategi *hyperparameter* (setelan tetap manual dibandingkan optimasi independen menggunakan Optuna beranggaran setara). Seluruh kondisi dievaluasi pada satu varian lingkungan HighwayEnv terpilih secara ketat menggunakan *reward* asli tanpa *shaping*, metrik keselamatan berkendara, efisiensi sampel, sebaran antar-*seed*, dan biaya komputasi tanpa mengasumsikan keunggulan PBRS sejak awal. Algoritma *Advantage Actor-Critic* (A2C) tidak disertakan guna menjaga keseimbangan desain faktorial serta batas anggaran komputasi, bukan karena anggapan bahwa PPO bawaan identik dengan A2C (Huang et al., 2022).

### 1.2 Rumusan Masalah

Berdasarkan uraian latar belakang tersebut, permasalahan utama dalam penelitian ini adalah bagaimana pengaruh *Potential-Based Reward Shaping* (PBRS), strategi pemilihan *hyperparameter* (konfigurasi tetap manual dibandingkan optimasi Optuna independen), serta interaksi keduanya terhadap kinerja berkendara tanpa *shaping*, keselamatan, efisiensi pembelajaran, stabilitas lintas *seed*, dan biaya komputasi algoritma DQN maupun PPO pada simulasi `highway-env`. Permasalahan utama tersebut dirinci menjadi empat rumusan masalah berikut:

1. Bagaimana pengaruh penambahan *Potential-Based Reward Shaping* (PBRS) terhadap kinerja *return* evaluasi tanpa *shaping*, kecepatan rata-rata, tingkat tabrakan, *sample efficiency*, dan stabilitas lintas *seed* dibandingkan pelatihan menggunakan *reward* asli lingkungan saja pada anggaran pelatihan serta kriteria evaluasi yang sama?
2. Bagaimana perbandingan kinerja evaluasi akhir tanpa *shaping*, perilaku keselamatan, varians antar-*seed*, dan total biaya komputasi antara konfigurasi *hyperparameter* tetap manual dan optimasi *hyperparameter* independen menggunakan Optuna?
3. Apakah arah atau besaran pengaruh PBRS terhadap kinerja evaluasi akhir dan efisiensi pembelajaran bergantung pada strategi pemilihan *hyperparameter* yang digunakan (interaksi Kondisi *Reward* X Strategi *Hyperparameter*)?
4. Apakah pengaruh utama PBRS, pengaruh utama strategi pemilihan *hyperparameter*, serta interaksi dua arah keduanya berbeda arah atau besarannya antara algoritma *off-policy* DQN dan algoritma *on-policy* PPO?

### 1.3 Maksud dan Tujuan

Penelitian ini bermaksud mengevaluasi secara empiris pengaruh PBRS kanonik dan strategi pemilihan *hyperparameter* terhadap pembelajaran agen DQN dan PPO pada simulasi berkendara jalan tol menggunakan `highway-env` 1.12.1 dan `stable-baselines3` 2.9.2 dengan evaluasi akhir berbasis tujuan tugas asli tanpa *shaping*. Adapun tujuan penelitian ini adalah:

1. Menganalisis dan membandingkan pengaruh penambahan PBRS terhadap pelatihan menggunakan *reward* asli lingkungan saja pada aspek *return* evaluasi tanpa *shaping*, kecepatan rata-rata, tingkat tabrakan, tingkat penyelesaian bebas tabrakan, *sample efficiency*, serta stabilitas kinerja lintas *random seed*.
2. Menganalisis dan membandingkan kinerja evaluasi akhir tanpa *shaping*, perilaku keselamatan, varians antar-*seed*, serta total biaya komputasi antara strategi konfigurasi *hyperparameter* tetap manual dan optimasi Optuna independen dengan pemisahan ketat *seed* penalaan dan *seed* uji.
3. Menguji dan menganalisis interaksi antara kondisi *reward* dan strategi pemilihan *hyperparameter* (Kondisi *Reward* X Strategi *Hyperparameter*) guna mengetahui apakah pengaruh PBRS bergantung pada penggunaan konfigurasi tetap atau optimasi Optuna.
4. Membandingkan perbedaan arah maupun besaran efek utama PBRS, efek strategi *hyperparameter*, serta interaksi tiga arah (*Algoritma* X *Kondisi Reward* X *Strategi Hyperparameter*) antara algoritma DQN dan PPO berdasarkan statistik sebaran lintas *random seed* independen serta interval kepercayaan *bootstrap* 95%.

### 1.4 Batasan Masalah

Agar pengujian tetap terkendali dan hasil dapat ditafsirkan secara terukur, ruang lingkup penelitian dibatasi pada ketentuan berikut:

1. **Algoritma yang diuji.** Penelitian membandingkan implementasi standar DQN (*off-policy value-based*) dan PPO (*on-policy clipped actor-critic*) pada pustaka `stable-baselines3` versi 2.9.2. Pengembangan lanjutan seperti Double DQN, Dueling DQN, *Prioritized Experience Replay*, maupun A2C tidak diikutsertakan dalam eksperimen utama guna menjaga kesetaraan cakupan desain faktorial; eksklusi A2C merupakan batasan ruang lingkup komputasi karena kesetaraan antara PPO dan A2C hanya muncul pada pengaturan khusus satu kali pembaruan tanpa pembatasan rasio maupun normalisasi (Huang et al., 2022).
2. **Lingkungan simulasi.** Eksperimen utama dijalankan pada satu tugas simulasi jalan tol `highway-env` versi 1.12.1 melalui antarmuka Gymnasium 1.4.0, yakni varian `highway-fast-v0` (frekuensi simulasi fisika 5 Hz, 3 lajur jalan tol, 20 kendaraan sekitar, batas durasi maksimum 30 detik, dan jarak awal `ego_spacing` 1,5) yang dikunci melalui perbandingan empiris pada studi pendahuluan terhadap varian `highway-v0`.
3. **Kondisi** *reward*. Perbandingan dilakukan antara *reward* bawaan lingkungan (*Original*) dan *reward* bawaan ditambah suku *shaping* PBRS kanonik yang menetapkan nilai potensial nol pada keadaan terminal sejati serta menyamakan faktor diskonto *shaping* dengan faktor diskonto agen. Koefisien fungsi potensial dibekukan di luar pencarian Optuna agar pencarian *hyperparameter* tidak bercampur dengan penyetelan fungsi *reward* (Özkaya & Gauger, 2026).
4. **Strategi penalaan parameter.** Strategi *Fixed* menggunakan *hyperparameter* hasil penalaan manual studi pendahuluan yang dipertahankan identik antara kondisi *Original* dan PBRS pada tiap algoritma. Strategi Optuna menjalankan studi optimasi terpisah pada setiap sel beroptimasi dengan ruang pencarian, jumlah *trial*, dan anggaran langkah yang setara, dinilai berdasarkan *return* validasi tanpa *shaping* pada *seed* penalaan yang terpisah penuh dari *seed* pengujian akhir (Eimer et al., 2023). Setiap *trial* Optuna dilatih menggunakan dua *training seed* terpisah (`seed 200` dan `201`) untuk menekan risiko *overfitting* pada satu inisialisasi acak sambil tetap menjaga batas biaya komputasi pencarian sebelum konfigurasi terpilih dilatih ulang pada `20` *seed* pengujian independen.
5. **Evaluasi dan replikasi.** Penilaian akhir dilakukan secara deterministik menggunakan *reward* asli tanpa *shaping* dengan unit analisis berupa *random seed* independen, bukan episode individual dari satu model yang sama (Colas et al., 2018; Bouthillier et al., 2021). Pelaporan mencakup seluruh data per *seed*, metrik kinerja, keselamatan, efisiensi sampel, serta sebaran ketidakpastian.
6. **Batasan generalisasi.** Hasil penelitian berlaku khusus pada simulasi kinematika dua dimensi `highway-env`, implementasi `stable-baselines3` 2.9.2, fungsi potensial yang ditetapkan, serta anggaran komputasi studi ini. Temuan simulasi tidak dapat diklaim sebagai bukti keselamatan atau kesiapan penerapan kendaraan otonom pada lalu lintas jalan raya nyata (Kaur et al., 2021; Dulac-Arnold et al., 2021).

### 1.5 Kegunaan Hasil

Penelitian ini diharapkan memberikan dua manfaat utama berikut:

1. **Kegunaan empiris.** Memberikan bukti kuantitatif terkendali mengenai kapan dan bagaimana PBRS kanonik memengaruhi pembelajaran, keselamatan, dan stabilitas DQN serta PPO pada tugas berkendara multi-lajur, sekaligus memperjelas sejauh mana efek tersebut berubah ketika konfigurasi *hyperparameter* dioptimasi secara independen menggunakan Optuna.
2. **Kegunaan metodologis.** Menyediakan rancangan *pipeline* eksperimen yang terstruktur, terdokumentasi versi perangkat lunaknya, memisahkan pencatatan *reward* asli dan suku *shaping*, serta menjaga pemisahan *seed* penalaan dan pengujian sehingga dapat dijadikan acuan praktis bagi studi komparatif DRL pada lingkungan simulasi.

### 1.6 Sistematika Penulisan

Penulisan Tugas Akhir disusun dalam lima bab dengan pembagian sebagai berikut:

1. **BAB I PENDAHULUAN.** Menguraikan latar belakang masalah, rumusan masalah, maksud dan tujuan, batasan masalah, kegunaan hasil, serta sistematika penulisan Tugas Akhir.
2. **BAB II LANDASAN TEORI.** Membahas kerangka metodologi penelitian eksperimental komparatif dan reprodusibilitas, teori dasar *reinforcement learning*, pengenalan fungsi nilai dan DRL, mekanisme tingkat tinggi DQN dan PPO, rekayasa *reward* dan PBRS, optimasi *hyperparameter* dengan Optuna, simulasi berkendara HighwayEnv, prinsip evaluasi statistik, tinjauan penelitian terkait beserta kesenjangan, serta perangkat lunak yang digunakan.
3. **BAB III METODOLOGI PENELITIAN DAN RANCANGAN EKSPERIMEN.** Menjelaskan gambaran umum penelitian beserta diagram alur kerja eksperimen, gambaran umum perangkat lunak beserta spesifikasi perangkat keras dan versi pustaka, rancangan faktorial 2 X 2 X 2, enam tahap studi pendahuluan (`P1`-`P6`) untuk mengunci keputusan eksperimen, lingkungan simulasi terpilih `highway-fast-v0`, implementasi dan konfigurasi tetap DQN dan PPO, *reward* asli dan *wrapper* PBRS, optimasi *hyperparameter* dengan Optuna, pembagian *random seed* serta protokol pelatihan, dan metrik evaluasi serta rencana analisis perbandingan.
4. **BAB IV IMPLEMENTASI DAN PENGUJIAN.** Memaparkan implementasi sistem eksperimen, verifikasi teknis, hasil studi pendahuluan, pelaksanaan pelatihan dan evaluasi delapan kombinasi eksperimen utama, penyajian data per *seed*, kurva pembelajaran, serta analisis statistik dan pembahasan atas seluruh rumusan masalah.
5. **BAB V KESIMPULAN DAN SARAN.** Menyajikan jawaban langsung atas seluruh rumusan masalah berdasarkan bukti pengujian, keterbatasan penelitian, dan saran bagi penelitian lanjutan.

## BAB II LANDASAN TEORI

### 2.1 Metodologi Penelitian

Penelitian ini menggunakan pendekatan kuantitatif eksperimental komparatif untuk mengevaluasi pengaruh faktor perlakuan terhadap keluaran terukur dalam kondisi terkendali. Dalam eksperimen *reinforcement learning*, algoritma pembelajaran, formulasi *reward*, dan strategi penalaan *hyperparameter* berperan sebagai variabel perlakuan, sedangkan spesifikasi lingkungan simulasi, ruang observasi, ruang aksi, anggaran interaksi lingkungan, serta aturan evaluasi dipertahankan seragam pada seluruh kondisi uji (Henderson et al., 2018; Bouthillier et al., 2021). Pengendalian faktor eksternal diperlukan agar selisih kinerja dan tingkat keselamatan dapat diatribusikan secara langsung kepada faktor desain yang dibandingkan, bukan kepada perbedaan implementasi pustaka atau ketidaksamaan jadwal evaluasi.

#### 2.1.1 Penelitian Eksperimental Komparatif

Desain eksperimen dalam penelitian ini disusun sebagai faktorial penuh 2 X 2 X 2 yang memadukan faktor algoritma (DQN dan PPO), faktor kondisi *reward* (*Original* dan PBRS), serta faktor strategi *hyperparameter* (*Fixed* dan Optuna HPO), menghasilkan delapan kombinasi perlakuan utama. Pembandingan antara algoritma *off-policy* DQN dan algoritma *on-policy* PPO memerlukan ketelitian metodologis karena kedua keluarga algoritma memanfaatkan anggaran langkah interaksi secara berbeda. Pada jumlah langkah interaksi lingkungan yang sama, DQN dapat melakukan pembaruan gradien berulang kali memakai sampel ulang dari *replay buffer*, sedangkan PPO mengumpulkan segmen *rollout* berurutan dari kebijakan aktif lalu memperbarui bobot jaringan selama beberapa pengulangan pada segmen tersebut (Mnih et al., 2015; Schulman et al., 2017). Oleh sebab itu, penyamaan total langkah interaksi lingkungan mengendalikan kuota pengalaman dari simulator, namun tetap menuntut pencatatan biaya waktu komputasi sebagai variabel pembanding tersendiri (Yildiz et al., 2026).

Selain kesetaraan anggaran interaksi, validitas perbandingan *Fixed* terhadap Optuna bergantung pada isolasi *seed* dan kesetaraan anggaran pencarian. Eimer et al. (2023) membuktikan bahwa mengoptimasi *hyperparameter* menggunakan *random seed* yang sama dengan evaluasi akhir menghasilkan skor optimis yang gagal tergeneralisasi ke inisialisasi baru. Untuk mencegah kebocoran evaluasi (*evaluation leakage*), seluruh uji coba penalaan Optuna dalam penelitian ini dibatasi hanya melihat *seed* penalaan dan validasi internal, sementara konfigurasi terpilih dilatih ulang dari awal pada himpunan *seed* pengujian terpisah (Eimer et al., 2023; Patterson et al., 2024).

#### 2.1.2 Reprodusibilitas dan Validitas Statistik Eksperimen

Reprodusibilitas eksperimen komputasional menuntut pencatatan eksplisit atas seluruh sumber variasi, meliputi versi bahasa pemrograman dan pustaka, spesifikasi perangkat keras, konfigurasi penuh lingkungan dan algoritma, nilai *random seed*, serta prosedur evaluasi (Pineau et al., 2020; Huang et al., 2024). Pada pembelajaran DRL, inisialisasi bobot jaringan saraf, urutan eksplorasi acak, stokastisitas kebijakan, pengambilan sampel acak pelatihan, dan variasi awal lalu lintas simulator menyebabkan keragaman hasil antar-proses pelatihan meskipun kode dan konfigurasi identik (Henderson et al., 2018; Colas et al., 2018).

Karena itu, penelitian ini menetapkan satu proses pelatihan independen per *random seed* sebagai satu unit analisis statistik. Episode evaluasi yang dijalankan setelah pelatihan selesai merupakan pengamatan berulang atas satu kebijakan terlatih yang sama, sehingga harus dirata-ratakan terlebih dahulu per *seed* sebelum masuk ke analisis perbandingan lintas kondisi (Colas et al., 2018; Bouthillier et al., 2021; Patterson et al., 2024). Memperlakukan episode evaluasi dari satu model sebagai sampel independen akan menggelembungkan ukuran sampel semu dan menghasilkan kesimpulan yang keliru. Sebagai pelengkap, ukuran titik tunggal seperti rerata aritmetika dipasangkan dengan *Interquartile Mean* (IQM), median, *interquartile range* (IQR), simpangan baku, dan interval kepercayaan *percentile bootstrap* non-parametrik 95% agar sebaran hasil serta ketidakpastian estimasi tetap terbaca utuh (Agarwal et al., 2021; Mathieu et al., 2024).

### 2.2 Teori Khusus Tugas Akhir

#### 2.2.1 Reinforcement Learning dan Markov Decision Process

*Reinforcement learning* (RL) memodelkan pembelajaran pengambilan keputusan berurutan melalui interaksi berulang antara agen dan lingkungan dinamis tanpa pengawasan label benar-salah secara langsung (Sutton & Barto, 2016). Kerangka matematis yang umum digunakan untuk menggambarkan interaksi tersebut adalah *Markov Decision Process* (MDP), yang tersusun atas himpunan keadaan lingkungan (*state*), himpunan aksi yang dapat dipilih agen (*action*), mekanisme transisi dari satu keadaan ke keadaan berikutnya, fungsi *reward* skalar, serta faktor diskonto yang menimbang pentingnya *reward* masa depan dibandingkan *reward* saat ini. Pada setiap langkah waktu diskret, agen mengamati kondisi saat ini, memilih satu aksi berdasarkan kebijakannya (*policy*), menerima nilai *reward* serta kondisi baru dari lingkungan, lalu mengulangi siklus tersebut hingga episode berakhir. Asumsi Markov menyatakan bahwa kondisi saat ini sudah merangkum seluruh informasi relevan yang menentukan peluang transisi dan *reward* ke depan tanpa memerlukan jejak riwayat panjang sebelumnya (Sutton & Barto, 2016).

Dalam penerapan simulasi, perbedaan antara keadaan penuh dan observasi perlu diperhatikan secara cermat. Ketika sensor atau jangkauan persepsi agen hanya menampilkan beberapa kendaraan terdekat di sekitar kendaraan utama (*ego*), agen sebenarnya bekerja di atas gambaran parsial dari keadaan simulator penuh (Sutton & Barto, 2016; Leurent, 2018). Tujuan pelatihan adalah menemukan kebijakan terbaik yang memaksimalkan akumulasi *reward* terdiskonto sepanjang episode. Nilai faktor diskonto mengatur sejauh mana agen mementingkan dampak jangka panjang dibandingkan keuntungan sesaat, sedangkan proses pelatihan menuntut keseimbangan antara eksplorasi (mencoba aksi baru yang belum pasti hasilnya) dan eksploitasi (memilih aksi dengan perkiraan *reward* tertinggi sejauh ini). Selain itu, standar Gymnasium modern membedakan secara tegas dua jenis akhir episode, yaitu terminasi sejati (`terminated`) ketika episode benar-benar usai karena kegagalan atau tercapainya kondisi akhir, dan pemotongan batas waktu (`truncated`) ketika simulasi dihentikan semata-mata karena durasi maksimum tercapai (Kwiatkowski et al., 2025). Pembedaan ini krusial agar estimasi nilai masa depan tidak ikut dinolkan pada episode yang sekadar habis waktu, karena pencampuradukan keduanya merusak estimasi pembelajaran maupun validitas *reward shaping* episodik (Grześ, 2017; Kwiatkowski et al., 2025).

#### 2.2.2 Fungsi Nilai dan Pendekatan Pembaruan

Untuk mengevaluasi kualitas suatu kebijakan, *reinforcement learning* menggunakan dua konsep ukuran nilai utama, yaitu fungsi nilai keadaan (*state-value function*) yang memperkirakan total *reward* harapan mulai dari suatu keadaan tertentu, dan fungsi nilai aksi (*action-value function*) yang memperkirakan total *reward* harapan setelah mengambil suatu aksi spesifik pada keadaan tersebut (Sutton & Barto, 2016). Selisih antara nilai suatu aksi spesifik terhadap rata-rata nilai keadaan tempat aksi tersebut diambil dikenal sebagai nilai *advantage*, yang menunjukkan apakah suatu aksi lebih baik atau lebih buruk dibandingkan kebiasaan kebijakan saat itu. Hubungan timbal balik antara nilai keadaan saat ini dengan *reward* langsung ditambah nilai terdiskonto keadaan berikutnya dirumuskan melalui prinsip rekursif Bellman, sehingga agen dapat memperbaiki perkiraan nilai jangka panjang cukup dengan membandingkan estimasi antar-langkah yang berurutan tanpa harus menunggu episode selalu selesai (Sutton & Barto, 2016).

Berdasarkan cara mengumpulkan dan memanfaatkan data pengalaman untuk memperbarui nilai maupun kebijakan tersebut, algoritma RL terbagi ke dalam dua pendekatan utama (Sutton & Barto, 2016). Pendekatan *off-policy* memisahkan kebijakan yang digunakan untuk menjelajahi lingkungan dari kebijakan target yang sedang dioptimasi, sehingga agen dapat menyimpan pengalaman lampau dan menggunakannya berulang kali selama pelatihan. Sebaliknya, pendekatan *on-policy* memperkirakan nilai dan arah pembaruan langsung dari lintasan pengalaman terbaru yang dihasilkan oleh kebijakan aktif saat itu, sehingga sampel lama segera ditinggalkan begitu bobot kebijakan berubah.

#### 2.2.3 Deep Reinforcement Learning

Ketika ruang keadaan bersifat kontinu atau memiliki banyak fitur sekaligus, seperti posisi serta kecepatan relatif beberapa kendaraan di jalan tol secara bersamaan, penyusunan tabel nilai diskret menjadi tidak praktis lagi. *Deep reinforcement learning* (DRL) mengatasi keterbatasan tersebut dengan menggantikan tabel nilai atau aturan kebijakan menggunakan jaringan saraf tiruan sebagai pengaproksimasi fungsi (Mnih et al., 2013, 2015). Kendati jauh lebih fleksibel untuk data kontinu berdimensi tinggi, kombinasi antara jaringan saraf tiruan, pembaruan berbasis estimasi antar-langkah (*bootstrapping*), dan distribusi data yang terus bergeser seiring membaiknya kebijakan dapat memicu ketidakstabilan pelatihan.

Kajian empiris memperlihatkan bahwa stabilitas pelatihan DRL sangat bergantung pada penanganan korelasi antar-langkah berurutan, target pembelajaran yang ikut bergerak, skala *reward*, inisialisasi awal jaringan, serta detail implementasi kode (Mnih et al., 2015; Henderson et al., 2018; Andrychowicz et al., 2021). Henderson et al. (2018) membuktikan bahwa perbedaan kecil pada implementasi atau setelan *hyperparameter* antar-pustaka sering menghasilkan selisih kinerja yang lebih besar dibandingkan perbedaan nama algoritmanya sendiri. Karena itu, penelitian ini menggunakan satu basis kode terstandardisasi bersama melalui pustaka `stable-baselines3` (Raffin et al., 2021) agar perbandingan antar-algoritma terbebas dari bias perbedaan implementasi.

#### 2.2.4 Deep Q-Network (DQN)

*Deep Q-Network* (DQN) merupakan algoritma DRL *off-policy* berbasis nilai yang dirancang untuk ruang aksi diskret melalui gabungan jaringan saraf tiruan dan tiga mekanisme penstabil utama (Mnih et al., 2013, 2015). Pertama, *replay buffer* (*experience replay buffer*) menyimpan riwayat transisi pengalaman lalu mencuplik sampel pelatihan secara acak untuk memutus keterkaitan berurutan antar-langkah berkendara yang berdekatan. Kedua, jaringan target (*target network*) mempertahankan salinan bobot jaringan rujukan tetap beku selama selang langkah tertentu sebelum diselaraskan ulang, sehingga target nilai pembaruan tidak berosilasi liar pada setiap langkah gradien (Mnih et al., 2015). Ketiga, eksplorasi *epsilon-greedy* menyeimbangkan pengumpulan pengalaman dengan memilih aksi acak pada probabilitas yang menurun bertahap sepanjang fase awal pelatihan dan memilih aksi bernilai tertinggi di luar peluang acak tersebut.

Dalam implementasi standar pada `stable-baselines3` 2.9.2, varian DQN yang digunakan adalah bentuk baku satu langkah tanpa perluasan Double DQN, Dueling DQN, ataupun *Prioritized Experience Replay*, memakai fungsi kerugian *Huber loss* untuk meredam lonjakan gradien dari kesalahan estimasi ekstrem. Karena memprediksi nilai diskret untuk setiap pilihan aksi secara langsung, DQN cocok berpasangan dengan aksi taktis diskret pada simulasi jalan tol, walaupun tetap memiliki kecenderungan melebih-lebihkan perkiraan nilai aksi serta mendorong manuver berpindah lajur yang agresif bila jadwal target dan eksplorasi belum dikalibrasi dengan tepat (Ghasemi, 2025; Liu, 2026; Sachdeva et al., 2024).

#### 2.2.5 Proximal Policy Optimization (PPO)

*Proximal Policy Optimization* (PPO) adalah algoritma *on-policy* berarsitektur *actor-critic* yang melatih jaringan aktor untuk menghasilkan probabilitas pemilihan aksi bersama jaringan kritik yang memprediksi nilai keadaan sebagai pembanding (Schulman et al., 2017). Pada setiap siklus pembaruan, agen mengumpulkan segmen lintasan pengalaman menggunakan kebijakan aktifnya, lalu menghitung perkiraan nilai *advantage* setiap aksi menggunakan metode *Generalized Advantage Estimation* (GAE) untuk menyeimbangkan ketepatan perkiraan jangka panjang terhadap keragaman sampel (Schulman et al., 2017). Pada implementasi baku `stable-baselines3` 2.9.2, nilai *advantage* tersebut dinormalisasi pada level *minibatch* agar besaran sinyal pembaruan kebijakan lebih stabil terhadap variasi skala *reward* (Raffin et al., 2021).

Untuk menjaga agar satu siklus pembaruan multi-*epoch* tidak merusak kebijakan secara tiba-tiba, PPO menggunakan objektif terklip (*clipped surrogate objective*) yang membatasi seberapa jauh rasio perubahan peluang kebijakan baru boleh menyimpang dari kebijakan lama, disertai komponen kerugian prediksi kritik dan bonus entropi untuk menjaga keberagaman eksplorasi (Schulman et al., 2017). Meskipun sekilas memiliki struktur *actor-critic* yang mirip dengan *Advantage Actor-Critic* (A2C) yang dikembangkan sebelumnya (Mnih et al., 2016), kajian Huang et al. (2022) membuktikan bahwa kesetaraan PPO dan A2C hanya berlaku ketika PPO dijalankan dalam pengaturan khusus satu kali *epoch* tanpa normalisasi *advantage*, tanpa pembatasan *clipping*, dan memakai *optimizer* serta setelan tertentu. Dalam konfigurasi standar multi-*epoch* dengan *optimizer* Adam, PPO memperlihatkan kestabilan pembaruan tersendiri sekaligus tetap peka terhadap ukuran *minibatch*, panjang segmen *rollout*, dan skala *reward* komposit (Andrychowicz et al., 2021; Jaeger et al., 2025).

#### 2.2.6 Rekayasa Reward dan Tantangan Spesifikasi

*Reward engineering* berfokus merancang atau menyetel fungsi *reward* utama agar mencerminkan tujuan domain berkendara secara utuh, mencakup ketepatan laju kendaraan, jarak aman, kepatuhan lajur, dan pencegahan tabrakan (Abouelazm et al., 2024; Ibrahim et al., 2024). Namun, penambahan suku penalti atau bonus secara langsung ke fungsi *reward* utama, misalnya memberi penalti bertingkat berdasarkan kedekatan jarak (Petryshyn et al., 2024) atau medan potensial buatan yang menggantikan struktur *reward* bawaan (Lin et al., 2022), pada dasarnya menciptakan masalah optimasi baru yang berbeda dari masalah awal (Ibrahim et al., 2024; Roy, 2024). Perubahan bobot komposit yang tampak ringan berpotensi menggeser kecenderungan agresivitas manuver (Ye et al., 2026) atau memicu *reward hacking*, yakni ketika agen mengumpulkan skor *reward* proksi tinggi tanpa benar-benar mengemudi secara selamat dan efisien (Leike et al., 2017; Laidlaw et al., 2025; Shu et al., 2025). Karena alasan tersebut, kajian *reward shaping* yang terkontrol mewajibkan fungsi *reward* asli dipertahankan utuh serta mewajibkan evaluasi akhir diukur murni di atas *reward* asli beserta indikator keselamatan nyata (Leike et al., 2017; Ibrahim et al., 2024).

#### 2.2.7 Potential-Based Reward Shaping (PBRS)

*Potential-Based Reward Shaping* (PBRS) yang diperkenalkan oleh Ng et al. (1999) menyediakan mekanisme formal untuk menambahkan sinyal bimbingan antara langkah tanpa menggeser himpunan kebijakan optimal masalah asli. Suku tambahan *shaping* $F(s, s')$ dibentuk dari selisih nilai potensial keadaan terdiskonto ketika agen berpindah dari keadaan $s$ menuju keadaan $s'$:

$$F(s, s') = \gamma \Phi(s') - \Phi(s)$$

Keterangan: $F(s, s')$ menyatakan suku *reward* tambahan dari transisi keadaan $s$ ke $s'$, $\gamma$ menyatakan faktor diskonto yang nilainya disamakan dengan faktor diskonto agen pembelajaran, dan $\Phi(s)$ menyatakan fungsi potensial bernilai riil terbatas yang memetakan kualitas suatu keadaan. Sinyal *reward* yang diterima agen selama proses pelatihan, $R'(s, a, s')$, kemudian dihitung dengan menjumlahkan *reward* asli lingkungan $R(s, a, s')$ dengan suku tambahan $F(s, s')$ sebagai berikut:

$$R'(s, a, s') = R(s, a, s') + F(s, s')$$

Selama rentang satu lintasan episode, bagian potensial tengah antar-langkah berurutan saling menghilangkan secara berantai (*telescoping*), sehingga total kontribusi sinyal *shaping* sepanjang lintasan hanya menyisakan pengaruh nilai potensial di awal episode dan di akhir episode (Ng et al., 1999). Secara teoretis, penambahan suku potensial tersebut bersifat perlu dan cukup untuk menjaga agar kebijakan optimal pada lingkungan pelatihan tetap sejalan dengan kebijakan optimal pada lingkungan asli tanpa *shaping* apabila fungsi potensial bekerja di atas keadaan Markov penuh (Ng et al., 1999). Namun, ketika fungsi potensial dihitung dari matriks observasi parsial seperti pengamatan kinematika terbatas pada simulator jalan tol, jaminan teoretis tersebut berperan sebagai landasan perancangan dan dampaknya terhadap perilaku akhir tetap wajib dibuktikan secara empiris menggunakan *reward* asli tanpa *shaping*.

Dalam penerapan PBRS pada tugas simulasi DRL episodik di penelitian ini, tiga ketentuan metodologis perlu dijaga secara ketat:

1. **Nilai potensial nol pada terminasi sejati.** Pada tugas episodik yang panjang episodenya bervariasi tergantung keberhasilan atau kegagalan agen, suku sisa potensial di ujung episode dapat memengaruhi pilihan waktu berakhir apabila tidak bernilai nol. Karena itu, fungsi potensial pada setiap keadaan terminal sejati akibat tabrakan wajib ditetapkan bernilai nol, begitu pula pada terminasi keluar jalur apabila opsi penghentian keluar jalur diaktifkan (Grześ, 2017). Sebaliknya, apabila episode berhenti semata-mata akibat batas waktu maksimum (*truncated*), nilai potensial akhir tetap dipertahankan karena lintasan berkendara sejatinya masih berlanjut (Kwiatkowski et al., 2025).
2. **Pemisahan PBRS statis dari variasi lanjutan lainnya.** Penelitian ini memfokuskan pengujian pada PBRS statis kanonik dengan fungsi potensial yang bergantung murni pada keadaan saat ini, berbeda dari varian dinamis yang menyertakan perubahan potensial terhadap waktu (Devlin & Kudenko, 2012), *shaping* berbasis *bootstrapping* nilai (Adamczyk et al., 2025), potensial hasil meta-pembelajaran atau metrik bisimulasi (Zou et al., 2019; Wang et al., 2023), integrasi motivasi intrinsik (Forbes et al., 2024a, 2024b), maupun potensial hierarkis berprioritas (Berducci et al., 2025).
3. **Interaksi dengan prediksi awal jaringan dan anggaran terbatas.** Wiewiora (2003) menunjukkan bahwa pada pembelajaran berbasis tabel, PBRS setara secara aljabar dengan memberi inisialisasi nilai awal setinggi nilai potensial pada setiap keadaan. Mengembangkan temuan tersebut ke DQN, Müller dan Kudenko (2025) membuktikan bahwa keluaran awal jaringan saraf yang tidak bernilai nol berinteraksi langsung dengan skala serta arah fungsi potensial dan *reward* langkah dasar, yang berpotensi membantu ataupun justru menghambat eksplorasi pada anggaran pelatihan terbatas. Temuan Gupta et al. (2023) serta Behboudian et al. (2022) juga menegaskan bahwa perancangan fungsi potensial heuristik tetap dapat menghasilkan degradasi empiris pada anggaran pelatihan berhingga walaupun jaminan asimtotiknya terpenuhi.

#### 2.2.8 Hyperparameter Optimization dan Kerangka Optuna

Kinerja serta peringkat relatif algoritma DRL sangat bergantung pada nilai *hyperparameter* seperti *learning rate*, faktor diskonto, kapasitas jaringan saraf, ukuran *replay buffer* atau panjang *rollout*, jadwal penurunan eksplorasi, serta bobot komponen kerugian (Henderson et al., 2018; Andrychowicz et al., 2021; Becktepe et al., 2026). Penalaan manual berbasis coba-coba sulit diulang oleh peneliti lain karena batas anggarannya tidak tercatat eksplisit serta rentan bias apabila peneliti lebih terbiasa menyetel satu algoritma tertentu dibandingkan algoritma pembandingnya (Eimer et al., 2023; Chen et al., 2024). Penggabungan parameter fungsi *reward* dan parameter algoritma ke dalam satu proses optimasi Bayesian sekaligus, sebagaimana diamati Özkaya dan Gauger (2026), memperlihatkan ketergantungan kuat di antara keduanya, sehingga pada studi ini koefisien potensial PBRS dibekukan di luar ruang pencarian HPO agar efek PBRS tetap terukur terpisah.

Optuna (Akiba et al., 2019) mengelola kampanye *hyperparameter optimization* (HPO) melalui struktur empat komponen, yakni pengelola eksperimen (*Study*), evaluasi satuan kandidat (*Trial*) dengan definisi ruang pencarian bersyarat secara dinamis, fungsi objektif (*Objective Function*) yang menilai kualitas kandidat menggunakan metrik evaluasi tanpa *shaping*, serta algoritma pencuplikan Bayesian *Tree-structured Parzen Estimator* (TPE) yang dipadukan dengan penghentian dini uji coba lambat (*MedianPruner*) berjeda pemanasan (Falkner et al., 2018). Setelah sejumlah *trial* acak awal selesai, pencuplikan TPE memisahkan riwayat percobaan menjadi kelompok berkinerja baik dan kelompok berkinerja kurang baik, lalu memodelkan sebaran peluang masing-masing kelompok untuk mengusulkan kandidat baru yang lebih mendekati kelompok baik dan menjauhi kelompok buruk. Sementara itu, jeda pemanasan (*warmup*) pada *MedianPruner* menunda pemangkasan pada langkah awal pelatihan agar kandidat yang membutuhkan waktu pemanasan lebih panjang, seperti pengisian *replay buffer* dan penurunan eksplorasi awal pada DQN, tidak dihentikan sebelum pola belajarnya terbentuk. Untuk menjaga syarat invariansi kebijakan Ng et al. (1999) pada setiap kandidat yang diuji Optuna di kondisi PBRS, nilai faktor diskonto yang dicuplik untuk agen wajib diselaraskan langsung menjadi faktor diskonto pembentuk *shaping* sebelum pelatihan kandidat dijalankan, sementara dominasi faktor diskonto terhadap keragaman skor PPO (Ito et al., 2026) menjadikan parameter tersebut bagian krusial dalam perbandingan *Fixed* terhadap Optuna.

#### 2.2.9 Lingkungan Simulasi Berkendara Jalan Tol (HighwayEnv)

HighwayEnv (Leurent, 2018; versi terpasang 1.12.1) menyediakan simulasi pengambilan keputusan berkendara multi-lajur di atas standar Gymnasium (Kwiatkowski et al., 2025). Kendaraan utama (*ego*) bergerak di antara arus kendaraan sekitar yang perilakunya dimodelkan menggunakan model pengikut-kendaraan IDM dan model pemilihan lajur MOBIL (Bécsi et al., 2018; Leurent, 2018; Liu, 2026). Spesifikasi lingkungan HighwayEnv versi 1.12.1 bagi kedua kandidat varian jalan tol (`highway-v0` dan `highway-fast-v0`) mencakup lima komponen berikut:

1. **Ruang observasi (`Kinematics`).** Agen menerima matriks bernilai kontinu berisi informasi kendaraan utama pada baris pertama dan hingga empat kendaraan terdekat yang terlihat di depan maupun di samping pada empat baris berikutnya, mencakup penanda keberadaan, posisi relatif arah maju dan menyamping, serta kecepatan relatif pada kedua sumbu yang dinormalisasi dan dibatasi nilainya agar seragam.
2. **Ruang aksi (`DiscreteMetaAction`).** Agen memilih satu dari lima perintah manuver taktis diskret pada setiap langkah keputusan, yakni pindah ke lajur kiri, mempertahankan kondisi saat ini, pindah ke lajur kanan, mempercepat laju, atau memperlambat laju.
3. **Fungsi** *reward* **asli.** Fungsi *reward* bawaan menjumlahkan komponen kecepatan maju kendaraan dalam rentang kecepatan sasaran, komponen penghargaan berada di lajur kanan, dan penalti besar apabila terjadi tabrakan dengan bobot bawaan lingkungan, kemudian menormalkan total nilainya ke rentang nol hingga satu serta mengalikan hasilnya dengan penanda apakah kendaraan masih berada di atas badan jalan. Pemberian bonus khusus perpindahan lajur tidak aktif pada konfigurasi bawaan lingkungan.
4. **Terminasi terhadap pemotongan waktu.** Pada konfigurasi bawaan lingkungan (`offroad_terminal = False`), simulasi menandai terminasi sejati ketika kendaraan mengalami tabrakan, sedangkan keluar dari badan jalan menolkan komponen *reward* berada di atas jalan tanpa menghentikan episode secara langsung. Selain itu, himpunan aksi diskret `DiscreteMetaAction` membatasi perpindahan target lajur tetap di dalam rentang lajur yang tersedia, sedangkan pemotongan batas waktu terjadi ketika durasi simulasi episode mencapai batas maksimum tanpa mengalami tabrakan.
5. **Perbedaan dua kandidat varian.** Varian `highway-v0` dan `highway-fast-v0` memiliki dua puluh empat kunci konfigurasi yang sama persis dan berbeda tepat pada lima parameter: frekuensi simulasi fisika (15 Hz terhadap 5 Hz), jumlah lajur jalan tol (4 lajur terhadap 3 lajur), jumlah kendaraan lalu lintas (50 kendaraan terhadap 20 kendaraan), batas durasi episode (40 detik terhadap 30 detik), serta jarak awal antar-kendaraan saat mulai (skala 2 terhadap 1,5). Karena kelima perbedaan tersebut memengaruhi kepadatan arus kendaraan dan batas atas akumulasi *reward* episode, studi pendahuluan membandingkan keduanya dan mengunci `highway-fast-v0` sebagai satu-satunya varian untuk seluruh eksperimen utama pada Bab III, dengan kesimpulan yang tetap terbatas pada simulasi kinematika dua dimensi (Berta et al., 2024; Czechowski et al., 2025; Dulac-Arnold et al., 2021).

#### 2.2.10 Evaluasi Kinerja, Efisiensi Sampel, Stabilitas, dan Analisis Perbandingan

Evaluasi kinerja akhir dijalankan dalam mode deterministik pada lingkungan tanpa *shaping* agar perbandingan murni mengukur keberhasilan agen menuntaskan tugas berkendara asli, bukan sekadar mengejar nilai *shaping* tambahan (Leike et al., 2017). Penilaian hasil mencakup lima kelompok ukuran berikut (Agarwal et al., 2021; Setiawan et al., 2024; Liu, 2026):

1. **Kinerja berkendara.** Akumulasi *reward* episode tanpa *shaping* beserta kecepatan rata-rata tertimbang jumlah langkah, sehingga episode singkat yang berakhir akibat tabrakan dini tidak menutupi kegagalan keselamatan sebagai laju kecepatan tinggi.
2. **Keselamatan.** Tiga rasio luaran akhir episode yang saling eksklusif dan berjumlah tepat satu secara keseluruhan, meliputi tingkat tabrakan (*collision rate*), tingkat terminasi keluar jalur tanpa tabrakan (*offroad rate*, yang bernilai nol selama konfigurasi bawaan `offroad_terminal = False` berlaku), dan tingkat keberhasilan bertahan hingga akhir batas waktu tanpa terminasi gagal (*success rate*), dilengkapi pencatatan status posisi di atas badan jalan pada akhir episode serta rata-rata durasi langkah bertahan.
3. **Efisiensi sampel.** Perkembangan kurva belajar di titik evaluasi berkala sepanjang pelatihan, luas area di bawah kurva pembelajaran yang dinormalisasi terhadap rentang langkah evaluasi, serta jumlah langkah pelatihan yang dibutuhkan untuk pertama kali melampaui ambang kinerja dan batas tabrakan yang ditentukan (*timesteps-to-threshold*), dengan mencatat secara jujur apabila suatu *seed* gagal mencapai ambang tersebut.
4. **Stabilitas dan ketidakpastian.** Penyajian seluruh data per *random seed* secara utuh, dilengkapi rerata, simpangan baku, median, *interquartile range* (IQR), *Interquartile Mean* (IQM) yang memangkas seperempat nilai teratas serta terbawah guna meredam pencemaran nilai ekstrem, dan interval kepercayaan 95% berbasis *bootstrap* non-parametrik atas satuan *seed* independen (Agarwal et al., 2021).
5. **Analisis perbandingan dan biaya komputasi.** Evaluasi selisih antar-kondisi dilakukan secara langsung melalui perbandingan sebaran lintas *seed* (rerata, median, IQR, IQM, dan interval kepercayaan *bootstrap* 95%) serta perhitungan interval kepercayaan *bootstrap* 95% langsung pada selisih antar-kondisi dan selisih-dari-selisih interaksi antara kondisi *Original* dan PBRS pada jalur *Fixed* maupun Optuna, disertai pencatatan waktu pelatihan dan waktu optimasi Optuna (*wall-clock time*). Literatur pengujian DRL memperlihatkan bahwa penggunaan terlalu sedikit *seed* seperti 3 hingga 5 *seed* menghasilkan perbandingan yang rentan kebetulan dan kurang andal (Colas et al., 2018; Mathieu et al., 2024), sehingga penelitian ini meningkatkan jumlah replikasi per sel dan tetap melaporkan selisih yang interval kepercayaannya masih mencakup nol secara apa adanya sebagai temuan yang belum konklusif.

#### 2.2.11 Penelitian Terkait dan Kesenjangan Penelitian

Berbagai penelitian terdahulu telah membahas bagian-bagian penyusun topik ini secara terpisah, baik dari sisi perbandingan algoritma DRL, perancangan *reward* berkendara, teori maupun praktik PBRS, maupun metodologi optimasi *hyperparameter*. Dari sisi perbandingan algoritma, de la Fuente dan Vidal Guerra (2024) menguji DQN, PPO, dan A2C berbasis `stable-baselines3` pada permainan Atari tanpa melibatkan PBRS ataupun optimasi *hyperparameter*. Pada lingkungan berkendara `highway-env`, Ghasemi (2025) membandingkan DQN, PPO, dan A2C menggunakan satu setelan manual (*learning rate* 0,0005 dan faktor diskonto 0,9) dan mencatat tingkat tabrakan lebih rendah pada PPO, sedangkan Liu (2026) membandingkan beberapa algoritma pada jalan tol empat lajur tanpa PBRS maupun optimasi Optuna yang setara, dan Setiawan et al. (2024) menguji DQN pada tiga mode berkendara tanpa membandingkan PPO maupun interval ketidakpastian antar-*seed*.

Dari sisi perancangan *reward* berkendara dan *reward shaping*, Ye et al. (2026) memperlihatkan betapa pekanya perilaku agen jalan tol terhadap bobot *reward* aditif risiko pada varian PPO tanpa membandingkan DQN ataupun PBRS kanonik, sedangkan Jaeger et al. (2025) menemukan keruntuhan pelatihan PPO ketika bobot *reward* majemuk bertemu ukuran *minibatch* besar. Di sisi teori dan aplikasi PBRS, Ng et al. (1999) serta Grześ (2017) membuktikan syarat invariansi kebijakan beserta syarat potensial terminal bernilai nol, sementara De Moor et al. (2022) menstabilkan DQN lewat *shaping* heuristik pada masalah inventori dengan memilih *seed* terbaik dari lima puluh percobaan. Pada simulasi berkendara, Lv et al. (2022) memadukan PBRS dinamis dan aturan keselamatan pada algoritma DDPG tetapi mencatat ketiadaan optimasi *hyperparameter* sistematis, sedangkan Choi dan Kim (2025) mengusulkan potensi keselamatan prediktif di simulator CARLA pada SAC tanpa membandingkan DQN, PPO, maupun Optuna. Sementara itu, Müller dan Kudenko (2025), Gupta et al. (2023), serta Park et al. (2025) membuktikan secara teoretis dan empiris pada domain kontrol umum bahwa dampak PBRS dipengaruhi oleh prediksi awal jaringan nilai, keterbatasan anggaran pelatihan, dan perbedaan karakteristik pembaruan berbasis nilai terhadap berbasis kebijakan, sejalan dengan temuan Eimer et al. (2023), Ito et al. (2026), Becktepe et al. (2026), dan Özkaya dan Gauger (2026) yang menyoroti pentingnya pemisahan *seed* pada Optuna serta keterkaitan parameter algoritma terhadap konfigurasi *reward shaping*.

Sintesis pustaka tersebut menunjukkan adanya dua celah mekanistik yang belum terisolasi secara bersamaan dalam satu eksperimen terkendali pada simulasi jalan tol `highway-env`: (1) belum terukurnya perbedaan respons PBRS antara pembaruan nilai *off-policy* satu langkah pada DQN terhadap estimasi *advantage* ternormalisasi *on-policy* pada PPO di atas skenario pengambilan keputusan lajur dan kecepatan jalan tol, dan (2) belum terujinya apakah penyetelan satu konfigurasi *hyperparameter* manual tetap menghasilkan kesimpulan peringkat algoritma atau manfaat PBRS yang berbeda apabila dibandingkan dengan optimasi independen Optuna beranggaran setara di bawah pemisahan *seed* penalaan dan *seed* uji.

### 2.3 Perangkat Lunak yang Digunakan

Seluruh perangkat lunak inti yang digunakan dalam implementasi penelitian telah diinventarisasi dan dikunci versinya pada berkas spesifikasi lingkungan Python 3.12.16 di repositori proyek.

#### 2.3.1 Python

Python versi 3.12.16 digunakan sebagai bahasa pemrograman utama untuk menyatukan pembacaan konfigurasi eksperimen, pemrosesan lingkungan dan PBRS, eksekusi pelatihan, pencatatan log serta metadata eksperimen, evaluasi deterministik tanpa *shaping*, dan analisis hasil. Ekosistem pustaka komputasi pendukung yang terpasang meliputi `PyTorch` 2.15.0+cu132, `NumPy` 2.5.4, `Pandas` 3.1.1, `SciPy` 1.18.1, `Matplotlib` 3.11.2, `PyYAML` 6.0.4, dan `pytest` 9.2.0.

#### 2.3.2 Gymnasium

Gymnasium versi 1.4.0 (Kwiatkowski et al., 2025) berfungsi sebagai antarmuka standar komunikasi antara agen dan lingkungan simulasi melalui metode `reset()` dan `step()`, pendefinisian ruang observasi kontinu serta ruang aksi diskret, dan pembedaan resmi status terminasi sejati (`terminated`) terhadap pemotongan batas durasi (`truncated`) yang menjaga kebenaran penerapan PBRS episodik.

#### 2.3.3 HighwayEnv

HighwayEnv versi 1.12.1 (Leurent, 2018; Bécsi et al., 2018) menyediakan simulator lalu lintas jalan tol multi-lajur dengan perilaku kendaraan sekitar berbasis IDM/MOBIL, observasi kinematika lima kendaraan terdekat, lima pilihan aksi taktis diskret, serta fungsi *reward* asli yang dipertahankan utuh selama pelatihan maupun evaluasi akhir.

#### 2.3.4 Stable-Baselines3

Stable-Baselines3 versi 2.9.2 (Raffin et al., 2021) menyediakan implementasi baku DQN dan PPO berbasis PyTorch beserta utilitas penyimpanan model, status *optimizer*, dan *replay buffer* sehingga perbandingan kedua algoritma berjalan di atas satu kerangka seragam tanpa pengkodean ulang komponen jaringan maupun algoritma inti.

#### 2.3.5 Optuna

Optuna versi 5.1.0 (Akiba et al., 2019) digunakan sebagai kerangka optimasi *hyperparameter* untuk mengelola jalannya studi optimasi, pencuplikan kandidat Bayesian *TPESampler*, penghentian dini *MedianPruner*, serta penyimpanan metadata setiap uji coba pada empat kombinasi eksperimen yang memakai HPO.

## BAB III METODOLOGI PENELITIAN DAN RANCANGAN EKSPERIMEN

Penelitian ini menggunakan metodologi penelitian eksperimental komparatif kuantitatif dengan desain faktorial penuh 2 X 2 X 2 yang mengacu pada standar pengujian *reinforcement learning* (Henderson et al., 2018; Colas et al., 2018; Pineau et al., 2020; Agarwal et al., 2021; Bouthillier et al., 2021; Patterson et al., 2024). Pendekatan ini berbeda dari pengembangan perangkat lunak aplikasi seperti *Waterfall* atau *Scrum* maupun alur *CRISP-DM*, karena fokus utamanya adalah membandingkan perilaku agen belajar di dalam simulator secara terkendali tanpa membangun antarmuka pengguna akhir. Bab ini menjelaskan alur kerja penelitian dari tahap persiapan hingga analisis akhir, perangkat lunak dan perangkat keras pelaksana, rancangan faktorial, enam tahap studi pendahuluan (`P1`-`P6`), lingkungan simulasi terpilih, konfigurasi DQN dan PPO, formulasi *reward* asli dan *wrapper* PBRS, optimasi *hyperparameter* dengan Optuna, pembagian *random seed*, serta metrik evaluasi dan rencana perbandingan hasil.

### 3.1 Gambaran Umum Penelitian

Seluruh penelitian disusun secara berurutan agar setiap keputusan eksperimen utama bertumpu pada bukti uji coba sebelumnya. Proses dimulai dari perumusan masalah, tinjauan literatur, identifikasi kesenjangan penelitian, dan penyusunan desain faktorial 2 X 2 X 2 yang menghasilkan delapan kondisi pengujian (`E01` sampai `E08`). Sebelum menjalankan eksperimen utama, penelitian melewati enam tahap studi pendahuluan (`Pilot P1` hingga `P6`) untuk menguji kelayakan setelan awal, mengkalibrasi konfigurasi tetap, memverifikasi modul PBRS, memvalidasi alur optimasi Optuna, memilih satu varian lingkungan simulasi, dan memeriksa keterpaduan seluruh *pipeline*.

Setiap keputusan dari studi pendahuluan langsung mengunci konfigurasi eksperimen utama. Setelah seluruh spesifikasi dikunci, alur pelatihan bercabang menjadi jalur konfigurasi tetap (`Fixed`) dan jalur optimasi Optuna, lalu keduanya bertemu kembali pada pelatihan 160 model utama, evaluasi akhir tanpa *shaping*, serta analisis perbandingan lintas *seed*. Arsitektur alur kerja dua tingkat yang menghubungkan enam tahap studi pendahuluan hingga matriks paralel delapan kondisi eksperimen utama ditunjukkan pada Gambar 1.

![Diagram Alur Kerja Eksperimen Penelitian](figures/variation_d_two_level_architecture.png)

**Gambar 1 Diagram Alur Kerja Eksperimen Penelitian**

Berdasarkan Gambar 1, setiap tahap studi pendahuluan menghasilkan keputusan konkret sebelum tahap berikutnya dijalankan. `Pilot P1` menguji setelan bawaan pustaka untuk melihat titik lemah awalnya, yang langsung mendorong kalibrasi manual pada `Pilot P2` guna memilih konfigurasi tetap `DQN T3` dan `PPO T2`. Kedua konfigurasi tetap tersebut kemudian dipakai untuk menguji *wrapper* PBRS pada `Pilot P3`, menguji alur Optuna pada `Pilot P4`, dan membandingkan `highway-v0` melawan `highway-fast-v0` pada `Pilot P5`. Setelah `highway-fast-v0` dipilih dan `Pilot P6` memastikan kedelapan kondisi berjalan seragam dari awal hingga akhir, barulah konfigurasi dan *pipeline* disempurnakan melalui audit teknis prapelaksanaan (Subbab 3.8 hingga 3.10) sebelum verifikasi ulang pilot ringkas dan penguncian eksperimen utama pada Bab IV.

### 3.2 Gambaran Umum Perangkat Lunak dan Spesifikasi Eksekusi

Sistem eksperimen dibangun sebagai sekumpulan modul baris perintah (*command-line*) yang dikendalikan oleh berkas konfigurasi eksplisit sehingga kedelapan kondisi berjalan di atas jalur kode yang sama. Sistem mencakup tujuh fungsi utama, yaitu pembentukan lingkungan simulasi, pembentukan algoritma DQN dan PPO, *wrapper* PBRS, pencarian *hyperparameter* Optuna, pelatihan dengan penyimpanan *checkpoint*, evaluasi deterministik tanpa *shaping*, serta agregasi metrik per *seed*. Pelatihan dan evaluasi utama dijalankan tanpa tampilan layar (*headless*) agar waktu eksekusi konsisten dan dapat diulang kembali, sedangkan pemutaran ulang visual tetap tersedia untuk memeriksa perilaku kendaraan hasil pelatihan.

Seluruh studi pendahuluan, penalaan Optuna, pelatihan utama 160 model, dan evaluasi akhir dijalankan di satu komputer utama yang sama agar pengukuran waktu komputasi antar-kondisi dapat dibandingkan secara adil. Rincian spesifikasi perangkat keras komputer utama disajikan pada Tabel 1.

**Tabel 1 Spesifikasi Perangkat Keras Komputer Utama Eksperimen**

| Komponen | Spesifikasi Komputer Utama |
|---|---|
| Sistem Operasi | Ubuntu 26.04.1 LTS |
| Kernel dan Arsitektur | Linux 7.0.0-44-generic x86_64 |
| Prosesor (CPU) | AMD Ryzen 3 3100 (4 *core* fisik, 8 *thread* logis) |
| Memori Utama (RAM) | 31,26 GiB |
| Akselerator Grafis (GPU) | NVIDIA GeForce RTX 3050 (6.144 MiB VRAM) |
| *Driver* dan Ekosistem GPU | Driver 595.99.02, CUDA 13.2, cuDNN 9.26.0.51 |
| Konfigurasi Eksekusi | `device = "cpu"`, `n_envs = 4`, `2` pekerjaan paralel, `OMP_NUM_THREADS = 1`, `MKL_NUM_THREADS = 1` |

Walaupun komputer utama memiliki GPU NVIDIA RTX 3050 dengan CUDA 13.2 aktif, seluruh proses pelatihan dijalankan pada CPU (`device = "cpu"`). Ukuran *observation* kinematika relatif kecil (`5 X 5`) dengan jaringan *multilayer perceptron* (*MlpPolicy*), sehingga biaya pemindahan data ke GPU melebihi keuntungan kecepatannya. Setiap proses pelatihan menjalankan empat lingkungan simulasi paralel (`n_envs = 4`) dengan dua proses berjalan bersamaan, sementara `OMP_NUM_THREADS = 1` dan `MKL_NUM_THREADS = 1` membatasi agar pustaka numerik tidak membuka *thread* berlebih dan saling berebut sumber daya CPU.

Pada sisi perangkat lunak, seluruh versi bahasa pemrograman dan pustaka dikunci di dalam lingkungan virtual Python agar seluruh tahapan memakai perilaku pustaka yang sama. Daftar perangkat lunak beserta versinya dirangkum pada Tabel 2.

**Tabel 2 Inventarisasi Perangkat Lunak dan Versi Pustaka Eksperimen**

| Kategori | Perangkat Lunak / Pustaka | Versi |
|---|---|---|
| Bahasa Pemrograman | Python | 3.12.16 |
| Lingkungan Simulasi | Gymnasium | 1.4.0 |
| Lingkungan Simulasi | HighwayEnv | 1.12.1 |
| Kerangka DRL | Stable-Baselines3 | 2.9.2 |
| Komputasi Tensor | PyTorch | 2.15.0+cu132 |
| Optimasi *Hyperparameter* | Optuna | 5.1.0 |
| Persistensi Studi HPO | SQLAlchemy | 2.1.9 |
| Persistensi Studi HPO | Alembic | 1.20.1 |
| Pengolahan Numerik | NumPy | 2.5.4 |
| Pengolahan Numerik | SciPy | 1.18.1 |
| Pengolahan Data | Pandas | 3.1.1 |
| Konfigurasi dan Utilitas | PyYAML | 6.0.4 |
| Konfigurasi dan Utilitas | psutil | 7.2.2 |
| Konfigurasi dan Utilitas | tqdm | 4.70.1 |
| Visualisasi dan *Rendering* | Matplotlib | 3.11.2 |
| Visualisasi dan *Rendering* | Pillow | 13.0.0 |
| Visualisasi dan *Rendering* | pygame-ce | 2.5.8 |
| Pemantauan dan Pengujian | TensorBoard | 2.21.0 |
| Pemantauan dan Pengujian | pytest | 9.2.0 |

Keterpaduan seluruh pustaka pada Tabel 2 diperiksa menggunakan `pip check` tanpa konflik ketergantungan sebelum rangkaian uji otomatis dan studi pendahuluan dijalankan.

### 3.3 Rancangan Penelitian Faktorial

Penelitian ini menyusun desain faktorial penuh 2 X 2 X 2 yang menyilangkan tiga faktor perlakuan: algoritma pembelajaran (DQN dan PPO), kondisi *reward* (*Original* dan PBRS), serta strategi pemilihan *hyperparameter* (*Fixed* manual dan Optuna HPO). Kombinasi ketiga faktor tersebut menghasilkan delapan kondisi eksperimen (`E01` sampai `E08`) di atas simulator terpilih `highway-fast-v0`, seperti ditunjukkan pada Tabel 3.

**Tabel 3 Matriks Eksperimen Faktorial 2 X 2 X 2 (`E01`-`E08`)**

| ID | Algoritma | Kondisi *Reward* | Strategi *Hyperparameter* |
|---|---|---|---|
| `E01` | DQN | *Original* | *Fixed* |
| `E02` | DQN | PBRS | *Fixed* |
| `E03` | DQN | *Original* | Optuna |
| `E04` | DQN | PBRS | Optuna |
| `E05` | PPO | *Original* | *Fixed* |
| `E06` | PPO | PBRS | *Fixed* |
| `E07` | PPO | *Original* | Optuna |
| `E08` | PPO | PBRS | Optuna |

Susunan pada Tabel 3 memisahkan efek setiap faktor secara teratur. Pasangan `E01` dan `E02` menguji dampak PBRS pada DQN ketika *hyperparameter* dijaga identik, sedangkan `E05` dan `E06` menguji hal yang sama pada PPO. Selanjutnya, `E03`, `E04`, `E07`, dan `E08` menguji apakah pengaruh PBRS berubah arah atau besarannya ketika masing-masing kondisi diberi kesempatan mencari *hyperparameter* melalui Optuna dengan anggaran yang setara.

Algoritma A2C tidak disertakan sebagai level ketiga demi menjaga keseimbangan desain 2 X 2 X 2 dalam batas waktu komputasi yang tersedia, serta karena kesetaraan PPO dan A2C hanya berlaku pada setelan khusus satu pembaruan tanpa pembatasan rasio maupun normalisasi *advantage* (Huang et al., 2022). Selain itu, varian lingkungan tidak dijadikan faktor keempat karena `highway-v0` dan `highway-fast-v0` berbeda sekaligus pada lima parameter lalu lintas dan durasi episode, sehingga pencampurannya akan mengaburkan efek kecepatan komputasi dengan tingkat kesulitan tugas.

Satuan analisis dalam penelitian ini adalah satu proses pelatihan independen per *random seed* yang dilatih dari bobot awal baru, bukan masing-masing episode evaluasi dari satu model yang sama (Colas et al., 2018; Bouthillier et al., 2021; Patterson et al., 2024). Sebelum kedelapan kondisi dijalankan penuh pada Bab IV, seluruh pilihan teknis dikunci secara bertahap melalui enam studi pendahuluan pada Subbab 3.4.

### 3.4 Studi Pendahuluan (*Pilot* `P1`-`P6`)

Mengikuti praktik eksperimen *reinforcement learning* yang memisahkan tahap kalibrasi dari pengujian akhir (Bouthillier et al., 2021; Eimer et al., 2023; Patterson et al., 2024), penelitian ini menjalankan enam tahap studi pendahuluan secara berurutan pada *seed* khusus (`100`-`103` untuk pelatihan dan `4000`-`4009` untuk evaluasi). Pemisahan ini memastikan tidak ada informasi *seed* pengujian utama yang terbawa ke dalam penyusunan konfigurasi.

#### 3.4.1 *Pilot P1* (Uji *Baseline* Awal dan Kebijakan Acak)

Tujuan `Pilot P1` adalah memeriksa apakah setelan bawaan Stable-Baselines3 2.9.2 untuk DQN dan PPO sudah mampu mempelajari perilaku berkendara dasar secara langsung tanpa penyesuaian apa pun, dibandingkan terhadap *random policy* sebagai batas acuan terendah. *Random policy* adalah kebijakan yang memilih aksi secara acak seragam tanpa belajar. Dalam proses belajar RL, *exploration* berarti mencoba berbagai aksi baru untuk melihat hasilnya, sedangkan *exploitation* berarti memilih aksi yang sementara ini diperkirakan paling menguntungkan. Pada DQN, keseimbangan keduanya dikendalikan oleh mekanisme *epsilon-greedy*, yakni peluang memilih aksi acak (*epsilon*) dikurangi bertahap selama pelatihan; jika peluang acak menyusut terlalu cepat sebelum perkiraan nilai aksi matang, agen dapat mengalami *premature greedy exploitation* dan terjebak pada satu aksi yang keliru.

Pengujian `P1` melatih DQN dan PPO dengan setelan bawaan masing-masing selama `20.000` langkah (`20.480` langkah aktual pada PPO karena panjang *rollout* `2.048`) pada `highway-fast-v0` dengan `n_envs = 1` (*seed* `100` dan `101`), lalu membandingkan hasilnya terhadap *random policy* (`10` episode pada `highway-v0` dan `highway-fast-v0`). Kinerja *return* dan keselamatan dirangkum pada Tabel 4, sedangkan pola aksi berkendaranya dirangkum pada Tabel 5.

**Tabel 4 Hasil Kinerja** *Pilot P1* **Melawan Kebijakan Acak**

| Kebijakan | Lingkungan | *Mean Return* | Tingkat Tabrakan | Tingkat Keberhasilan |
|---|---|---:|---:|---:|
| Kebijakan Acak | `highway-v0` | `5,40` | `100,0%` | `0,0%` |
| Kebijakan Acak | `highway-fast-v0` | `8,14` | `100,0%` | `0,0%` |
| `P1` DQN Bawaan | `highway-fast-v0` | `6,39` | `100,0%` | `0,0%` |
| `P1` PPO Bawaan | `highway-fast-v0` | `21,32` | `0,0%` | `100,0%` |

**Tabel 5 Perilaku Aksi** *Pilot P1* **dan Kebijakan Acak**

| Kebijakan | Lingkungan | Kecepatan Rata-Rata (m/s) | Aksi Dominan | Proporsi Aksi Dominan | Pindah Lajur / Episode |
|---|---|---:|---|---:|---:|
| Kebijakan Acak | `highway-v0` | `24,09` | `FASTER` | `26,0%` | `2,40` |
| Kebijakan Acak | `highway-fast-v0` | `24,35` | `FASTER` | `26,4%` | `3,60` |
| `P1` DQN Bawaan | `highway-fast-v0` | `28,57` | `FASTER` | `98,1%` | `0,15` |
| `P1` PPO Bawaan | `highway-fast-v0` | `20,03` | `SLOWER` | `100,0%` | `0,00` |

Hasil pada Tabel 4 dan Tabel 5 memperlihatkan kegagalan pada kedua setelan bawaan. DQN bawaan hanya mencatat *mean return* `6,39`, lebih rendah daripada kebijakan acak `8,14`, dengan `100,0%` tabrakan karena terus menekan `FASTER` (`98,1%`). Hal ini terjadi karena `learning_starts = 100` memaksa agen mengeksploitasi perkiraan awal sebelum *replay buffer* cukup terisi, sementara `target_update_interval = 10.000` baru memperbarui jaringan target dua kali dalam `20.000` langkah. Sebaliknya, PPO bawaan mencetak `100,0%` keberhasilan, tetapi hanya dengan memilih `SLOWER` `100,0%` sepanjang waktu pada kecepatan minimum `20,03` m/s dan `0,00` perpindahan lajur. Berdasarkan hasil ini, setelan bawaan diputuskan tidak layak dipakai sebagai konfigurasi tetap, sehingga kalibrasi manual dijalankan pada `Pilot P2`.

#### 3.4.2 *Pilot P2* (Kalibrasi *Hyperparameter* Tetap Secara Manual)

Tujuan `Pilot P2` adalah menemukan konfigurasi tetap yang membuat DQN maupun PPO benar-benar mampu belajar mengendalikan kendaraan secara layak sebelum PBRS atau Optuna diterapkan. Pengujian dilakukan selama `20.000` langkah pada `highway-fast-v0` dengan empat lingkungan paralel (`n_envs = 4`). Penamaan `T1`, `T2`, dan `T3` merupakan label urut untuk tiga kandidat setelan manual bagi masing-masing algoritma, bukan istilah algoritma dan bukan nomor *trial* Optuna.

Untuk memperbaiki masalah pada `P1`, parameter memori dan pembaruan dasar lebih dulu diselaraskan pada ketiga kandidat. Pada DQN, `buffer_size` diubah menjadi `50.000`, `learning_starts` dinaikkan menjadi `1.000` agar pengalaman awal cukup terkumpul, `batch_size` diatur menjadi `64`, dan `train_freq` menjadi `1`. Pada PPO, `n_steps` disesuaikan menjadi `256` per lingkungan paralel (menghasilkan `1.024` langkah per pembaruan) dengan `batch_size = 64`. Selanjutnya, *learning rate*, *discount factor* (`gamma`), frekuensi pembaruan target atau jumlah *epoch*, eksplorasi, serta ukuran jaringan saraf (`net_arch`) divariasikan seperti pada Tabel 6 dan Tabel 7.

**Tabel 6 Kandidat Konfigurasi DQN pada** *Pilot P2*

| Parameter | `DQN T1` | `DQN T2` | `DQN T3` |
|---|---|---|---|
| `learning_rate` | `1e-4` | `5e-4` | `3e-4` |
| `gamma` (*discount factor*) | `0,99` | `0,90` | `0,95` |
| `target_update_interval` | `1.000` | `500` | `1.000` |
| `exploration_fraction` | `0,30` | `0,30` | `0,35` |
| `net_arch` | `[64, 64]` | `[256, 256]` | `[128, 128]` |

**Tabel 7 Kandidat Konfigurasi PPO pada** *Pilot P2*

| Parameter | `PPO T1` | `PPO T2` | `PPO T3` |
|---|---|---|---|
| `learning_rate` | `3e-4` | `3e-4` | `5e-4` |
| `gamma` (*discount factor*) | `0,99` | `0,95` | `0,90` |
| `n_epochs` | `10` | `10` | `8` |
| `gae_lambda` | `0,95` | `0,95` | `0,92` |
| `ent_coef` | `0,0` | `0,01` | `0,005` |
| `net_arch` | `[64, 64]` | `[128, 128]` | `[128, 128]` |

Hasil kalibrasi kandidat DQN (`T1` pada *seed* `100`-`101`; `T2` dan `T3` pada *seed* `100`-`102`) ditampilkan pada Tabel 8, sedangkan hasil kandidat PPO (`T1` dan `T3` pada *seed* `100`-`101`; `T2` pada *seed* `100`-`102`) ditampilkan pada Tabel 9.

**Tabel 8 Hasil Kalibrasi Kandidat DQN pada** *Pilot P2*

| Kandidat | *Mean Return* | *SD Return* | Tingkat Tabrakan | Tingkat Keberhasilan | Pindah Lajur / Episode |
|---|---:|---:|---:|---:|---:|
| `DQN T1` | `6,29` | `0,25` | `100,0%` | `0,0%` | `0,10` |
| `DQN T2` | `19,35` | `2,42` | `36,7%` | `63,3%` | `2,27` |
| `DQN T3` | `19,85` | `3,73` | `16,7%` | `83,3%` | `0,50` |

**Tabel 9 Hasil Kalibrasi Kandidat PPO pada** *Pilot P2*

| Kandidat | *Mean Return* | *SD Return* | Tingkat Tabrakan | Tingkat Keberhasilan | Pindah Lajur / Episode |
|---|---:|---:|---:|---:|---:|
| `PPO T1` | `21,32` | `0,00` | `0,0%` | `100,0%` | `0,00` |
| `PPO T2` | `21,27` | `0,35` | `3,3%` | `96,7%` | `0,17` |
| `PPO T3` | `20,80` | `0,87` | `5,0%` | `95,0%` | `0,30` |

Pada Tabel 8, `DQN T1` tetap gagal belajar (`100,0%` tabrakan) karena *learning rate* kecil (`1e-4`) dan `gamma = 0,99` belum sempat stabil dalam `20.000` langkah. `DQN T2` memangkas tabrakan ke `36,7%`, tetapi sering berpindah lajur (`2,27` kali per episode) sehingga tingkat keselamatannya masih rendah. Sebaliknya, `DQN T3` mencatat *mean return* tertinggi (`19,85`, dengan sebaran tiga *seed* `SD = 3,73` karena `seed 100` mencapai `15,54` sementara `seed 101` dan `102` mencapai `22,05` dan `21,97`), tingkat keberhasilan tertinggi (`83,3%`), dan tingkat tabrakan terendah (`16,7%`) di antara kandidat DQN, sehingga `DQN T3` dipilih sebagai konfigurasi tetap DQN. Sebagai catatan keterlacakan evaluasi, Tabel 8 menyajikan *return* dan tabrakan dari `eval_summary.csv` praperbaikan urutan *callback* `Pilot P6` bersama jumlah perpindahan lajur dari evaluasi *checkpoint* akhir (`checkpoints/final`); apabila seluruh metrik `P2` dievaluasi seragam langsung pada bobot `checkpoints/final` (`behavior_*.json`), `DQN T2` mencatat `20,32` (`SD = 2,02`, tabrakan `23,3%`, `1/3` *seed* bebas tabrakan, `2,27` pindah lajur/episode) sedangkan `DQN T3` mencatat `19,96` (`SD = 3,53`, tabrakan `16,7%`, `2/3` *seed* bebas tabrakan, `0,50` pindah lajur/episode), dengan `0,00` selisih pada seluruh kandidat PPO, sehingga pemilihan `DQN T3` tetap didukung oleh tingkat tabrakan lebih rendah dan kestabilan manuver lajur pada kedua jalur evaluasi.

Pada Tabel 9, `PPO T1` mencatat `100,0%` keberhasilan, tetapi kembali bersifat pasif tanpa perpindahan lajur (`0,00` kali per episode) karena bonus eksplorasi `ent_coef = 0,0`. `PPO T3` mulai berpindah lajur (`0,30`), namun menunjukkan penyebaran hasil antar-*seed* lebih besar (`SD = 0,87`) dan *return* sedikit lebih rendah (`20,80`). Kandidat `PPO T2` mempertahankan *mean return* (`21,27`) dan keberhasilan tinggi (`96,7%`) dengan simpangan baku kecil (`SD = 0,35`), memunculkan perpindahan lajur aktif (`0,17` kali per episode) berkat `ent_coef = 0,01`, serta menyamakan `gamma = 0,95` dan arsitektur `[128, 128]` dengan `DQN T3`. Oleh karena itu, `DQN T3` dan `PPO T2` ditetapkan sebagai konfigurasi tetap terkunci pada kondisi *Original* dan PBRS (`E01 = E02`, `E05 = E06`), yang berfungsi sebagai *baseline* kerja hasil kalibrasi terbatas, bukan konfigurasi optimal global.

#### 3.4.3 *Pilot P3* (Implementasi dan Uji *Wrapper* PBRS)

Tujuan `Pilot P3` adalah mengimplementasikan *wrapper* PBRS (`speed_headway_exp`) di atas konfigurasi tetap `DQN T3` dan `PPO T2`, lalu memastikan mekanisme penambahan *shaping reward* berjalan benar tanpa mengubah *reward* asli simulator maupun mendominasi sinyal belajar. Alur kerja *wrapper* tersebut diperlihatkan pada Gambar 2.

![Diagram Interaksi Agen RL, Wrapper PBRS, dan HighwayEnv](figures/ch3_pbrs_architecture.png)

**Gambar 2 Diagram Interaksi Agen RL,** *Wrapper* **PBRS, dan HighwayEnv**

Sesuai Gambar 2, *wrapper* PBRS berdiri di antara simulator HighwayEnv dan agen RL. Saat pelatihan kondisi PBRS berjalan, *wrapper* mengambil *observation* dan *reward* asli (`r_env`) dari simulator, menghitung sinyal *shaping* `f_shaping` dari selisih nilai potensial keadaan sebelum dan sesudah aksi, lalu mengirimkan `r_train = r_env + f_shaping` kepada agen. Pada kondisi *Original* dan seluruh sesi evaluasi akhir, *wrapper* dinonaktifkan (*bypass*) sehingga agen menerima `r_env` secara langsung.

Tahap `P3` melatih kedua algoritma dengan kondisi PBRS selama `20.000` langkah pada *seed* `100` dan `101` (`n_envs = 4`). Pemeriksaan memastikan penjumlahan `r_train = r_env + f_shaping` akurat hingga batas pembulatan mesin, nilai potensial akhir saat tabrakan tepat bernilai `0,0`, dan $\gamma$ agen selalu sama dengan $\gamma$ pada *wrapper* (`0,95`). Ringkasan hasil kinerja dan proporsi sinyal *shaping* pada `P3` disajikan pada Tabel 10.

**Tabel 10 Hasil Uji** *Pilot P3* **pada Kondisi PBRS**

| Algoritma | *Mean Return* Tanpa *Shaping* | Tingkat Tabrakan | Tingkat Keberhasilan | Rasio Sinyal *Shaping* terhadap *Reward* Asli |
|---|---:|---:|---:|---:|
| DQN | `21,77` | `10,0%` | `90,0%` | `4,37%`-`4,44%` |
| PPO | `21,38` | `0,0%` | `100,0%` | `2,93%`-`2,95%` |

Tabel 10 menunjukkan bahwa *wrapper* PBRS berjalan stabil pada kedua algoritma dengan tingkat keberhasilan `90,0%` pada DQN dan `100,0%` pada PPO, tanpa kegagalan numerik. Pada tingkat akumulasi per episode, selisih potensial antar-langkah saling menghilangkan sebagian (*telescoping*), sehingga rasio episode `ep_f_shaping` terhadap `ep_r_env` berada di kisaran `2,93%` hingga `4,44%` (`4,37%`-`4,44%` pada DQN dan `2,93%`-`2,95%` pada PPO). Pada log evaluasi langkah langsung `P3` (`265`-`300` langkah pada *seed* `100`-`101`), `f_shaping` per langkah memiliki simpangan baku `0,0254`-`0,0290` pada DQN (`3,34%`-`3,71%` dari rerata `r_env` per langkah `0,760`-`0,782`) dan `0,0194`-`0,0195` pada PPO (`2,72%`-`2,74%` dari rerata `r_env` `0,712`-`0,714`), dengan rentang ekstrem `-0,204` sampai `+0,128` pada DQN (`26,2%` dari rerata `r_env` langkah) serta `-0,126` sampai `+0,023` pada PPO (`17,7%`), sedangkan rerata potensial $\Phi$ berada pada `0,228`-`0,253` (`32,1%`-`33,3%` dari rerata `r_env` langkah). Rasio absolut per langkah $\text{mean}(|f_{\text{shaping}}|) / \text{mean}(|r_{\text{env}}|)$ belum tersimpan pada ringkasan `P3` yang ada dan dicatat sebagai metrik tambahan pada analisis eksperimen utama. Berdasarkan hasil `P3`, implementasi PBRS beserta seluruh konstantanya (`alpha = 0,5`, `bias = 0,0`) dikunci untuk digunakan pada eksperimen utama dan dikeluarkan dari ruang pencarian Optuna.

#### 3.4.4 *Pilot P4* (Validasi Alur Optimasi Optuna)

Tujuan `Pilot P4` adalah memvalidasi bahwa alur optimasi *hyperparameter* menggunakan Optuna mampu menjalankan empat studi terpisah (`E03`, `E04`, `E07`, `E08`), melatih dan mengevaluasi kandidat tanpa *shaping*, memangkas kandidat buruk secara dini, serta menyimpan riwayat percobaan ke basis data SQLite. Dalam Optuna, satu *study* merupakan satu kampanye pencarian untuk satu kondisi eksperimen, sedangkan satu *trial* merupakan satu proses pelatihan dan evaluasi untuk satu kombinasi *hyperparameter*.

Untuk mengusulkan kandidat parameter, studi memakai *TPESampler*, yaitu metode yang membandingkan riwayat *trial* berkinerja baik dan kurang baik agar pencarian mengarah ke wilayah parameter yang lebih menjanjikan. Untuk menghemat waktu, *MedianPruner* memantau skor evaluasi berkala dan dapat menghentikan suatu *trial* lebih awal (*pruned trial*) bila skornya tertinggal di bawah median *trial* sebelumnya, berbeda dari *completed trial* yang berjalan penuh hingga akhir anggaran langkah. Sebelum pemangkasan aktif, *startup trials* menjamin sejumlah *trial* awal berjalan penuh sebagai tolok ukur dasar, sedangkan *pruning warmup* menentukan persentase langkah awal di dalam satu *trial* yang ditunggu sebelum evaluasi pemangkasan diberlakukan.

Pengaturan studi skala kecil `P4` dirangkum pada Tabel 11, sedangkan hasilnya dirangkum pada Tabel 12.

**Tabel 11 Pengaturan Studi Pendahuluan Optuna pada** *Pilot P4*

| Pengaturan | Nilai |
|---|---|
| Jumlah studi | `4` (`P4_DQN_Original`, `P4_DQN_PBRS`, `P4_PPO_Original`, `P4_PPO_PBRS`) |
| Jumlah *trial* per studi | `5` |
| Anggaran langkah per *trial* | `12.000` |
| *Training seed* | `200` |
| *Validation seeds* | `300`-`309` (`10` episode) |
| Frekuensi evaluasi validasi | Setiap `4.000` langkah |
| *Startup trials* | `3` |
| *Pruning warmup* | `40%` (`4.800` langkah awal) |

**Tabel 12 Hasil Studi Pendahuluan Optuna pada** *Pilot P4*

| Studi | *Trial* Selesai | *Trial* *Pruned* | *Mean Return* Terbaik | Tingkat Tabrakan Terbaik | Tingkat Keberhasilan Terbaik |
|---|---:|---:|---:|---:|---:|
| `P4_DQN_Original` | `5` | `0` | `18,26` | `70,0%` | `30,0%` |
| `P4_DQN_PBRS` | `5` | `0` | `19,47` | `60,0%` | `40,0%` |
| `P4_PPO_Original` | `4` | `1` | `21,12` | `0,0%` | `100,0%` |
| `P4_PPO_PBRS` | `4` | `1` | `21,12` | `0,0%` | `100,0%` |

Keempat studi pada Tabel 12 berjalan tuntas tanpa kesalahan numerik `NaN`, dan pada kedua studi PBRS nilai `gamma` kandidat selalu tersinkron otomatis ke `gamma_shaping` (`0,995` pada DQN dan `0,900` pada PPO). Penilaian kandidat menggunakan *mean return* tanpa *shaping* memisahkan kebijakan bebas tabrakan (`21,12` dengan `0,0%` tabrakan) dari kebijakan yang masih sering menabrak (`18,26`-`19,47` dengan `60,0%`-`70,0%` tabrakan); namun pada studi PPO awal tersebut, `4` dari `5` *trial* tertahan di `21,12` dengan pola pasif `100% SLOWER` saat batas bawah `ent_coef` masih `1e-5`, sedangkan satu *trial* aktif terpotong pada pemangkasan awal. Oleh karena itu, setelah audit prapelaksanaan, protokol Optuna utama ditetapkan menggunakan `4` studi terpisah dengan anggaran `30` *trial* per studi, `25.000` langkah per *trial*, `2` *training seeds* (`200` dan `201`), evaluasi setiap `5.000` langkah pada `20` *validation seeds* (`300`-`319`), *TPESampler* (`seed = 42`), `10` *startup trials*, *pruning warmup* `60%` (`15.000` langkah pertama pada `seed 200`), serta batas bawah `ent_coef` PPO `1e-3` (yang dijadwalkan diverifikasi ulang secara ringkas pada sinkronisasi pilot sebelum eksperimen utama).

#### 3.4.5 *Pilot P5* (Perbandingan dan Seleksi Lingkungan Simulasi)

Tujuan `Pilot P5` adalah membandingkan dua varian lingkungan HighwayEnv 1.12.1, yaitu `highway-v0` dan `highway-fast-v0`, guna menentukan satu simulator yang mempertahankan interaksi lalu lintas sekaligus layak secara waktu komputasi untuk ratusan eksekusi eksperimen utama. Keduanya berbagi `24` parameter yang sama, tetapi berbeda pada lima parameter dinamika dan kepadatan lalu lintas seperti dirangkum pada Tabel 13.

**Tabel 13 Perbandingan Parameter Varian `highway-v0` dan `highway-fast-v0`**

| Parameter | `highway-v0` | `highway-fast-v0` | Dampak terhadap Tugas |
|---|---|---|---|
| Frekuensi simulasi (`simulation_frequency`) | `15` Hz | `5` Hz | Sublangkah fisika `3x` lebih jarang pada `highway-fast-v0`, frekuensi keputusan sama (`1` Hz) |
| Jumlah lajur (`lanes_count`) | `4` lajur | `3` lajur | Mengubah batas normalisasi posisi menyamping `y` (`[-16, 16]` m vs `[-12, 12]` m) |
| Jumlah kendaraan (`vehicles_count`) | `50` kendaraan | `20` kendaraan | Menurunkan jumlah kendaraan IDM/MOBIL yang disimulasikan per langkah |
| Batas durasi (`duration`) | `40` detik (`40` langkah) | `30` detik (`30` langkah) | Menentukan batas atas akumulasi *return* tanpa *shaping* |
| Jarak awal (`ego_spacing`) | `2,0` | `1,5` | Jarak awal antar-kendaraan lebih rapat pada `highway-fast-v0` |
| Observasi dan aksi | `Kinematics` `(5, 5)`, `Discrete(5)` | `Kinematics` `(5, 5)`, `Discrete(5)` | Fitur `[presence, x, y, vx, vy]` ternormalisasi, `offscreen_rendering = True`, `offroad_terminal = False` |

Pengujian `P5` dijalankan memakai konfigurasi tetap `P2` selama `10.000` langkah per proses (*seed* `100` dan `101`, `n_envs = 4`, dua pekerjaan paralel pada CPU). Perbandingan kecepatan eksekusi disajikan pada Tabel 14, sedangkan perbandingan kinerja berkendaranya disajikan pada Tabel 15.

**Tabel 14 Perbandingan Kecepatan Eksekusi** *Pilot P5*

| Varian Lingkungan | Algoritma | Durasi (dtk) | Langkah / dtk | Percepatan |
|---|---|---:|---:|---:|
| `highway-v0` | DQN | `1.488,04` | `6,72` | `1,00x` |
| `highway-fast-v0` | DQN | `143,73` | `69,58` | `10,35x` |
| `highway-v0` | PPO | `1.828,23` | `5,47` | `1,00x` |
| `highway-fast-v0` | PPO | `163,76` | `61,07` | `11,16x` |

**Tabel 15 Perbandingan Kinerja Berkendara** *Pilot P5*

| Varian Lingkungan | Algoritma | *Mean Return* | Tingkat Tabrakan | Tingkat Keberhasilan |
|---|---|---:|---:|---:|
| `highway-v0` | DQN | `10,88` | `100,0%` | `0,0%` |
| `highway-fast-v0` | DQN | `8,33` | `100,0%` | `0,0%` |
| `highway-v0` | PPO | `28,38` | `0,0%` | `100,0%` |
| `highway-fast-v0` | PPO | `21,32` | `0,0%` | `100,0%` |

Berdasarkan Tabel 14 dan Tabel 15, `highway-fast-v0` berjalan `10,35` kali lebih cepat pada DQN dan `11,16` kali lebih cepat pada PPO. Nilai langkah per detik PPO pada Tabel 14 dihitung secara nominal terhadap anggaran `10.000` langkah (`61,07` dan `5,47` langkah/dtk; secara aktual `62,53` dan `5,60` langkah/dtk karena pembulatan kelipatan *rollout* `10.240` langkah pada `n_envs = 4` dan `n_steps = 256`). Di sisi lalu lintas, kendaraan di `highway-fast-v0` tetap berada dalam interaksi rapat dengan fraksi mengikuti kendaraan di depan dalam jarak dekat sebesar `34,57%` pada DQN dan `18,67%` pada PPO serta fraksi lajur kosong hanya `5,33%`-`8,63%`. Sebaliknya, memakai `highway-v0` diproyeksikan memakan sekitar `457,4` jam eksekusi 2-paralel pada anggaran setara (atau tetap `136,4` hingga `228,6` jam eksekusi 2-paralel meskipun anggaran diturunkan menjadi `5`-`10` *seed* dan `20` *trial* HPO). Oleh sebab itu, `highway-fast-v0` dipilih sebagai lingkungan tunggal eksperimen utama, dengan batasan terbuka bahwa hasil penelitian ini berlaku pada `highway-fast-v0` dan tidak dapat digeneralisasikan langsung ke `highway-v0` maupun lalu lintas jalan raya nyata (Dulac-Arnold et al., 2021; Kaur et al., 2021; Berta et al., 2024).

#### 3.4.6 *Pilot P6* (Validasi Konfigurasi dan Uji Integrasi *Pipeline*)

Tujuan `Pilot P6` adalah memvalidasi bahwa seluruh komponen yang telah dipilih pada `P1`-`P5` (`highway-fast-v0`, konfigurasi tetap `DQN T3` dan `PPO T2`, *wrapper* PBRS, konfigurasi studi Optuna, pencatatan log, dan skrip evaluasi) dapat bekerja bersama secara utuh sebelum anggaran eksperimen utama dijalankan. Kedelapan kondisi (`E01` sampai `E08`) dijalankan dalam skala mini selama `4.000` langkah pada *seed* `103`.

Pada pelaksanaan awal `P6`, pengujian menemukan ketidaksinkronan urutan pemanggilan antara evaluasi penutup dan penyimpanan model akhir. Urutan di akhir pelatihan langsung diperbaiki sehingga evaluasi penutup selalu memakai status bobot model final yang sama dengan berkas *checkpoint* akhir, lalu seluruh pengujian `P6` diulang dan terverifikasi identik (`selisih evaluasi 0,0`) pada kedelapan kondisi serta lulus rangkaian `47` uji otomatis pada tahap awal `P6` (yang selanjutnya diperluas dan lulus seluruhnya sebanyak `53` uji otomatis setelah penyempurnaan kode prapelaksanaan). Dengan terbuktinya konsistensi integrasi tersebut, alur ujung-ke-ujung tervalidasi sebagai dasar penyempurnaan konfigurasi prapelaksanaan (Subbab 3.8 hingga 3.10) yang akan diverifikasi ulang secara ringkas pada sinkronisasi pilot sebelum penguncian eksperimen utama.

### 3.5 Lingkungan Simulasi Terpilih (`highway-fast-v0`)

Merujuk hasil seleksi `Pilot P5` pada Subbab 3.4.5, seluruh delapan kondisi eksperimen utama (`E01` sampai `E08`) menggunakan varian `highway-fast-v0` (`5` Hz simulasi fisika, `1` Hz frekuensi keputusan agen, `3` lajur jalan tol, `20` kendaraan sekitar, batas durasi `30` detik atau `30` langkah per episode, dan `ego_spacing = 1,5`). Tampilan aktual simulasi tanpa anotasi tambahan disajikan pada Gambar 3.

![Tangkapan Layar Aktual Simulasi highway-fast-v0](figures/ch3_highway_fast_env.png)

**Gambar 3 Tangkapan Layar Aktual Simulasi `highway-fast-v0`**

Seperti terlihat pada Gambar 3, jalan tol terdiri atas tiga lajur searah dengan kendaraan utama (*ego*) berwarna hijau yang dikendalikan agen RL, sedangkan kendaraan berwarna biru merupakan lalu lintas sekitar yang digerakkan oleh model IDM dan MOBIL. Pada setiap langkah keputusan, agen menerima matriks *observation* `Kinematics` berukuran `5 X 5` yang memuat posisi dan kecepatan relatif kendaraan utama serta hingga empat kendaraan terdekat di sekitarnya, lalu memilih satu dari lima aksi diskret: pindah ke lajur kiri (`LANE_LEFT`), bertahan (`IDLE`), pindah ke lajur kanan (`LANE_RIGHT`), mempercepat (`FASTER`), atau memperlambat (`SLOWER`).

### 3.6 Implementasi Algoritma DQN dan PPO serta Konfigurasi Tetap

Kedua algoritma menggunakan implementasi standar Stable-Baselines3 2.9.2 dengan arsitektur *multilayer perceptron* (*MlpPolicy*). Perbedaan utamanya terletak pada cara belajar dari pengalaman. DQN merupakan algoritma *off-policy* yang mempelajari nilai kebergunaan setiap aksi (*Q-values*), menyimpan pengalaman interaksi ke dalam *replay buffer*, dan mencupliknya ulang secara acak untuk memperbarui jaringan menggunakan *target network* terpisah, *Huber loss*, serta eksplorasi *epsilon-greedy*, tanpa perluasan Double DQN, Dueling DQN, atau *Prioritized Experience Replay* (Mnih et al., 2015; Raffin et al., 2021). Sebaliknya, PPO merupakan algoritma *on-policy* berarsitektur *actor-critic* yang memperbarui *policy* langsung dari kumpulan pengalaman terbaru (*rollout*), menghitung *advantage* dengan metode GAE, membatasi lonjakan pembaruan melalui *policy clipping*, dan menjaga eksplorasi melalui bonus entropi (Schulman et al., 2017; Raffin et al., 2021).

Seluruh delapan kondisi eksperimen menerima anggaran interaksi lingkungan yang sama, yakni `100.000` langkah simulasi per *seed*. Karena cara pembaruan DQN dan PPO berbeda pada `n_envs = 4`, durasi waktu pelatihan (*wall-clock time*) dicatat dan dibandingkan tersendiri (Yildiz et al., 2026).

Untuk jalur konfigurasi tetap (`E01`, `E02`, `E05`, `E06`), setelan `DQN T3` dan `PPO T2` hasil kalibrasi `Pilot P2` dikunci identik antara kondisi *Original* dan PBRS (`E01 = E02`, `E05 = E06`). Perbandingan setelan bawaan pustaka terhadap konfigurasi tetap terkunci disajikan pada Tabel 16 untuk DQN dan Tabel 17 untuk PPO.

**Tabel 16 Perbandingan Setelan Bawaan dan Konfigurasi Tetap DQN**

| Parameter | Bawaan SB3 2.9.2 | Tetap Terkunci (`DQN T3`) |
|---|---|---|
| `learning_rate` | `1e-4` | `3e-4` |
| `gamma` (*discount factor*) | `0,99` | `0,95` |
| `net_arch` | `[64, 64]` | `[128, 128]` |
| `buffer_size` | `1.000.000` | `50.000` |
| `learning_starts` | `100` | `1.000` |
| `batch_size` | `32` | `64` |
| `train_freq` | `4` | `1` |
| `gradient_steps` | `1` | `1` |
| `n_steps` | `1` | `1` |
| `target_update_interval` | `10.000` | `1.000` |
| `tau` | `1,0` | `1,0` |
| `exploration_fraction` | `0,10` | `0,35` |
| `exploration_initial_eps` | `1,0` | `1,0` |
| `exploration_final_eps` | `0,05` | `0,05` |
| `max_grad_norm` | `10,0` | `10,0` |

**Tabel 17 Perbandingan Setelan Bawaan dan Konfigurasi Tetap PPO**

| Parameter | Bawaan SB3 2.9.2 | Tetap Terkunci (`PPO T2`) |
|---|---|---|
| `learning_rate` | `3e-4` | `3e-4` |
| `gamma` (*discount factor*) | `0,99` | `0,95` |
| `net_arch` | `[64, 64]` | `[128, 128]` |
| `n_steps` | `2.048` (`n_envs = 1`) | `256` (`n_envs = 4`) |
| `batch_size` | `64` | `64` |
| `n_epochs` | `10` | `10` |
| `gae_lambda` | `0,95` | `0,95` |
| `clip_range` | `0,2` | `0,2` |
| `normalize_advantage` | `True` | `True` |
| `ent_coef` | `0,0` | `0,01` |
| `vf_coef` | `0,5` | `0,5` |
| `max_grad_norm` | `0,5` | `0,5` |

### 3.7 *Reward* Asli dan *Wrapper* PBRS

#### 3.7.1 *Reward* Asli HighwayEnv

Pada kondisi *Original* dan seluruh sesi evaluasi akhir, agen hanya menerima *reward* asli bawaan HighwayEnv 1.12.1 tanpa penambahan suku apa pun. *Reward* asli ini menggabungkan tiga komponen utama: penghargaan untuk kecepatan laju di rentang `20` sampai `30` m/s (`high_speed_reward = 0,4`), penghargaan tambahan jika kendaraan berada di lajur paling kanan (`right_lane_reward = 0,1`), dan penalti besar apabila terjadi tabrakan (`collision_reward = -1`). Total skornya dinormalisasi secara linear (`normalize_reward = True`) dari rentang mentah `[-1,0; 0,5]` ke `[0,0; 1,0]`, lalu dikalikan penanda apakah kendaraan masih berada di badan jalan. Struktur ini memicu dilema berkendara jangka pendek: melaju lambat di satu lajur cenderung aman dan memberi skor stabil, sedangkan menyalip demi kecepatan lebih tinggi membawa risiko sementara sebelum memperoleh ruang kosong di depan. Akibat pemetaan normalisasi tersebut, kendaraan yang tidak menabrak dan memilih `SLOWER` terus-menerus pada kecepatan minimum `20` m/s tetap menerima sekitar `0,6667` hingga `0,7333` per langkah tergantung posisi lajur (`20,0` sampai `22,0` selama `30` langkah). Pengujian kebijakan deterministik `SLOWER` murni pada skenario ini memang mencatat *mean raw return* `20,77`-`21,32` pada kecepatan rata-rata `20,03` m/s dengan `0,0%` tabrakan, sehingga skor *return* tanpa *shaping* pada Bab IV wajib ditafsirkan bersama *weighted average speed* dan frekuensi perpindahan lajur.

#### 3.7.2 Formulasi Kanonik PBRS dan Mekanisme *Wrapper*

Pada kondisi pelatihan PBRS, sebuah *wrapper* (`PBRSRewardWrapper`) menambahkan sinyal *reward* bimbingan tanpa mengubah atau menimpa *reward* asli dari simulator (Ng et al., 1999). Notasi berindeks waktu $(s_t, a_t, s_{t+1})$ pada bagian ini merupakan bentuk per langkah dari notasi $(s, a, s')$ pada Subbab 2.2.7, sedangkan dalam implementasi kode, fungsi potensial $\Phi$ dievaluasi langsung di atas matriks *observation* ternormalisasi $o_t$ yang diterima agen sehingga suku tambahan $F(o_t, o_{t+1}) = \gamma \Phi(o_{t+1}) - \Phi(o_t)$ hanya bergantung pada pasangan *observation* berurutan dan tidak menerima aksi $a_t$ secara langsung. Seperti ditunjukkan pada Gambar 2, *wrapper* mencegat keluaran setiap langkah simulator, menghitung selisih nilai potensial tersebut, lalu menjumlahkannya ke *reward* asli selama *training*. Rumus *shaping* dan *reward* pelatihan dinyatakan sebagai berikut:

$$F(s_t, s_{t+1}) = \gamma \Phi(s_{t+1}) - \Phi(s_t)$$

$$R'(s_t, a_t, s_{t+1}) = R(s_t, a_t, s_{t+1}) + F(s_t, s_{t+1})$$

Keterangan setiap simbol pada kedua persamaan di atas adalah:

1. $F(s_t, s_{t+1})$ (`f_shaping`) adalah *shaping reward* tambahan dari perpindahan keadaan (dalam implementasi dihitung dari pasangan *observation* $o_t$ ke $o_{t+1}$).
2. $\gamma$ adalah *discount factor* yang nilainya selalu disamakan dengan *discount factor* agen pembelajaran (`gamma_shaping = gamma`).
3. $\Phi$ adalah *potential function* terbatas bernilai riil yang memberi skor seberapa baik suatu situasi berkendara berdasarkan *observation*.
4. $s_t$ dan $s_{t+1}$ menyatakan *state* pada langkah ke-$t$ dan ke-$(t+1)$, yang pada implementasi *wrapper* diwakili oleh *observation* $o_t$ dan $o_{t+1}$.
5. $R(s_t, a_t, s_{t+1})$ (`r_env`) adalah *reward* asli dari simulator HighwayEnv.
6. $R'(s_t, a_t, s_{t+1})$ (`r_train`) adalah total *reward* yang diterima agen selama *training* pada kondisi PBRS.

Nilai *shaping* $F$ bergantung pada perubahan potensial antar-langkah yang dibobot oleh *discount factor* $\gamma$: jika transisi membawa kendaraan ke situasi berikutnya dengan $\gamma \Phi(o_{t+1}) > \Phi(o_t)$, agen menerima dorongan positif tambahan; sebaliknya, perlambatan berlebih atau pemendekan jarak aman memberi sinyal negatif. Pada transisi tabrakan (`terminated = True`), penetapan $\Phi_{\text{next}} = 0,0$ menghasilkan $F = -\Phi(o_t) \in [-0,5;\, 0)$, sehingga agen menerima tambahan penalti sebesar hilangnya nilai potensial sebelum tabrakan. Sementara itu, di sepanjang langkah non-terminal, suku potensial tengah saling meniadakan secara berantai (*telescoping*) pada jumlah total episode. Menyamakan $\gamma$ di dalam *wrapper* dengan $\gamma$ agen menjaga konsistensi teoretis terhadap tujuan jangka panjang agen (Ng et al., 1999). Pada seluruh sesi *evaluation* akhir maupun kondisi *Original*, *wrapper* PBRS dimatikan sehingga semua model dinilai dengan ukuran *reward* asli $R$ yang setara.

#### 3.7.3 Fungsi Potensial `speed_headway_exp` dan Akhir Episode

*Potential function* `speed_headway_exp` membaca matriks *observation* `Kinematics` $o$ berukuran `5 X 5` yang juga diterima agen, tanpa mengakses variabel internal tersembunyi simulator. Baris $0$ memuat data kendaraan utama (*ego*), empat baris berikutnya $i \in \{1, 2, 3, 4\}$ memuat hingga empat kendaraan terdekat, dan lima kolom berturut-turut menyimpan fitur ternormalisasi `[presence, x, y, vx, vy]`. Dengan faktor pemulihan skala `80,0` m/s untuk kecepatan, `200,0` m untuk jarak longitudinal, dan `4,0 * L` (`12,0` m pada $L = 3$ lajur) untuk posisi lateral di `highway-fast-v0`, komponen kecepatan dan jarak aman depan dihitung persis sebagai berikut:

$$v_x = 80,0 \cdot o_{0,3}, \qquad v_y = 80,0 \cdot o_{0,4}, \qquad v_{\text{ego}} = \text{clip}\left(\sqrt{(v_x^2 + v_y^2)};\, 0,0;\, 40,0\right)$$

$$\phi_{\text{speed}}(o) = \exp\left(-\frac{(v_{\text{ego}} - v_{\text{target}})^2}{2 \sigma_v^2}\right)$$

$$\Delta x_i = 200,0 \cdot o_{i,1}, \qquad \Delta y_i = 4,0 \cdot L \cdot o_{i,2}, \qquad i \in \{1, 2, 3, 4\}$$

$$I_{\text{front}}(o) = \{i \in \{1, 2, 3, 4\} \mid o_{i,0} > 0,5 \land \Delta x_i > 0,0 \land |\Delta y_i| < 2,0\}$$

$$d_{\text{front}}(o) = \min \{\Delta x_i \mid i \in I_{\text{front}}(o)\}$$

$$\phi_{\text{headway}}(o) = 1 - \exp\left(-\frac{\max(d_{\text{front}}(o);\, 0,0)}{d_0}\right), \qquad I_{\text{front}}(o) \neq \emptyset$$

$$\Phi(o) = \alpha \left(w_{\text{speed}} \phi_{\text{speed}}(o) + w_{\text{headway}} \phi_{\text{headway}}(o)\right) + b$$

Keterangan dan batas perilaku fungsi potensial di atas adalah:

1. $v_x$ dan $v_y$ adalah kecepatan arah maju dan menyamping kendaraan utama (m/s), sedangkan $v_{\text{ego}}$ adalah laju skalarnya yang dibatasi (*clipped*) pada rentang `[0,0; 40,0]` m/s sesuai batas fisik `Vehicle.MAX_SPEED` simulator.
2. $\phi_{\text{speed}}(o)$ memetakan keselarasan laju ke rentang $[\exp(-18);\, 1,0]$ (maksimum `1,0` saat $v_{\text{ego}} = v_{\text{target}} = 30,0$ m/s).
3. $o_{i,0}$ adalah penanda keberadaan kendaraan tetangga ke-$i$, $\Delta x_i$ adalah selisih posisi arah maju (m), dan $\Delta y_i$ adalah selisih posisi menyamping (m). Syarat $|\Delta y_i| < 2,0$ m menyaring kendaraan di lajur yang sama karena lebar baku satu lajur adalah `4,0` m.
4. $I_{\text{front}}(o)$ menghimpun kendaraan terlihat yang benar-benar berada di depan kendaraan utama pada lajur yang sama, dengan jarak terdekat $d_{\text{front}}(o)$ (m). Kendaraan di belakang ($\Delta x_i \le 0,0$), kendaraan di lajur lain ($|\Delta y_i| \ge 2,0$), maupun slot kosong ($o_{i,0} \le 0,5$) diabaikan; apabila $I_{\text{front}}(o) = \emptyset$ (tidak ada kendaraan depan di lajur yang sama dalam 4 slot terdekat), komponen *headway* ditetapkan bernilai bawaan $\phi_{\text{headway}}(o) = 1,0$.
5. Gabungan berbobot komponen kecepatan dan jarak aman menghasilkan $\Phi(o) \in (0,0;\, 0,5]$ untuk seluruh *observation* non-terminal di bawah konstanta terkunci Tabel 18 ($b = 0,0$). Sebagai batasan pengamatan parsial, empat kendaraan di lajur samping yang lebih dekat terkadang dapat menggeser kendaraan jauh di depan keluar dari matriks `5 X 5` (`4,15%`-`6,00%` langkah pada `Pilot P3` dengan selisih nilai $\Phi$ rata-rata `0,00028`-`0,00043`), sehingga dampak bersih PBRS tetap diuji langsung memakai *reward* asli tanpa *shaping* pada Bab IV.

Seluruh konstanta tetap fungsi potensial ini dicantumkan pada Tabel 18 untuk menjamin reprodusibilitas.

**Tabel 18 Konstanta Fungsi Potensial `speed_headway_exp`**

| Parameter | Nilai | Arti |
|---|---:|---|
| `v_target` ($v_{\text{target}}$) | `30,0` m/s | Kecepatan sasaran untuk komponen kecepatan |
| `sigma_v` ($\sigma_v$) | `5,0` m/s | Mengatur kelandaian penurunan skor saat kecepatan menjauhi target |
| `d0` ($d_0$) | `30,0` m | Jarak aman acuan ke kendaraan terdekat di depan pada lajur yang sama |
| `w_speed` ($w_{\text{speed}}$) | `0,5` | Bobot komponen keselarasan kecepatan |
| `w_headway` ($w_{\text{headway}}$) | `0,5` | Bobot komponen jarak aman depan |
| `alpha` ($\alpha$) | `0,5` | Faktor skala untuk membatasi rentang nilai potensial pada `(0,0; 0,5]` saat non-terminal (`0,0` saat terminasi) |
| `bias` ($b$) | `0,0` | Konstanta geser nilai potensial dasar |

Pada akhir episode, perlakuan terhadap potensial berikutnya dibedakan menjadi dua kasus agar tidak merusak insentif keselamatan:

1. **Terminasi akibat tabrakan (`terminated = True`).** Nilai potensial berikutnya (`phi_next`) langsung ditetapkan menjadi `0,0` agar kendaraan yang menabrak tidak memperoleh nilai potensial sisa di akhir episode (Grześ, 2017).
2. **Pemotongan batas waktu (`truncated = True`).** Jika episode berhenti karena mencapai batas waktu `30` langkah tanpa tabrakan, nilai potensial keadaan berikutnya tetap dihitung seperti biasa agar estimasi nilai kelanjutan episode untuk *bootstrapping* tetap terjaga (Kwiatkowski et al., 2025).

### 3.8 Optimasi *Hyperparameter* dengan Optuna

Optimasi *hyperparameter* (*Hyperparameter Optimization* atau HPO) menggunakan Optuna 5.1.0 (Akiba et al., 2019) digunakan untuk menguji apakah pengaruh PBRS bergantung pada pemakaian konfigurasi manual tetap atau konfigurasi yang ditelaah secara otomatis. Setiap kombinasi algoritma dan kondisi *reward* pada jalur Optuna dijalankan dalam satu *study* terpisah, yaitu `E03` (DQN *Original*), `E04` (DQN PBRS), `E07` (PPO *Original*), dan `E08` (PPO PBRS). Pemisahan keempat *study* diperlukan karena permukaan kinerja DQN dan PPO berbeda, dan kondisi PBRS dapat membutuhkan *learning rate*, *discount factor*, atau jadwal eksplorasi yang berbeda dibandingkan kondisi *Original* (Becktepe et al., 2026; Özkaya & Gauger, 2026).

Merujuk hasil validasi serta audit lanjutan pasca `Pilot P4`, setiap *study* diberi anggaran setara sebanyak `30` *trial*, masing-masing dilatih selama `25.000` langkah pada dua *training seed* terpisah (`200` dan `201`, `n_envs = 4`) dan divalidasi setiap `5.000` langkah pada `20` *validation seeds* (`300`-`319`). Di dalam Optuna, setiap *trial* mencoba satu kombinasi *hyperparameter* dari ruang pencarian yang ditentukan: *trial* yang menyelesaikan anggaran terpasang tercatat sebagai *completed trial*, sedangkan *trial* yang tertinggal pada `seed 200` dapat dihentikan lebih dini oleh *MedianPruner* sebagai *pruned trial*. Pengusulan kandidat menggunakan *TPESampler* (`seed = 42`) setelah `10` *startup trials* awal selesai penuh, sedangkan pemangkasan oleh *MedianPruner* menunggu *pruning warmup* `60%` (`15.000` langkah pertama pada `seed 200`) agar algoritma yang memulai lambat tidak terpotong terlalu cepat (Falkner et al., 2018); `seed 201` hanya dijalankan apabila `seed 200` selesai tanpa pemangkasan dan dievaluasi di akhir pelatihan tanpa evaluasi berkala berulang agar waktu pencarian tetap efisien.

Ruang pencarian untuk DQN dan PPO disajikan terpisah dengan satu parameter per baris pada Tabel 19 dan Tabel 20.

**Tabel 19 Ruang Pencarian Optuna untuk Eksperimen DQN (`E03` dan `E04`)**

| Parameter | Tipe Pencarian | Rentang atau Pilihan Nilai |
|---|---|---|
| `learning_rate` | Log-uniform | `5e-5` sampai `1e-3` |
| `gamma` (*discount factor*) | Pilihan diskret | `{0,90; 0,92; 0,95; 0,97; 0,99; 0,995}` |
| `buffer_size` | Pilihan diskret | `{10.000; 20.000; 50.000}` |
| `learning_starts` | Pilihan diskret | `{1.000; 5.000}` |
| `batch_size` | Pilihan diskret | `{32; 64; 128; 256}` |
| `train_freq` | Pilihan diskret | `{1; 2; 4}` |
| `target_update_interval` | Pilihan diskret | `{500; 1.000; 5.000; 10.000}` |
| `exploration_fraction` | Uniform | `0,10` sampai `0,50` |
| `exploration_final_eps` | Uniform | `0,01` sampai `0,10` |
| `net_arch` | Pilihan diskret | `{64x64; 128x128; 256x256}` |

**Tabel 20 Ruang Pencarian Optuna untuk Eksperimen PPO (`E07` dan `E08`)**

| Parameter | Tipe Pencarian | Rentang atau Pilihan Nilai |
|---|---|---|
| `learning_rate` | Log-uniform | `5e-5` sampai `1e-3` |
| `gamma` (*discount factor*) | Pilihan diskret | `{0,90; 0,92; 0,95; 0,97; 0,99; 0,995}` |
| `n_steps` | Pilihan diskret | `{128; 256; 512; 1.024}` |
| `batch_size` | Pilihan diskret | `{32; 64; 128; 256}` |
| `n_epochs` | Pilihan diskret | `{4; 8; 10; 15}` |
| `gae_lambda` | Uniform | `0,85` sampai `0,99` |
| `clip_range` | Uniform | `0,10` sampai `0,30` |
| `ent_coef` | Log-uniform | `1e-3` sampai `0,05` |
| `vf_coef` | Uniform | `0,25` sampai `1,0` |
| `max_grad_norm` | Pilihan diskret | `{0,5; 1,0}` |
| `net_arch` | Pilihan diskret | `{64x64; 128x128; 256x256}` |

Selama pencuplikan, sistem menjaga aturan kompatibilitas parameter: pada DQN berlaku `batch_size <= learning_starts <= buffer_size` dengan `gradient_steps = 1` (menyamai konfigurasi tetap DQN pada Tabel 16), sedangkan pada PPO nilai `batch_size` harus membagi habis total ukuran *rollout* (`4 * n_steps`). Seluruh konstanta `speed_headway_exp` dikeluarkan dari pencarian agar fungsi *reward* tidak ikut disetel oleh Optuna (Özkaya & Gauger, 2026), sementara nilai `gamma` yang diuji Optuna selalu disalin otomatis menjadi `gamma_shaping` pada studi `E04` dan `E08`.

Seluruh kandidat pada keempat studi dinilai memakai objektif yang sama, yakni *mean raw return* pada evaluasi validasi tanpa *shaping* (`{300..319}`), sambil mencatat tingkat tabrakan dan keberhasilan secara terpisah (Leike et al., 2017; Laidlaw et al., 2025). Pemakaian *reward* asli sebagai objektif mencegah Optuna memilih konfigurasi hanya karena menghasilkan sinyal *shaping* tinggi pada kondisi PBRS. Perlu ditegaskan bahwa Optuna tidak menjamin penemuan konfigurasi optimal global; hasil tiap studi adalah konfigurasi terbaik yang ditemukan di dalam ruang pencarian pada Tabel 19 dan Tabel 20 dengan anggaran `30` *trial* pada dua *seed* penalaan (`200` dan `201`). Untuk mencegah penyesuaian berlebih terhadap *seed* penalaan, konfigurasi terbaik beserta identitas `hpo_study_id` dan `best_trial_id` diekspor otomatis ke `best_algorithm_config.yaml` lalu diwariskan untuk dilatih ulang dari nol pada `20` *seed* pengujian terpisah (`1000`-`1019`) di eksperimen utama (Eimer et al., 2023; Patterson et al., 2024), sedangkan eksekusi bertahap via `--n-trials` hanya menghitung *trial* berstatus selesai atau terpangkas serta mengakumulasi total `hpo_wall_clock_sec`.

Audit implementasi prapelaksanaan terhadap konfigurasi Optuna menetapkan empat penyesuaian agar perbandingan *Fixed* terhadap Optuna setara dan terkendali:

1. **Koreksi ruang pencarian `buffer_size`.** Pada `Pilot P4`, pilihan awal `{50.000; 100.000; 200.000}` tidak pernah penuh selama *trial* `25.000` langkah sehingga tidak membedakan kandidat apa pun di fase pencarian (dan `100.000` terhadap `200.000` tetap identik di pelatihan utama `100.000` langkah). Karena itu, ruang pencarian utama (`E03` dan `E04`) ditetapkan menjadi `{10.000; 20.000; 50.000}` agar ketiga kapasitas memengaruhi dinamika *replay buffer* baik pada *trial* `25.000` langkah maupun pelatihan utama `100.000` langkah sambil mempertahankan ukuran *Fixed* `50.000`.
2. **Penyelarasan rasio pembaruan DQN (*update-to-data ratio*).** Pada `Pilot P4` awal, skrip pencarian mengunci `gradient_steps = 4` (mengikuti `n_envs = 4`) dengan `train_freq` `{1; 4; 8}` sehingga menciptakan rasio pembaruan `1,00` hingga `0,125` per langkah lingkungan, berbeda dari DQN *Fixed* (`gradient_steps = 1`, `train_freq = 1`, rasio `0,25`). Pada konfigurasi utama hasil audit, `src/hpo.py` mengunci `gradient_steps = 1` dan menyetel `train_freq` menjadi `{1; 2; 4}` (rasio pembaruan `0,25`, `0,125`, dan `0,0625`), sehingga intensitas pembaruan maksimum Optuna DQN tidak melampaui DQN *Fixed* sekaligus membuat setelan `DQN T3` berada di dalam ruang pencarian.
3. **Skala jadwal `exploration_fraction` dan batas bawah `ent_coef` PPO.** Pada Stable-Baselines3 DQN, `exploration_fraction` berskala proporsional terhadap `total_timesteps`, sehingga rentang `[0,10; 0,50]` meluruhkan *epsilon* selama `2.500`-`12.500` langkah pada *trial* `25.000` langkah dan `10.000`-`50.000` langkah pada pelatihan utama `100.000` langkah (proporsi konsisten terhadap setelan `0,35` pada DQN *Fixed*). Sementara itu, batas bawah `ent_coef` PPO dinaikkan dari `1e-5` menjadi `1e-3` karena `4` dari `5` *trial* `Pilot P4` PPO sebelumnya mengalami keruntuhan entropi ke pola pasif `100% SLOWER` (`21,12`) saat `ent_coef <= 1,77e-4`.
4. **Penyesuaian *pruning warmup* dan dua *seed* penalaan.** *Warmup* pemangkasan *MedianPruner* dinaikkan dari `40%` (`10.000`) menjadi `60%` (`15.000` langkah pada `seed 200`) agar kandidat `learning_starts = 5.000` sempat menjalani `10.000` langkah pembaruan sebelum dievaluasi untuk pemangkasan, dan setiap *trial* yang lolos pada `seed 200` juga dievaluasi pada `seed 201` di dalam anggaran `30` *trial* sebelum pelatihan ulang penuh pada `20` *seed* utama (`1000`-`1019`).

### 3.9 Pembagian *Random Seed* dan Protokol Pelatihan

*Random seed* adalah nilai awal pembangkit bilangan acak yang mengatur inisialisasi bobot jaringan saraf, urutan eksplorasi agen, serta kondisi awal lalu lintas di simulator. Agar proses penalaan tidak membocorkan informasi ke pengujian akhir, tujuh kelompok *seed* dipisahkan secara ketat seperti pada Tabel 21.

**Tabel 21 Pembagian** *Random Seed* **di Seluruh Tahap Eksperimen**

| Tahap | Rentang *Seed* | Jumlah |
|---|---|---:|
| Pelatihan pendahuluan (*Pilot*) | `100`-`103` (dari cadangan `100`-`109`) | `4` |
| Evaluasi pendahuluan (*Pilot*) | `4000`-`4009` | `10` |
| Pelatihan Optuna | `200`-`201` | `2` |
| Validasi Optuna | `300`-`319` | `20` |
| Pelatihan utama | `1000`-`1019` | `20` |
| Evaluasi berkala kurva belajar | `5000`-`5019` | `20` |
| Evaluasi akhir | `6000`-`6029` | `30` |

Literatur pengujian RL menunjukkan bahwa pemakaian hanya `3` sampai `5` *random seed* membuat perbandingan sangat rentan terhadap variasi acak inisialisasi (Henderson et al., 2018; Colas et al., 2018; Mathieu et al., 2024). Oleh karena itu, setiap kondisi eksperimen utama dilatih pada `20` *training seed* independen (`1000`-`1019`) yang dijalankan bertahap dalam empat *batch* beranggotakan lima *seed*. Total anggaran interaksi lingkungan mencapai hingga `22.000.000` langkah nominal (`22.110.000` aktual karena pembulatan *rollout* PPO), terdiri atas `16.000.000` langkah pelatihan utama nominal (`8` kondisi X `20` *seed* X `100.000` langkah, menghasilkan `160` model) dan hingga `6.000.000` langkah pencarian Optuna (`4` studi X `30` *trial* X `2` *seed* X `25.000` langkah, berkurang oleh pemangkasan *MedianPruner*), dengan proyeksi waktu eksekusi total sekitar `43,8` hingga `51,0` jam (nilai tengah `46,9` jam) pada eksekusi `2` pekerjaan paralel CPU atau setara `61,0` hingga `71,0` jam (nilai tengah `65,4` jam) pada eksekusi tunggal satu pekerjaan.

Selama pelatihan utama berjalan, evaluasi berkala dilakukan tiap `10.000` langkah dalam mode deterministik tanpa *shaping* pada `20` episode (`5000`-`5019`) untuk membentuk kurva pembelajaran `10` titik per model. Pemantauan berkala `5000`-`5019` bersifat baca-saja (*read-only*), tidak memperbarui bobot, tidak memberi umpan balik ke HPO, dan tidak dipakai memilih *checkpoint* terbaik; seluruh evaluasi akhir pascapelatihan (`src/evaluate.py --seed-set final`) dijalankan secara terpisah penuh pada himpunan `30` episode *disjoint* (`6000`-`6029`) di atas model akhir langkah ke-`100.000` sehingga bebas dari pengulangan skenario pemantauan berkala. *Checkpoint* model disimpan tiap `25.000` langkah (`25.000`, `50.000`, `75.000`, dan model akhir) agar proses dapat dipantau dan dilanjutkan jika terganggu, meski kelanjutan dari *checkpoint* tidak identik bit-demi-bit karena status internal simulator dan generator acak global tidak disimpan. Apabila suatu *seed* mengalami kegagalan numerik (`NaN`), *seed* tersebut tidak boleh diganti secara diam-diam dan wajib dilaporkan apa adanya dalam rasio penyelesaian tiap kondisi.

### 3.10 Metrik Evaluasi dan Rancangan Analisis Perbandingan

Seluruh evaluasi akhir pada Bab IV dijalankan dalam mode deterministik tanpa *wrapper* PBRS, sehingga kedelapan kondisi dinilai murni berdasarkan *reward* asli simulator. Setiap model terlatih diuji pada `30` episode evaluasi terpisah (`6000`-`6029`). Perlu dibedakan secara jelas antara *evaluation seeds* dan *training seeds*: `30` episode evaluasi merupakan pengulangan skenario uji terhadap satu model yang sama, sehingga hasilnya dirata-ratakan terlebih dahulu menjadi satu nilai per *seed* sebelum `20` nilai *training seed* independen (`1000`-`1019`) dibandingkan antar-kondisi.

Agar gambaran kinerja menyeluruh, metrik penelitian dikelompokkan ke dalam lima dimensi utama: kinerja pelatihan dan biaya komputasi, kinerja berkendara, keselamatan, efisiensi pembelajaran, serta stabilitas lintas *random seed*. Definisi dan cara interpretasi seluruh metrik dirangkum pada Tabel 22.

**Tabel 22 Definisi Metrik Evaluasi Penelitian**

| Kategori | Metrik | Apa yang Diukur | Cara Perhitungan dan Interpretasi |
|---|---|---|---|
| Kinerja pelatihan dan biaya | *Reward* pelatihan (`ep_r_env`, `ep_f_shaping`, `ep_r_train`) | Sinyal *reward* selama pelatihan | Memisahkan *reward* asli, suku *shaping*, dan total *reward* latih per episode agar efek *shaping* tetap terpantau |
| Kinerja pelatihan dan biaya | *Training time*, langkah/dtk, dan *HPO time* | Biaya waktu komputasi nyata | Durasi pelatihan `100.000` langkah, kecepatan eksekusi, serta total waktu pencarian Optuna |
| Kinerja berkendara | *Mean raw return* | Akumulasi *reward* asli tanpa *shaping* per episode | Rata-rata jumlah `r_env` sepanjang episode uji; nilai lebih tinggi menunjukkan kualitas berkendara lebih baik |
| Kinerja berkendara | *Weighted average speed* | Laju rata-rata kendaraan selama simulasi | Total kecepatan seluruh langkah dibagi total langkah uji agar tabrakan dini tidak tampak seperti laju tinggi |
| Keselamatan | *Collision rate* | Proporsi episode yang berakhir tabrakan | Jumlah episode tabrakan dibagi `30` episode uji; nilai lebih rendah lebih aman |
| Keselamatan | *Off-road terminal rate* | Proporsi episode berhenti akibat keluar jalur tanpa tabrakan | Karena `offroad_terminal = False`, nilainya nol secara struktural; status di badan jalan pada akhir episode dicatat terpisah |
| Keselamatan | *Success rate* | Proporsi episode bertahan hingga batas akhir | Jumlah episode mencapai `30` langkah tanpa tabrakan dibagi `30` episode uji |
| Keselamatan | *Average survival steps* | Lama kendaraan bertahan dalam satu episode | Rata-rata jumlah langkah per episode hingga maksimum `30` langkah |
| Efisiensi pembelajaran | *Learning curve* | Perkembangan kinerja sepanjang pelatihan | Plot *mean raw return* evaluasi deterministik tiap `10.000` langkah (`10.000` sampai `100.000`) |
| Efisiensi pembelajaran | *Normalized AUC* | Kinerja rata-rata sepanjang kurva belajar | Luas trapesium di bawah kurva belajar (`10.000` sampai `100.000` langkah) dibagi rentang `90.000` langkah untuk merangkum lintasan belajar |
| Efisiensi pembelajaran | *Timesteps-to-threshold* | Kecepatan mencapai target kinerja dan keselamatan | Titik evaluasi pertama saat *mean raw return* $\ge 23,0$ (cadangan praregistrasi `22,5` bila kalibrasi `100.000` langkah menyensor berlebih) dan *collision rate* $\le 0,10$ dalam `2` evaluasi beruntun; dilaporkan apa adanya bila tidak tercapai |
| Stabilitas lintas *seed* | *Mean* dan *Standard deviation* (`SD`) | Pemusatan dan sebaran antar-*seed* | Rerata dan simpangan baku dari `20` nilai per *seed* pada tiap kondisi |
| Stabilitas lintas *seed* | *Median* dan *IQR* | Pemusatan dan sebaran tahan nilai ekstrem | Nilai tengah (`Q50`) serta jarak kuartil atas dan bawah (`Q75 - Q25`) |
| Stabilitas lintas *seed* | *Interquartile Mean* (IQM) | Rata-rata pada bagian tengah sebaran | Rerata `50%` *seed* bagian tengah setelah memangkas `25%` nilai terbawah dan teratas (Agarwal et al., 2021) |
| Stabilitas lintas *seed* | *Bootstrap* 95% *confidence interval* | Rentang ketidakpastian estimasi | Interval kepercayaan *percentile bootstrap* `95%` (`10.000` ulangan, *seed* `42`) terutama atas IQM dari `20` *seed* per sel |

Sebagai catatan interpretasi pada Tabel 22, pengaturan `offroad_terminal = False` menyebabkan kendaraan yang keluar jalur hanya menerima penolan skor di atas jalan tanpa menghentikan episode. Oleh sebab itu, *off-road terminal rate* khusus mengukur terminasi keluar jalur, sementara apakah kendaraan berada di badan jalan pada akhir episode dicatat di kolom tersendiri. Pada metrik *timesteps-to-threshold*, apabila suatu *seed* tidak mencapai syarat *mean raw return* $\ge 23,0$ dan *collision rate* $\le 0,10$ selama dua evaluasi beruntun hingga `100.000` langkah, status tersebut dicatat secara terbuka sebagai tidak tercapai. Ambang `tau_R = 23,0` (dengan ambang cadangan `22,5` bila uji kalibrasi `100.000` langkah menunjukkan penyensoran berlebih) dipilih secara aktif menggantikan batas awal `20,0` setelah verifikasi membuktikan bahwa kebijakan pasif `SLOWER` terus-menerus di `highway-fast-v0` sudah menghasilkan *mean raw return* `20,77`-`21,32` dengan `0,0%` tabrakan pada `20,03` m/s (batas teoretis pasif lajur kanan `22,02`), sehingga ambang awal `20,0` dapat dipenuhi tanpa berkendara aktif berkecepatan tinggi. Selain itu, interpretasi Bab IV tetap membaca *timesteps-to-threshold* dan *mean raw return* secara berdampingan dengan *weighted average speed* dan perpindahan lajur agar kebijakan pasif langsung teridentifikasi.

Analisis perbandingan antar-delapan kondisi pada Bab IV diarahkan untuk menjawab keempat rumusan masalah pada Subbab 1.2 melalui kontras sel faktorial berikut:

1. **Efek Utama Kondisi Reward (Rumusan Masalah 1).** Membandingkan kondisi PBRS terhadap *Original* pada setiap pasangan terpadan (`E02 - E01`, `E04 - E03`, `E06 - E05`, dan `E08 - E07`).
2. **Efek Utama Strategi HPO (Rumusan Masalah 2).** Membandingkan konfigurasi Optuna terhadap *Fixed* pada setiap pasangan terpadan (`E03 - E01`, `E04 - E02`, `E07 - E05`, dan `E08 - E06`), disertai perbandingan total biaya waktu komputasi.
3. **Interaksi Kondisi Reward dan Strategi HPO (Rumusan Masalah 3).** Menilai perubahan dampak PBRS pada jalur Optuna terhadap jalur *Fixed* melalui kontras *difference-in-differences*, yakni $\text{DiD}_{\text{DQN}}$ `= (E04 - E03) - (E02 - E01)` dan $\text{DiD}_{\text{PPO}}$ `= (E08 - E07) - (E06 - E05)`.
4. **Moderasi Algoritma DQN terhadap PPO (Rumusan Masalah 4).** Membandingkan arah dan besaran kontras utama serta interaksi dua arah antara DQN dan PPO, termasuk selisih moderasi tiga arah $\text{DiD}_{\text{DQN}} - \text{DiD}_{\text{PPO}}$.

Untuk menjawab keempat rumusan masalah tersebut tanpa mengasumsikan sebaran normal ataupun memaksakan uji ANOVA parametrik, setiap kondisi dilaporkan utuh per *seed* bersama rerata, simpangan baku, median, IQR, IQM, dan interval kepercayaan *percentile bootstrap* `95%` (`10.000` pencuplikan ulang deterministik, `seed = 42`) dengan IQM sebagai estimator pemusatan utama (Agarwal et al., 2021). Sesuai implementasi pada modul analisis penelitian, *bootstrap* antar-kondisi dan *difference-in-differences* mencuplik masing-masing kelompok `20` *seed* secara independen (tidak berpasangan) meskipun seluruh sel memakai indeks *seed* `1000`-`1019` yang sama; pendekatan konservatif ini mengabaikan kemungkinan korelasi lintas kondisi per *seed* dan dilaporkan dengan interval kepercayaan `95%` nominal per kontras tanpa koreksi multiplisitas maupun perhitungan daya statistik buatan. Apabila interval kepercayaan *bootstrap* suatu kontras masih mencakup angka nol, temuan dilaporkan apa adanya sebagai belum konklusif.



## BAB IV IMPLEMENTASI DAN PENGUJIAN

[TBD: Bab IV diisi setelah seluruh empat studi Optuna (`E03`, `E04`, `E07`, `E08`) dan 160 eksekusi pelatihan utama `E01`-`E08` selesai dijalankan serta dianalisis.]

## BAB V KESIMPULAN DAN SARAN

### 5.1 Kesimpulan

[TBD: Diisi setelah hasil pengujian Bab IV menjawab seluruh rumusan masalah penelitian.]

### 5.2 Saran

[TBD: Diisi berdasarkan temuan empiris dan keterbatasan eksperimen yang teramati pada Bab IV.]

## LAMPIRAN

[TBD: Salinan berkas konfigurasi akhir, ringkasan catatan metadata eksperimen, dan materi pendukung tambahan.]

## DAFTAR PUSTAKA

Abouelazm, A., Michel, J., & Zöllner, J. M. (2024). A review of reward functions for reinforcement learning in the context of autonomous driving. *arXiv preprint arXiv:2405.01440v3*. https://arxiv.org/abs/2405.01440

Adamczyk, J., Makarenko, V., Tiomkin, S., & Kulkarni, R. V. (2025). Bootstrapped reward shaping. *Proceedings of the AAAI Conference on Artificial Intelligence*, *39*, 15302-15310.

Agarwal, R., Schwarzer, M., Castro, P. S., Courville, A. C., & Bellemare, M. G. (2021). Deep reinforcement learning at the edge of the statistical precipice. *arXiv preprint arXiv:2108.13264v4*. https://arxiv.org/abs/2108.13264

Akiba, T., Sano, S., Yanase, T., Ohta, T., & Koyama, M. (2019). Optuna: A next-generation hyperparameter optimization framework. *Proceedings of the 25th ACM SIGKDD International Conference on Knowledge Discovery & Data Mining (KDD '19)*, 2623-2631. https://doi.org/10.1145/3292500.3330701

Andrychowicz, M., Raichuk, A., Stańczyk, P., Orsini, M., Girgin, S., Marinier, R., Hussenot, L., Geist, M., Pietquin, O., Michalski, M., Gelly, S., & Bachem, O. (2021). What matters for on-policy deep actor-critic methods? A large-scale study. *International Conference on Learning Representations (ICLR 2021)*.

Becktepe, J., Dierkes, J., Benjamins, C., Mohan, A., Salinas, D., Rajan, R., Hutter, F., Hoos, H. H., Lindauer, M., & Eimer, T. (2026). ARLBench: Flexible and efficient benchmarking for hyperparameter optimization in reinforcement learning. *Journal of Data-centric Machine Learning Research (DMLR)* (arXiv:2409.18827v2).

Bécsi, T., Aradi, S., Fehér, Á., Szalay, J., & Gáspár, P. (2018). Highway environment model for reinforcement learning. *IFAC-PapersOnLine*, *51*(22), 429-434. https://doi.org/10.1016/j.ifacol.2018.11.596

Behboudian, P., Satsangi, Y., Taylor, M. E., Harutyunyan, A., & Bowling, M. (2022). Policy invariant explicit shaping: An efficient alternative to reward shaping. *Neural Computing and Applications*, *34*, 1673-1686. https://doi.org/10.1007/s00521-021-06259-1

Berducci, L., Aguilar, E. A., Ničković, D., & Grosu, R. (2025). HPRS: Hierarchical potential-based reward shaping from task specifications. *Frontiers in Robotics and AI*, *11*, 1444188. https://doi.org/10.3389/frobt.2024.1444188

Berta, R., Lazzaroni, L., Capello, A., Cossu, M., Forneris, L., Pighetti, A., & Bellotti, F. (2024). Development of deep-learning-based autonomous agents for low-speed maneuvering in Unity. *Journal of Intelligent and Connected Vehicles*, *7*(3), 229-244. https://doi.org/10.26599/JICV.2023.9210039

Bouthillier, X., Delaunay, P., Bronzi, M., Trofimov, A., Nichyporuk, B., Szeto, J., Sepah, N., Raff, E., Madan, K., Voleti, V., Kahou, S. E., Michalski, V., Serdyuk, D., Arbel, T., Pal, C., Varoquaux, G., & Vincent, P. (2021). Accounting for variance in machine learning benchmarks. *arXiv preprint arXiv:2103.03098v1*. https://arxiv.org/abs/2103.03098

Chen, Y., Ji, C., Cai, Y., Yan, T., & Su, B. (2024). Deep reinforcement learning in autonomous car path planning and control: A survey. *arXiv preprint arXiv:2404.00340v1*. https://arxiv.org/abs/2404.00340

Choi, J., & Kim, S. (2025). Predictive risk-aware reinforcement learning for autonomous vehicles using safety potential. *Electronics*, *14*(22), 4446. https://doi.org/10.3390/electronics14224446

Colas, C., Sigaud, O., & Oudeyer, P.-Y. (2018). How many random seeds? Statistical power analysis in deep reinforcement learning experiments. *arXiv preprint arXiv:1806.08295v2*. https://arxiv.org/abs/1806.08295

Czechowski, P., Kawa, B., Sakhai, M., & Wielgosz, M. (2025). Deep reinforcement and IL for autonomous driving: A review in the CARLA simulation environment. *Applied Sciences*, *15*(16), 8972. https://doi.org/10.3390/app15168972

de la Fuente, N., & Vidal Guerra, D. A. (2024). A comparative study of deep reinforcement learning models: DQN vs PPO vs A2C. *arXiv preprint arXiv:2407.14151v1*. https://arxiv.org/abs/2407.14151

De Moor, B. J., Gijsbrechts, J., & Boute, R. N. (2022). Reward shaping to improve the performance of deep reinforcement learning in perishable inventory management? *European Journal of Operational Research*, *301*(2), 535-545. https://doi.org/10.1016/j.ejor.2021.10.045

Devlin, S. M., & Kudenko, D. (2012). Dynamic potential-based reward shaping. In *Proceedings of the 11th International Conference on Autonomous Agents and Multiagent Systems (AAMAS 2012)* (pp. 433-440). IFAAMAS.

Dulac-Arnold, G., Levine, N., Mankowitz, D. J., Li, J., Paduraru, C., Gowal, S., & Hester, T. (2021). Challenges of real-world reinforcement learning: Definitions, benchmarks and analysis. *Machine Learning*, *110*(9), 2419-2468. https://doi.org/10.1007/s10994-021-05961-4

Eimer, T., Lindauer, M., & Raileanu, R. (2023). Hyperparameters in reinforcement learning and how to tune them. *arXiv preprint arXiv:2306.01324v1*. https://arxiv.org/abs/2306.01324

Falkner, S., Klein, A., & Hutter, F. (2018). BOHB: Robust and efficient hyperparameter optimization at scale. In *Proceedings of the 35th International Conference on Machine Learning (ICML 2018)*, *PMLR 80*, 1437-1446.

Forbes, G. C., Gupta, N., Villalobos-Arias, L., Potts, C. M., Jhala, A., & Roberts, D. L. (2024a). Potential-based reward shaping for intrinsic motivation. In N. Alechina, V. Dignum, M. Dastani, & J. S. Sichman (Eds.), *Proceedings of the 23rd International Conference on Autonomous Agents and Multiagent Systems (AAMAS 2024)*. https://arxiv.org/abs/2402.07411

Forbes, G. C., Villalobos-Arias, L., Wang, J., Jhala, A., & Roberts, D. L. (2024b). Potential-based intrinsic motivation: Preserving optimality with complex, non-Markovian shaping rewards. *arXiv preprint arXiv:2410.12197v1*. https://arxiv.org/abs/2410.12197

Ghasemi, M. (2025). *Reinforcement learning for scheduling and routing: Electric vehicles charging and patrol scheduling* [Master's thesis, Wilfrid Laurier University]. Scholars Commons @ Laurier. https://scholars.wlu.ca/etd/2764

Grześ, M. (2017). Reward shaping in episodic reinforcement learning. In *Proceedings of the 16th International Conference on Autonomous Agents and Multiagent Systems (AAMAS 2017)* (pp. 565-573). ACM.

Gupta, D., Chandak, Y., Thomas, P. S., Jordan, S. M., & da Silva, B. C. (2023). Behavior alignment via reward function optimization. *arXiv preprint arXiv:2310.19007v2*. https://arxiv.org/abs/2310.19007

Henderson, P., Islam, R., Bachman, P., Pineau, J., Precup, D., & Meger, D. (2018). Deep reinforcement learning that matters. *Proceedings of the Thirty-Second AAAI Conference on Artificial Intelligence (AAAI-18)*, 3207-3214.

Huang, S., Gallouédec, Q., Felten, F., Raffin, A., Dossa, R. F. J., Zhao, Y., Sullivan, R., Makoviychuk, V., Makoviichuk, D., Danesh, M. H., Roumégous, C., Weng, J., Chen, C., Rahman, M. M., Araújo, J. G. M., Quan, G., Tan, D., Klein, T., Charakorn, R., ... Yi, B. (2024). Open RL benchmark: Comprehensive tracked experiments for reinforcement learning. *arXiv preprint arXiv:2402.03046v1*. https://arxiv.org/abs/2402.03046

Huang, S., Kanervisto, A., Raffin, A., Wang, W., Ontañón, S., & Dossa, R. F. J. (2022). A2C is a special case of PPO. *arXiv preprint arXiv:2205.09123v1*. https://arxiv.org/abs/2205.09123

Ibrahim, S., Mostafa, M., Jnadi, A., Salloum, H., & Osinenko, P. (2024). Comprehensive overview of reward engineering and shaping in advancing reinforcement learning applications. *IEEE Access*, *12*, 175473-175500. https://doi.org/10.1109/ACCESS.2024.3504735

Ito, K., Muff, J., & Eiben, A. E. (2026). Reinforcement learning for drone control: Lessons from hyperparameter optimization. In *Proceedings of the 2026 IEEE World Congress on Computational Intelligence (WCCI 2026)*.

Jaeger, B., Dauner, D., Beißwenger, J., Gerstenecker, S., Chitta, K., & Geiger, A. (2025). CaRL: Learning scalable planning policies with simple rewards. *arXiv preprint arXiv:2504.17838v3*. https://arxiv.org/abs/2504.17838

Kaur, P., Taghavi, S., Tian, Z., & Shi, W. (2021). A survey on simulators for testing self-driving cars. *arXiv preprint arXiv:2101.05337v1*. https://arxiv.org/abs/2101.05337

Kiran, B. R., Sobh, I., Talpaert, V., Mannion, P., Al Sallab, A. A., Yogamani, S., & Pérez, P. (2021). Deep reinforcement learning for autonomous driving: A survey. *arXiv preprint arXiv:2002.00444v2*. https://arxiv.org/abs/2002.00444

Kwiatkowski, A., Towers, M., Balis, J. U., Goulão, M., De Cola, G., Kallinteris, A., Perez-Vicente, R., Pierré, A., Tan, H., Terry, J., Deleu, T., Krimmel, M., Schulhoff, S., KG, A., Tai, J. J., & Younis, O. G. (2025). Gymnasium: A standardized interface for reinforcement learning environments. *Advances in Neural Information Processing Systems (NeurIPS 2025)* (arXiv:2407.17032v4).

Laidlaw, C., Singhal, S., & Dragan, A. (2025). Correlated proxies: A new definition and improved mitigation for reward hacking. *International Conference on Learning Representations (ICLR 2025)* (arXiv:2403.03185v4).

Leike, J., Martic, M., Everitt, T., Krakovna, V., Lefrancq, A., Ortega, P. A., Orseau, L., & Legg, S. (2017). AI safety gridworlds. *arXiv preprint arXiv:1711.09883v2*. https://arxiv.org/abs/1711.09883

Leurent, E. (2018). *An environment for autonomous driving decision-making* [`highway-env`, version 1.12.1]. GitHub / Farama Foundation. https://github.com/Farama-Foundation/HighwayEnv

Li, Z., Jin, G., Yu, R., Zhang, W., Chen, Z., Li, N., Xiong, L., Kolmanovsky, I., Filev, D., Leng, B., & Hu, J. (2026). A survey of reinforcement learning-based motion planning for autonomous driving: Lessons learned from a driving-task perspective. *arXiv preprint arXiv:2503.23650v2*. https://arxiv.org/abs/2503.23650

Lin, J., Zhang, P., Li, C., Zhou, Y., Wang, H., & Zou, X. (2022). APF-DPPO: An automatic driving policy learning method based on the artificial potential field method to optimize the reward function. *Machines*, *10*(7), 533. https://doi.org/10.3390/machines10070533

Liu, J. (2026). *Lane change decision planning for vehicles based on reinforcement learning* [Master's thesis, Technische Universität Dresden].

Lv, K., Pei, X., Chen, C., & Xu, J. (2022). A safe and efficient lane change decision-making strategy of autonomous driving based on deep reinforcement learning. *Mathematics*, *10*(9), 1551. https://doi.org/10.3390/math10091551

Mathieu, T., Della Vecchia, R., Shilova, A., Centa, M. M., Kohler, H., Maillard, O.-A., & Preux, P. (2024). AdaStop: Adaptive statistical testing for sound comparisons of deep RL agents. *arXiv preprint arXiv:2306.10882v3*. https://arxiv.org/abs/2306.10882

Mnih, V., Badia, A. P., Mirza, M., Graves, A., Harley, T., Lillicrap, T. P., Silver, D., & Kavukcuoglu, K. (2016). Asynchronous methods for deep reinforcement learning. *arXiv preprint arXiv:1602.01783v2*. https://arxiv.org/abs/1602.01783

Mnih, V., Kavukcuoglu, K., Silver, D., Graves, A., Antonoglou, I., Wierstra, D., & Riedmiller, M. (2013). Playing Atari with deep reinforcement learning. *arXiv preprint arXiv:1312.5602v1*. https://arxiv.org/abs/1312.5602

Mnih, V., Kavukcuoglu, K., Silver, D., Rusu, A. A., Veness, J., Bellemare, M. G., Graves, A., Riedmiller, M., Fidjeland, A. K., Ostrovski, G., Petersen, S., Beattie, C., Sadik, A., Antonoglou, I., King, H., Kumaran, D., Wierstra, D., Legg, S., & Hassabis, D. (2015). Human-level control through deep reinforcement learning. *Nature*, *518*(7540), 529-533. https://doi.org/10.1038/nature14236

Müller, H., & Kudenko, D. (2025). Improving the effectiveness of potential-based reward shaping in reinforcement learning. *arXiv preprint arXiv:2502.01307v1*. https://arxiv.org/abs/2502.01307

Ng, A. Y., Harada, D., & Russell, S. (1999). Policy invariance under reward transformations: Theory and application to reward shaping. In I. Bratko & S. Dzeroski (Eds.), *Proceedings of the Sixteenth International Conference on Machine Learning (ICML 1999)* (pp. 278-287). Morgan Kaufmann.

Özkaya, E., & Gauger, N. R. (2026). Optimal reward shaping: Autonomous car parking case study. *arXiv preprint arXiv:2607.23617v1*. https://arxiv.org/abs/2607.23617

Park, J., Yang, H., Lee, M. W., Choi, W.-S., Zhang, B.-T., & Lee, M. (2025). From sparse to dense: Toddler-inspired reward transition in goal-oriented reinforcement learning. *arXiv preprint arXiv:2501.17842v1*. https://arxiv.org/abs/2501.17842

Patterson, A., Neumann, S., White, M., & White, A. (2024). Empirical design in reinforcement learning. *Journal of Machine Learning Research*, *25*(318), 1-63.

Petryshyn, B., Postupaiev, S., Ben Bari, S., & Ostreika, A. (2024). Deep reinforcement learning for autonomous driving in Amazon Web Services DeepRacer. *Information*, *15*(2), 113. https://doi.org/10.3390/info15020113

Pineau, J., Vincent-Lamarre, P., Sinha, K., Larivière, V., Beygelzimer, A., d'Alché-Buc, F., Fox, E., & Larochelle, H. (2020). Improving reproducibility in machine learning research (A report from the NeurIPS 2019 reproducibility program). *arXiv preprint arXiv:2003.12206v4*. https://arxiv.org/abs/2003.12206

Raffin, A., Hill, A., Gleave, A., Kanervisto, A., Ernestus, M., & Dormann, N. (2021). Stable-Baselines3: Reliable reinforcement learning implementations. *Journal of Machine Learning Research*, *22*(268), 1-8.

Roy, J. (2024). *Effective reward specification in deep reinforcement learning* [Doctoral dissertation, Polytechnique Montréal]. arXiv:2412.07177v1.

Sachdeva, R., Gakhar, R., Awasthi, S., Singh, K., Pandey, A., & Parihar, A. S. (2024). *Uncertainty and noise aware decision making for autonomous vehicles: A Bayesian approach* [Preprint]. TechRxiv. https://doi.org/10.36227/techrxiv.170473946.60541924/v1

Schulman, J., Wolski, F., Dhariwal, P., Radford, A., & Klimov, O. (2017). Proximal policy optimization algorithms. *arXiv preprint arXiv:1707.06347v2*. https://arxiv.org/abs/1707.06347

Setiawan, M. A., Setiadi, D. R. I. M., Astuti, E. Z., Sutojo, T., & Setiyanto, N. A. (2024). Exploring deep Q-network for autonomous driving simulation across different driving modes. *Journal of Future Artificial Intelligence and Technologies*, *1*(3), 217-227. https://doi.org/10.62411/faith.3048-3719-31

Shu, Y., Xu, J., Tang, J., Gao, R., & Sun, C. (2025). LA-RL: Language action-guided reinforcement learning with safety guarantees for autonomous highway driving. *arXiv preprint arXiv:2512.05686v1*. https://arxiv.org/abs/2512.05686

Sutton, R. S., & Barto, A. G. (2016). *Reinforcement learning: An introduction* (2nd ed., draft in progress). MIT Press.

Wang, Y., Yang, M., Dong, R., Sun, B., Liu, F., & Hou U, L. (2023). Efficient potential-based exploration in reinforcement learning using inverse dynamic bisimulation metric. *Advances in Neural Information Processing Systems (NeurIPS 2023)*.

Wiewiora, E. (2003). Potential-based shaping and Q-value initialization are equivalent. *Journal of Artificial Intelligence Research*, *19*, 205-208.

Ye, Q., Zhou, R., Huang, J., Liu, Y., & Song, X. (2026). Risk-sensitive distributional proximal policy optimization for safe highway lane-change decision-making. *Applied Sciences*, *16*(12), 6271. https://doi.org/10.3390/app16126271

Yildiz, S. A., Şahinaslan, Ö., Borandağ, E., & Yücalar, F. (2026). Comparing the performance of PPO and DQN algorithms in different game environments using a reinforcement learning approach. *Journal of Innovative Science and Engineering*, *10*(1), 138-157. https://doi.org/10.38088/jise.1753889

Zou, H., Ren, T., Yan, D., Su, H., & Zhu, J. (2019). Reward shaping via meta-learning. *arXiv preprint arXiv:1901.09330v1*. https://arxiv.org/abs/1901.09330
