EVALUASI CANONICAL POTENTIAL-BASED REWARD SHAPING PADA ALGORITMA DQN DAN PPO DALAM GYMNASIUM HIGHWAYENV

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
Dhanny Setiawan, S.T., M.T.

## ABSTRAK

[TBD: Disusun setelah eksperimen utama dan analisis statistik selesai.]

## KATA PENGANTAR

[TBD: Disusun pada tahap finalisasi naskah Tugas Akhir.]

## DAFTAR ISI

[TBD: Diperbarui otomatis pada Microsoft Word atau LibreOffice setelah seluruh bab lengkap.]

## DAFTAR GAMBAR

[TBD: Diperbarui setelah gambar hasil eksperimen masuk pada Bab III dan Bab IV.]

## DAFTAR TABEL

[TBD: Diperbarui setelah tabel rancangan dan hasil eksperimen masuk pada Bab III dan Bab IV.]

## DAFTAR SIMBOL

[TBD: Diisi pada tahap finalisasi naskah apabila diperlukan daftar simbol.]

## DAFTAR LAMPIRAN

[TBD: Diisi pada tahap finalisasi naskah.]

## BAB I PENDAHULUAN

### 1.1 Latar Belakang

Pengambilan keputusan taktis pada kendaraan otonom di jalan tol menuntut agen pengemudi otonom mengatur kecepatan longitudinal sekaligus melakukan perpindahan lajur lateral secara berkelanjutan di tengah lalu lintas yang dinamis (Kiran et al., 2021; Li et al., 2026). Persoalan kendali berurutan tersebut lazim dimodelkan sebagai *Markov Decision Process* (MDP) agar agen *reinforcement learning* (RL) dapat mempelajari kebijakan berkendara (*policy*) jangka panjang melalui interaksi langsung dengan lingkungan simulasi (*environment*), tanpa bergantung pada aturan tetap yang disusun secara manual (Sutton & Barto, 2016; Bécsi et al., 2018; Leurent, 2018). Simulator lalu lintas berbasis kinematika dua dimensi seperti HighwayEnv menyediakan lingkungan jalan tol multi-lajur ringan dengan perilaku kendaraan sekitar berbasis *Intelligent Driver Model* (IDM) dan model perpindahan lajur MOBIL, sehingga pengujian terkendali lintas banyak inisialisasi acak (*random seed*) serta perbandingan antar-algoritma dapat dijalankan jauh lebih hemat komputasi dibandingkan simulator visual tiga dimensi (Berta et al., 2024; Liu, 2026).

Namun, penerapan *deep reinforcement learning* (DRL) pada simulasi berkendara dihadapkan pada empat persoalan teknis yang saling memengaruhi. Pertama, algoritma DRL berbeda memproses pengalaman interaksi dengan cara pembaruan yang tidak seragam. *Deep Q-Network* (DQN) mempelajari nilai kebergunaan setiap aksi secara *off-policy* dengan mencuplik ulang pengalaman lama dari penyangga memori (*replay buffer*) serta memakai jaringan target terpisah yang diperbarui secara berkala (Mnih et al., 2013, 2015). Sebaliknya, *Proximal Policy Optimization* (PPO) memperbarui kebijakan stokastik secara *on-policy* langsung dari kumpulan pengalaman terkini (*rollout*) sambil membatasi lonjakan pembaruan kebijakan agar proses belajar tetap stabil (Schulman et al., 2017). Pada simulasi HighwayEnv, penelitian terdahulu mencatat perbedaan karakter keselamatan dan kecepatan kedua algoritma tersebut: Ghasemi (2025) melaporkan tingkat tabrakan sekitar 20% pada DQN dengan kecenderungan berpindah lajur lebih sering dibandingkan di bawah 10% pada PPO di `highway-fast-v0`, sedangkan Liu (2026) mendapati DQN menghasilkan kecepatan rata-rata tertinggi sebesar 90,27 km/jam namun disertai tingkat tabrakan tertinggi sebesar 36,36% dibandingkan PPO sebesar 87,35-88,27 km/jam dengan tabrakan 29-31%. Setiawan et al. (2024) juga menunjukkan bahwa tingginya rasio penyelesaian episode pada DQN (90,75-95,88%) tidak selalu sejalan dengan akumulasi *reward*, sementara Yildiz et al. (2026) mengamati perbedaan biaya waktu komputasi per langkah serta pembalikan peringkat kinerja antar-tugas antara DQN dan PPO.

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
4. Membandingkan perbedaan arah maupun besaran efek utama PBRS, efek strategi *hyperparameter*, serta interaksi tiga arah (*Algoritma* X *Kondisi Reward* X *Strategi Hyperparameter*) antara algoritma DQN dan PPO berdasarkan statistik sebaran lintas *random seed* independen dan uji inferensi statistik terkoreksi.

### 1.4 Batasan Masalah

Agar pengujian tetap terkendali dan hasil dapat ditafsirkan secara terukur, ruang lingkup penelitian dibatasi pada ketentuan berikut:

1. **Algoritma yang diuji.** Penelitian membandingkan implementasi standar DQN (*off-policy value-based*) dan PPO (*on-policy clipped actor-critic*) pada pustaka `stable-baselines3` versi 2.9.2. Pengembangan lanjutan seperti Double DQN, Dueling DQN, *Prioritized Experience Replay*, maupun A2C tidak diikutsertakan dalam eksperimen utama guna menjaga kesetaraan cakupan desain faktorial; eksklusi A2C merupakan batasan ruang lingkup komputasi karena kesetaraan antara PPO dan A2C hanya muncul pada pengaturan khusus satu kali pembaruan tanpa pembatasan rasio maupun normalisasi (Huang et al., 2022).
2. **Lingkungan simulasi.** Eksperimen utama dijalankan pada satu tugas simulasi jalan tol `highway-env` versi 1.12.1 melalui antarmuka Gymnasium 1.4.0 [TBD: pilihan final antara `highway-v0` atau `highway-fast-v0`, termasuk parameter konfigurasi dan batas durasi episode ditetapkan setelah studi pendahuluan selesai].
3. **Kondisi imbalan.** Perbandingan dilakukan antara *reward* bawaan lingkungan (*Original*) dan *reward* bawaan ditambah suku *shaping* PBRS kanonik yang menetapkan nilai potensial nol pada keadaan terminal sejati serta menyamakan faktor diskonto *shaping* dengan faktor diskonto agen. Koefisien fungsi potensial dibekukan di luar pencarian Optuna agar pencarian *hyperparameter* tidak bercampur dengan penyetelan fungsi *reward* (Özkaya & Gauger, 2026).
4. **Strategi penalaan parameter.** Strategi *Fixed* menggunakan *hyperparameter* hasil penalaan manual studi pendahuluan yang dipertahankan identik antara kondisi *Original* dan PBRS pada tiap algoritma. Strategi Optuna menjalankan studi optimasi terpisah pada setiap sel beroptimasi dengan ruang pencarian, jumlah *trial*, dan anggaran langkah yang setara, dinilai berdasarkan *return* validasi tanpa *shaping* pada *seed* penalaan yang terpisah penuh dari *seed* pengujian akhir (Eimer et al., 2023).
5. **Evaluasi dan replikasi.** Penilaian akhir dilakukan secara deterministik menggunakan *reward* asli tanpa *shaping* dengan unit analisis berupa *random seed* independen, bukan episode individual dari satu model yang sama (Colas et al., 2018; Bouthillier et al., 2021). Pelaporan mencakup seluruh data per *seed*, metrik kinerja, keselamatan, efisiensi sampel, serta sebaran ketidakpastian.
6. **Batasan generalisasi.** Hasil penelitian berlaku khusus pada simulasi kinematika dua dimensi `highway-env`, implementasi `stable-baselines3` 2.9.2, fungsi potensial yang ditetapkan, serta anggaran komputasi studi ini. Temuan simulasi tidak dapat diklaim sebagai bukti keselamatan atau kesiapan penerapan kendaraan otonom pada lalu lintas jalan raya nyata (Kaur et al., 2021; Dulac-Arnold et al., 2021).

### 1.5 Kegunaan Hasil

Penelitian ini diharapkan memberikan dua manfaat utama berikut:

1. **Kegunaan empiris.** Memberikan bukti kuantitatif terkendali mengenai kapan dan bagaimana PBRS kanonik memengaruhi pembelajaran, keselamatan, dan stabilitas DQN serta PPO pada tugas berkendara multi-lajur, sekaligus memperjelas sejauh mana efek tersebut berubah ketika konfigurasi *hyperparameter* dioptimasi secara independen menggunakan Optuna.
2. **Kegunaan metodologis.** Menyediakan rancangan pipeline eksperimen yang terstruktur, terdokumentasi versi perangkat lunaknya, memisahkan pencatatan *reward* asli dan suku *shaping*, serta menjaga pemisahan *seed* penalaan dan pengujian sehingga dapat dijadikan acuan praktis bagi studi komparatif DRL pada lingkungan simulasi.

### 1.6 Sistematika Penulisan

Penulisan Tugas Akhir disusun dalam lima bab dengan pembagian sebagai berikut:

1. **BAB I PENDAHULUAN.** Menguraikan latar belakang masalah, rumusan masalah, maksud dan tujuan, batasan masalah, kegunaan hasil, serta sistematika penulisan Tugas Akhir.
2. **BAB II LANDASAN TEORI.** Membahas kerangka metodologi penelitian eksperimental komparatif dan reprodusibilitas, teori dasar *reinforcement learning*, pengenalan fungsi nilai dan DRL, mekanisme tingkat tinggi DQN dan PPO, rekayasa *reward* dan PBRS, optimasi *hyperparameter* dengan Optuna, simulasi berkendara HighwayEnv, prinsip evaluasi statistik, tinjauan penelitian terkait beserta kesenjangan dan hipotesis kerja, serta perangkat lunak yang digunakan.
3. **BAB III PERANCANGAN PERANGKAT LUNAK.** Menjelaskan rancangan arsitektur perangkat lunak dan protokol eksperimen faktorial 2 X 2 X 2, pemilihan varian lingkungan hasil studi pendahuluan, perancangan PBRS, konfigurasi tetap dan ruang pencarian Optuna, pembagian *random seed*, metrik evaluasi, serta metode analisis statistik. Penamaan serta susunan rinci subbab Bab III mengikuti konfirmasi pembimbing terhadap pedoman penulisan yang berlaku.
4. **BAB IV IMPLEMENTASI DAN PENGUJIAN.** Memaparkan implementasi sistem eksperimen, verifikasi teknis, hasil studi pendahuluan, pelaksanaan pelatihan dan evaluasi delapan kombinasi eksperimen utama, penyajian data per *seed*, kurva pembelajaran, serta analisis statistik dan pembahasan atas seluruh rumusan masalah.
5. **BAB V KESIMPULAN DAN SARAN.** Menyajikan jawaban langsung atas seluruh rumusan masalah beserta status dukungan hipotesis berdasarkan bukti empiris, keterbatasan penelitian, dan saran bagi penelitian lanjutan.

## BAB II LANDASAN TEORI

### 2.1 Metodologi Penelitian

Penelitian ini menggunakan pendekatan kuantitatif eksperimental komparatif untuk mengevaluasi pengaruh faktor perlakuan terhadap keluaran terukur dalam kondisi terkendali. Dalam eksperimen *reinforcement learning*, algoritma pembelajaran, formulasi *reward*, dan strategi penalaan *hyperparameter* berperan sebagai variabel perlakuan, sedangkan spesifikasi lingkungan simulasi, ruang observasi, ruang aksi, anggaran interaksi lingkungan, serta aturan evaluasi dipertahankan seragam pada seluruh kondisi uji (Henderson et al., 2018; Bouthillier et al., 2021). Pengendalian faktor eksternal diperlukan agar selisih kinerja dan tingkat keselamatan dapat diatribusikan secara langsung kepada faktor desain yang dibandingkan, bukan kepada perbedaan implementasi pustaka atau ketidaksamaan jadwal evaluasi.

#### 2.1.1 Penelitian Eksperimental Komparatif

Desain eksperimen dalam penelitian ini disusun sebagai faktorial penuh 2 X 2 X 2 yang memadukan faktor algoritma (DQN dan PPO), faktor kondisi *reward* (*Original* dan PBRS), serta faktor strategi *hyperparameter* (*Fixed* dan Optuna HPO), menghasilkan delapan kombinasi perlakuan utama. Pembandingan antara algoritma *off-policy* DQN dan algoritma *on-policy* PPO memerlukan ketelitian metodologis karena kedua keluarga algoritma memanfaatkan anggaran langkah interaksi secara berbeda. Pada jumlah langkah interaksi lingkungan yang sama, DQN dapat melakukan pembaruan gradien berulang kali memakai sampel ulang dari penyangga memori, sedangkan PPO mengumpulkan segmen *rollout* berurutan dari kebijakan aktif lalu memperbarui bobot jaringan selama beberapa pengulangan pada segmen tersebut (Mnih et al., 2015; Schulman et al., 2017). Oleh sebab itu, penyamaan total langkah interaksi lingkungan mengendalikan kuota pengalaman dari simulator, namun tetap menuntut pencatatan biaya waktu komputasi sebagai variabel pembanding tersendiri (Yildiz et al., 2026).

Selain kesetaraan anggaran interaksi, validitas perbandingan *Fixed* terhadap Optuna bergantung pada isolasi *seed* dan kesetaraan anggaran pencarian. Eimer et al. (2023) membuktikan bahwa mengoptimasi *hyperparameter* menggunakan *random seed* yang sama dengan evaluasi akhir menghasilkan skor optimis yang gagal tergeneralisasi ke inisialisasi baru. Untuk mencegah kebocoran evaluasi (*evaluation leakage*), seluruh uji coba penalaan Optuna dalam penelitian ini dibatasi hanya melihat *seed* penalaan dan validasi internal, sementara konfigurasi terpilih dilatih ulang dari awal pada himpunan *seed* pengujian terpisah (Eimer et al., 2023; Patterson et al., 2024).

#### 2.1.2 Reprodusibilitas dan Validitas Statistik Eksperimen

Reprodusibilitas eksperimen komputasional menuntut pencatatan eksplisit atas seluruh sumber variasi, meliputi versi bahasa pemrograman dan pustaka, spesifikasi perangkat keras, konfigurasi penuh lingkungan dan algoritma, nilai *random seed*, serta prosedur evaluasi (Pineau et al., 2020; Huang et al., 2024). Pada pembelajaran DRL, inisialisasi bobot jaringan saraf, urutan eksplorasi acak, stokastisitas kebijakan, pengambilan sampel acak pelatihan, dan variasi awal lalu lintas simulator menyebabkan keragaman hasil antar-proses pelatihan meskipun kode dan konfigurasi identik (Henderson et al., 2018; Colas et al., 2018).

Karena itu, penelitian ini menetapkan satu proses pelatihan independen per *random seed* sebagai satu unit analisis statistik. Episode evaluasi yang dijalankan setelah pelatihan selesai merupakan pengamatan berulang atas satu kebijakan terlatih yang sama, sehingga harus dirata-ratakan terlebih dahulu per *seed* sebelum masuk ke analisis inferensi lintas kondisi (Colas et al., 2018; Bouthillier et al., 2021; Patterson et al., 2024). Memperlakukan episode evaluasi dari satu model sebagai sampel independen akan menggelembungkan ukuran sampel semu dan menghasilkan kesimpulan statistik yang keliru. Sebagai pelengkap, ukuran titik tunggal seperti rerata aritmetika dipasangkan dengan *Interquartile Mean* (IQM), median, *interquartile range* (IQR), simpangan baku, dan interval kepercayaan *bootstrap* berstratifikasi agar sebaran hasil serta ketidakpastian estimasi tetap terbaca utuh (Agarwal et al., 2021; Mathieu et al., 2024).

### 2.2 Teori Khusus Tugas Akhir

#### 2.2.1 Reinforcement Learning dan Markov Decision Process

*Reinforcement learning* (RL) memodelkan pembelajaran pengambilan keputusan berurutan melalui interaksi berulang antara agen dan lingkungan dinamis tanpa pengawasan label benar-salah secara langsung (Sutton & Barto, 2016). Kerangka matematis yang umum digunakan untuk menggambarkan interaksi tersebut adalah *Markov Decision Process* (MDP), yang tersusun atas himpunan keadaan lingkungan (*state*), himpunan aksi yang dapat dipilih agen (*action*), mekanisme transisi dari satu keadaan ke keadaan berikutnya, fungsi imbalan skalar (*reward*), serta faktor diskonto yang menimbang pentingnya imbalan masa depan dibandingkan imbalan saat ini. Pada setiap langkah waktu diskret, agen mengamati kondisi saat ini, memilih satu aksi berdasarkan kebijakannya (*policy*), menerima nilai *reward* serta kondisi baru dari lingkungan, lalu mengulangi siklus tersebut hingga episode berakhir. Asumsi Markov menyatakan bahwa kondisi saat ini sudah merangkum seluruh informasi relevan yang menentukan peluang transisi dan imbalan ke depan tanpa memerlukan jejak riwayat panjang sebelumnya (Sutton & Barto, 2016).

Dalam penerapan simulasi, perbedaan antara keadaan penuh dan observasi perlu diperhatikan secara cermat. Ketika sensor atau jangkauan persepsi agen hanya menampilkan beberapa kendaraan terdekat di sekitar kendaraan utama (*ego*), agen sebenarnya bekerja di atas gambaran parsial dari keadaan simulator penuh (Sutton & Barto, 2016; Leurent, 2018). Tujuan pelatihan adalah menemukan kebijakan terbaik yang memaksimalkan akumulasi *reward* terdiskonto sepanjang episode. Nilai faktor diskonto mengatur sejauh mana agen mementingkan dampak jangka panjang dibandingkan keuntungan sesaat, sedangkan proses pelatihan menuntut keseimbangan antara eksplorasi (mencoba aksi baru yang belum pasti hasilnya) dan eksploitasi (memilih aksi dengan perkiraan imbalan tertinggi sejauh ini). Selain itu, standar Gymnasium modern membedakan secara tegas dua jenis akhir episode, yaitu terminasi sejati (`terminated`) ketika episode benar-benar usai karena kegagalan atau tercapainya kondisi akhir, dan pemotongan batas waktu (`truncated`) ketika simulasi dihentikan semata-mata karena durasi maksimum tercapai (Kwiatkowski et al., 2025). Pembedaan ini krusial agar estimasi nilai masa depan tidak ikut dinolkan pada episode yang sekadar habis waktu, karena pencampuradukan keduanya merusak estimasi pembelajaran maupun validitas *reward shaping* episodik (Grześ, 2017; Kwiatkowski et al., 2025).

#### 2.2.2 Fungsi Nilai dan Pendekatan Pembaruan

Untuk mengevaluasi kualitas suatu kebijakan, pembelajaran penguatan menggunakan dua konsep ukuran nilai utama, yaitu fungsi nilai keadaan (*state-value function*) yang memperkirakan total *reward* harapan mulai dari suatu keadaan tertentu, dan fungsi nilai aksi (*action-value function*) yang memperkirakan total *reward* harapan setelah mengambil suatu aksi spesifik pada keadaan tersebut (Sutton & Barto, 2016). Selisih antara nilai suatu aksi spesifik terhadap rata-rata nilai keadaan tempat aksi tersebut diambil dikenal sebagai nilai keunggulan (*advantage*), yang menunjukkan apakah suatu aksi lebih baik atau lebih buruk dibandingkan kebiasaan kebijakan saat itu. Hubungan timbal balik antara nilai keadaan saat ini dengan *reward* langsung ditambah nilai terdiskonto keadaan berikutnya dirumuskan melalui prinsip rekursif Bellman, sehingga agen dapat memperbaiki perkiraan nilai jangka panjang cukup dengan membandingkan estimasi antar-langkah yang berurutan tanpa harus menunggu episode selalu selesai (Sutton & Barto, 2016).

Berdasarkan cara mengumpulkan dan memanfaatkan data pengalaman untuk memperbarui nilai maupun kebijakan tersebut, algoritma RL terbagi ke dalam dua pendekatan utama (Sutton & Barto, 2016). Pendekatan *off-policy* memisahkan kebijakan yang digunakan untuk menjelajahi lingkungan dari kebijakan target yang sedang dioptimasi, sehingga agen dapat menyimpan pengalaman lampau dan menggunakannya berulang kali selama pelatihan. Sebaliknya, pendekatan *on-policy* memperkirakan nilai dan arah pembaruan langsung dari lintasan pengalaman terbaru yang dihasilkan oleh kebijakan aktif saat itu, sehingga sampel lama segera ditinggalkan begitu bobot kebijakan berubah.

#### 2.2.3 Deep Reinforcement Learning

Ketika ruang keadaan bersifat kontinu atau memiliki banyak fitur sekaligus, seperti posisi serta kecepatan relatif beberapa kendaraan di jalan tol secara bersamaan, penyusunan tabel nilai diskret menjadi tidak praktis lagi. *Deep reinforcement learning* (DRL) mengatasi keterbatasan tersebut dengan menggantikan tabel nilai atau aturan kebijakan menggunakan jaringan saraf tiruan sebagai pengaproksimasi fungsi (Mnih et al., 2013, 2015). Kendati jauh lebih fleksibel untuk data kontinu berdimensi tinggi, kombinasi antara jaringan saraf tiruan, pembaruan berbasis estimasi antar-langkah (*bootstrapping*), dan distribusi data yang terus bergeser seiring membaiknya kebijakan dapat memicu ketidakstabilan pelatihan.

Kajian empiris memperlihatkan bahwa stabilitas pelatihan DRL sangat bergantung pada penanganan korelasi antar-langkah berurutan, target pembelajaran yang ikut bergerak, skala *reward*, inisialisasi awal jaringan, serta detail implementasi kode (Mnih et al., 2015; Henderson et al., 2018; Andrychowicz et al., 2021). Henderson et al. (2018) membuktikan bahwa perbedaan kecil pada implementasi atau setelan *hyperparameter* antar-pustaka sering menghasilkan selisih kinerja yang lebih besar dibandingkan perbedaan nama algoritmanya sendiri. Karena itu, penelitian ini menggunakan satu basis kode terstandardisasi bersama melalui pustaka `stable-baselines3` (Raffin et al., 2021) agar perbandingan antar-algoritma terbebas dari bias perbedaan implementasi.

#### 2.2.4 Deep Q-Network (DQN)

*Deep Q-Network* (DQN) merupakan algoritma DRL *off-policy* berbasis nilai yang dirancang untuk ruang aksi diskret melalui gabungan jaringan saraf tiruan dan tiga mekanisme penstabil utama (Mnih et al., 2013, 2015). Pertama, penyangga pengalaman (*experience replay buffer*) menyimpan riwayat transisi pengalaman lalu mencuplik sampel pelatihan secara acak untuk memutus keterkaitan berurutan antar-langkah berkendara yang berdekatan. Kedua, jaringan target (*target network*) mempertahankan salinan bobot jaringan rujukan tetap beku selama selang langkah tertentu sebelum diselaraskan ulang, sehingga target nilai pembaruan tidak berosilasi liar pada setiap langkah gradien (Mnih et al., 2015). Ketiga, eksplorasi *epsilon-greedy* menyeimbangkan pengumpulan pengalaman dengan memilih aksi acak pada probabilitas yang menurun bertahap sepanjang fase awal pelatihan dan memilih aksi bernilai tertinggi di luar peluang acak tersebut.

Dalam implementasi standar pada `stable-baselines3` 2.9.2, varian DQN yang digunakan adalah bentuk baku satu langkah tanpa perluasan Double DQN, Dueling DQN, ataupun *Prioritized Experience Replay*, memakai fungsi kerugian *Huber loss* untuk meredam lonjakan gradien dari kesalahan estimasi ekstrem. Karena memprediksi nilai diskret untuk setiap pilihan aksi secara langsung, DQN cocok berpasangan dengan aksi taktis diskret pada simulasi jalan tol, walaupun tetap memiliki kecenderungan melebih-lebihkan perkiraan nilai aksi serta mendorong manuver berpindah lajur yang agresif bila jadwal target dan eksplorasi belum dikalibrasi dengan tepat (Ghasemi, 2025; Liu, 2026; Sachdeva et al., 2024).

#### 2.2.5 Proximal Policy Optimization (PPO)

*Proximal Policy Optimization* (PPO) adalah algoritma *on-policy* berarsitektur *actor-critic* yang melatih jaringan aktor untuk menghasilkan probabilitas pemilihan aksi bersama jaringan kritik yang memprediksi nilai keadaan sebagai pembanding (Schulman et al., 2017). Pada setiap siklus pembaruan, agen mengumpulkan segmen lintasan pengalaman menggunakan kebijakan aktifnya, lalu menghitung perkiraan keunggulan setiap aksi menggunakan metode *Generalized Advantage Estimation* (GAE) untuk menyeimbangkan ketepatan perkiraan jangka panjang terhadap keragaman sampel (Schulman et al., 2017). Pada implementasi baku `stable-baselines3` 2.9.2, nilai keunggulan tersebut dinormalisasi pada level *minibatch* agar besaran sinyal pembaruan kebijakan lebih stabil terhadap variasi skala *reward* (Raffin et al., 2021).

Untuk menjaga agar satu siklus pembaruan multi-*epoch* tidak merusak kebijakan secara tiba-tiba, PPO menggunakan objektif terklip (*clipped surrogate objective*) yang membatasi seberapa jauh rasio perubahan peluang kebijakan baru boleh menyimpang dari kebijakan lama, disertai komponen kerugian prediksi kritik dan bonus entropi untuk menjaga keberagaman eksplorasi (Schulman et al., 2017). Meskipun sekilas memiliki struktur *actor-critic* yang mirip dengan *Advantage Actor-Critic* (A2C) yang dikembangkan sebelumnya (Mnih et al., 2016), kajian Huang et al. (2022) membuktikan bahwa kesetaraan PPO dan A2C hanya berlaku ketika PPO dijalankan dalam pengaturan khusus satu kali *epoch* tanpa normalisasi *advantage*, tanpa pembatasan *clipping*, dan memakai pengoptimal serta setelan tertentu. Dalam konfigurasi standar multi-*epoch* dengan pengoptimal Adam, PPO memperlihatkan kestabilan pembaruan tersendiri sekaligus tetap peka terhadap ukuran *minibatch*, panjang segmen *rollout*, dan skala *reward* komposit (Andrychowicz et al., 2021; Jaeger et al., 2025).

#### 2.2.6 Rekayasa Reward dan Tantangan Spesifikasi

*Reward engineering* berfokus merancang atau menyetel fungsi *reward* utama agar mencerminkan tujuan domain berkendara secara utuh, mencakup ketepatan laju kendaraan, jarak aman, kepatuhan lajur, dan pencegahan tabrakan (Abouelazm et al., 2024; Ibrahim et al., 2024). Namun, penambahan suku penalti atau bonus secara langsung ke fungsi imbalan utama, misalnya memberi penalti bertingkat berdasarkan kedekatan jarak (Petryshyn et al., 2024) atau medan potensial buatan yang menggantikan struktur imbalan bawaan (Lin et al., 2022), pada dasarnya menciptakan masalah optimasi baru yang berbeda dari masalah awal (Ibrahim et al., 2024; Roy, 2024). Perubahan bobot komposit yang tampak ringan berpotensi menggeser kecenderungan agresivitas manuver (Ye et al., 2026) atau memicu *reward hacking*, yakni ketika agen mengumpulkan skor imbalan proksi tinggi tanpa benar-benar mengemudi secara selamat dan efisien (Leike et al., 2017; Laidlaw et al., 2025; Shu et al., 2025). Karena alasan tersebut, kajian *reward shaping* yang terkontrol mewajibkan fungsi *reward* asli dipertahankan utuh serta mewajibkan evaluasi akhir diukur murni di atas *reward* asli beserta indikator keselamatan nyata (Leike et al., 2017; Ibrahim et al., 2024).

#### 2.2.7 Potential-Based Reward Shaping (PBRS)

*Potential-Based Reward Shaping* (PBRS) yang diperkenalkan oleh Ng et al. (1999) menyediakan mekanisme formal untuk menambahkan sinyal bimbingan antara langkah tanpa menggeser himpunan kebijakan optimal masalah asli. Suku tambahan *shaping* $F(s, s')$ dibentuk dari selisih nilai potensial keadaan terdiskonto ketika agen berpindah dari keadaan $s$ menuju keadaan $s'$:

$$F(s, s') = \gamma \Phi(s') - \Phi(s)$$

Keterangan: $F(s, s')$ menyatakan suku *reward* tambahan dari transisi keadaan $s$ ke $s'$, $\gamma$ menyatakan faktor diskonto yang nilainya disamakan dengan faktor diskonto agen pembelajaran, dan $\Phi(s)$ menyatakan fungsi potensial bernilai riil terbatas yang memetakan kualitas suatu keadaan. Sinyal *reward* yang diterima agen selama proses pelatihan, $R'(s, a, s')$, kemudian dihitung dengan menjumlahkan *reward* asli lingkungan $R(s, a, s')$ dengan suku tambahan $F(s, s')$ sebagai berikut:

$$R'(s, a, s') = R(s, a, s') + F(s, s')$$

Selama rentang satu lintasan episode, bagian potensial tengah antar-langkah berurutan saling menghilangkan secara berantai (*telescoping*), sehingga total kontribusi sinyal *shaping* sepanjang lintasan hanya menyisakan pengaruh nilai potensial di awal episode dan di akhir episode (Ng et al., 1999). Dengan demikian, penambahan suku potensial tersebut bersifat perlu dan cukup untuk menjaga agar kebijakan optimal pada lingkungan pelatihan tetap sejalan dengan kebijakan optimal pada lingkungan asli tanpa *shaping* (Ng et al., 1999).

Dalam penerapan PBRS pada tugas simulasi DRL episodik di penelitian ini, tiga ketentuan metodologis perlu dijaga secara ketat:

1. **Nilai potensial nol pada terminasi sejati.** Pada tugas episodik yang panjang episodenya bervariasi tergantung keberhasilan atau kegagalan agen, suku sisa potensial di ujung episode dapat memengaruhi pilihan waktu berakhir apabila tidak bernilai nol. Karena itu, fungsi potensial pada setiap keadaan terminal sejati akibat tabrakan atau keluar jalur wajib ditetapkan bernilai nol (Grześ, 2017). Sebaliknya, apabila episode berhenti semata-mata akibat batas waktu maksimum (*truncated*), nilai potensial akhir tetap dipertahankan karena lintasan berkendara sejatinya masih berlanjut (Kwiatkowski et al., 2025).
2. **Pemisahan PBRS statis dari variasi lanjutan lainnya.** Penelitian ini memfokuskan pengujian pada PBRS statis kanonik dengan fungsi potensial yang bergantung murni pada keadaan saat ini, berbeda dari varian dinamis yang menyertakan perubahan potensial terhadap waktu (Devlin & Kudenko, 2012), *shaping* berbasis *bootstrapping* nilai (Adamczyk et al., 2025), potensial hasil meta-pembelajaran atau metrik bisimulasi (Zou et al., 2019; Wang et al., 2023), integrasi motivasi intrinsik (Forbes et al., 2024a, 2024b), maupun potensial hierarkis berprioritas (Berducci et al., 2025).
3. **Interaksi dengan prediksi awal jaringan dan anggaran terbatas.** Wiewiora (2003) menunjukkan bahwa pada pembelajaran berbasis tabel, PBRS setara secara aljabar dengan memberi inisialisasi nilai awal setinggi nilai potensial pada setiap keadaan. Mengembangkan temuan tersebut ke DQN, Müller dan Kudenko (2025) membuktikan bahwa keluaran awal jaringan saraf yang tidak bernilai nol berinteraksi langsung dengan skala serta arah fungsi potensial dan *reward* langkah dasar, yang berpotensi membantu ataupun justru menghambat eksplorasi pada anggaran pelatihan terbatas. Temuan Gupta et al. (2023) serta Behboudian et al. (2022) juga menegaskan bahwa perancangan fungsi potensial heuristik tetap dapat menghasilkan degradasi empiris pada anggaran pelatihan berhingga walaupun jaminan asimtotiknya terpenuhi.

#### 2.2.8 Hyperparameter Optimization dan Kerangka Optuna

Kinerja serta peringkat relatif algoritma DRL sangat bergantung pada nilai *hyperparameter* seperti *learning rate*, faktor diskonto, kapasitas jaringan saraf, ukuran penyangga memori atau panjang *rollout*, jadwal penurunan eksplorasi, serta bobot komponen kerugian (Henderson et al., 2018; Andrychowicz et al., 2021; Becktepe et al., 2026). Penalaan manual berbasis coba-coba sulit diulang oleh peneliti lain karena batas anggarannya tidak tercatat eksplisit serta rentan bias apabila peneliti lebih terbiasa menyetel satu algoritma tertentu dibandingkan algoritma pembandingnya (Eimer et al., 2023; Chen et al., 2024). Penggabungan parameter fungsi *reward* dan parameter algoritma ke dalam satu proses optimasi Bayesian sekaligus, sebagaimana diamati Özkaya dan Gauger (2026), memperlihatkan ketergantungan kuat di antara keduanya, sehingga pada studi ini koefisien potensial PBRS dibekukan di luar ruang pencarian HPO agar efek PBRS tetap terukur terpisah.

Optuna (Akiba et al., 2019) mengelola kampanye *hyperparameter optimization* (HPO) melalui struktur empat komponen, yakni pengelola eksperimen (*Study*), evaluasi satuan kandidat (*Trial*) dengan definisi ruang pencarian bersyarat secara dinamis, fungsi objektif (*Objective Function*) yang menilai kualitas kandidat menggunakan metrik evaluasi tanpa *shaping*, serta algoritma pencuplikan Bayesian *Tree-structured Parzen Estimator* (TPE) yang dipadukan dengan pemangkasan uji coba lambat berjeda pemanasan (*MedianPruner*) (Falkner et al., 2018). Untuk menjaga syarat invariansi kebijakan Ng et al. (1999) pada setiap kandidat yang diuji Optuna di kondisi PBRS, nilai faktor diskonto yang dicuplik untuk agen wajib diselaraskan langsung menjadi faktor diskonto pembentuk *shaping* sebelum pelatihan kandidat dijalankan, sementara dominasi faktor diskonto terhadap keragaman skor PPO (Ito et al., 2026) menjadikan parameter tersebut bagian krusial dalam perbandingan *Fixed* terhadap Optuna.

#### 2.2.9 Lingkungan Simulasi Berkendara Jalan Tol (HighwayEnv)

HighwayEnv (Leurent, 2018; versi terpasang 1.12.1) menyediakan simulasi pengambilan keputusan berkendara multi-lajur di atas standar Gymnasium (Kwiatkowski et al., 2025). Kendaraan utama (*ego*) bergerak di antara arus kendaraan sekitar yang perilakunya dimodelkan menggunakan model pengikut-kendaraan IDM dan model pemilihan lajur MOBIL (Bécsi et al., 2018; Leurent, 2018; Liu, 2026). Spesifikasi lingkungan HighwayEnv versi 1.12.1 bagi kedua kandidat varian jalan tol (`highway-v0` dan `highway-fast-v0`) mencakup lima komponen berikut:

1. **Ruang observasi (`Kinematics`).** Agen menerima matriks bernilai kontinu berisi informasi kendaraan utama pada baris pertama dan hingga empat kendaraan terdekat yang terlihat di depan maupun di samping pada empat baris berikutnya, mencakup penanda keberadaan, posisi relatif arah maju dan menyamping, serta kecepatan relatif pada kedua sumbu yang dinormalisasi dan dibatasi nilainya agar seragam.
2. **Ruang aksi (`DiscreteMetaAction`).** Agen memilih satu dari lima perintah manuver taktis diskret pada setiap langkah keputusan, yakni pindah ke lajur kiri, mempertahankan kondisi saat ini, pindah ke lajur kanan, mempercepat laju, atau memperlambat laju.
3. **Fungsi imbalan asli.** Fungsi *reward* bawaan menjumlahkan komponen kecepatan maju kendaraan dalam rentang kecepatan sasaran, komponen penghargaan berada di lajur kanan, dan penalti besar apabila terjadi tabrakan dengan bobot bawaan lingkungan, kemudian menormalkan total nilainya ke rentang nol hingga satu serta mengalikan hasilnya dengan penanda apakah kendaraan masih berada di atas badan jalan. Pemberian bonus khusus perpindahan lajur tidak aktif pada konfigurasi bawaan lingkungan.
4. **Terminasi terhadap pemotongan waktu.** Simulasi menandai terminasi sejati ketika kendaraan mengalami tabrakan atau keluar dari badan jalan, sedangkan pemotongan batas waktu terjadi ketika durasi simulasi episode mencapai batas maksimum tanpa mengalami kegagalan tersebut.
5. **Perbedaan dua kandidat varian.** Varian `highway-v0` dan `highway-fast-v0` memiliki dua puluh empat kunci konfigurasi yang sama persis dan berbeda tepat pada lima parameter: frekuensi simulasi fisika (15 Hz terhadap 5 Hz), jumlah lajur jalan tol (4 lajur terhadap 3 lajur), jumlah kendaraan lalu lintas (50 kendaraan terhadap 20 kendaraan), batas durasi episode (40 detik terhadap 30 detik), serta jarak awal antar-kendaraan saat mulai (skala 2 terhadap 1,5). Karena kelima perbedaan tersebut memengaruhi kepadatan arus kendaraan dan batas atas akumulasi *reward* episode, studi pendahuluan membandingkan keduanya lebih dahulu guna memilih dan mengunci satu varian saja bagi seluruh eksperimen utama, dengan kesimpulan yang tetap terbatas pada simulasi kinematika dua dimensi (Berta et al., 2024; Czechowski et al., 2025; Dulac-Arnold et al., 2021).

#### 2.2.10 Evaluasi Kinerja, Efisiensi Sampel, Stabilitas, dan Inferensi Statistik

Evaluasi kinerja akhir dijalankan dalam mode deterministik pada lingkungan tanpa *shaping* agar perbandingan murni mengukur keberhasilan agen menuntaskan tugas berkendara asli, bukan sekadar mengejar nilai *shaping* tambahan (Leike et al., 2017). Penilaian hasil mencakup lima kelompok ukuran berikut (Agarwal et al., 2021; Setiawan et al., 2024; Liu, 2026):

1. **Kinerja berkendara.** Akumulasi *reward* episode tanpa *shaping* beserta kecepatan rata-rata tertimbang jumlah langkah, sehingga episode singkat yang berakhir akibat tabrakan dini tidak menutupi kegagalan keselamatan sebagai laju kecepatan tinggi.
2. **Keselamatan.** Tiga rasio luaran yang saling melengkapi dan berjumlah tepat satu secara keseluruhan, meliputi tingkat tabrakan (*collision rate*), tingkat keluar jalur jalan (*offroad rate*), dan tingkat keberhasilan bebas tabrakan hingga akhir durasi episode (*success rate*), dilengkapi rata-rata durasi langkah bertahan.
3. **Efisiensi sampel.** Perkembangan kurva belajar di titik evaluasi berkala sepanjang pelatihan, luas area di bawah kurva pembelajaran yang dinormalisasi terhadap total langkah, serta jumlah langkah pelatihan yang dibutuhkan untuk pertama kali melampaui ambang kinerja dan batas tabrakan yang ditentukan (*timesteps-to-threshold*), dengan mencatat secara jujur apabila suatu *seed* gagal mencapai ambang tersebut.
4. **Stabilitas dan ketidakpastian.** Penyajian seluruh data per *random seed* secara utuh, dilengkapi rerata, simpangan baku, median, *interquartile range* (IQR), *Interquartile Mean* (IQM) yang memangkas seperempat nilai teratas serta terbawah guna meredam pencemaran nilai ekstrem, dan interval kepercayaan 95% berbasis *bootstrap* non-parametrik atas satuan *seed* independen (Agarwal et al., 2021).
5. **Inferensi statistik dan biaya komputasi.** Pengujian kontras terencana melalui uji permutasi dua sisi yang didampingi pengecekan uji parametrik Welch dan uji non-parametrik Mann-Whitney dengan kendali kesalahan majemuk *Holm-Bonferroni* (Colas et al., 2018; Mathieu et al., 2024), pengukuran besaran efek Hedges' *g* serta *Cliff's delta*, analisis faktorial tiga arah sekunder berbasis peringkat selaras (*Aligned Rank Transform* ANOVA) apabila asumsi sebaran normal atau kesamaan ragam tidak terpenuhi, serta pencatatan waktu eksekusi pelatihan dan optimasi Optuna. Karena eksperimen berlapis memiliki jumlah *seed* berskala sedang, daya uji statistik paling peka terhadap perbedaan efek besar sehingga efek berukuran kecil atau tidak bermakna secara statistik akan dilaporkan secara apa adanya sebagai temuan yang belum konklusif (Colas et al., 2018).

#### 2.2.11 Penelitian Terkait, Kesenjangan Penelitian, dan Hipotesis Kerja

Berbagai penelitian terdahulu telah membahas bagian-bagian penyusun topik ini secara terpisah, baik dari sisi perbandingan algoritma DRL, perancangan *reward* berkendara, teori maupun praktik PBRS, maupun metodologi optimasi *hyperparameter*. Dari sisi perbandingan algoritma, de la Fuente dan Vidal Guerra (2024) menguji DQN, PPO, dan A2C berbasis `stable-baselines3` pada permainan Atari tanpa melibatkan PBRS ataupun optimasi *hyperparameter*. Pada lingkungan berkendara `highway-env`, Ghasemi (2025) membandingkan DQN, PPO, dan A2C menggunakan satu setelan manual (*learning rate* 0,0005 dan faktor diskonto 0,9) dan mencatat tingkat tabrakan lebih rendah pada PPO, sedangkan Liu (2026) membandingkan beberapa algoritma pada jalan tol empat lajur tanpa PBRS maupun optimasi Optuna yang setara, dan Setiawan et al. (2024) menguji DQN pada tiga mode berkendara tanpa membandingkan PPO maupun interval ketidakpastian antar-*seed*.

Dari sisi perancangan *reward* berkendara dan *reward shaping*, Ye et al. (2026) memperlihatkan betapa pekanya perilaku agen jalan tol terhadap bobot *reward* aditif risiko pada varian PPO tanpa membandingkan DQN ataupun PBRS kanonik, sedangkan Jaeger et al. (2025) menemukan keruntuhan pelatihan PPO ketika bobot *reward* majemuk bertemu ukuran *minibatch* besar. Di sisi teori dan aplikasi PBRS, Ng et al. (1999) serta Grześ (2017) membuktikan syarat invariansi kebijakan beserta syarat potensial terminal bernilai nol, sementara De Moor et al. (2022) menstabilkan DQN lewat *shaping* heuristik pada masalah inventori dengan memilih *seed* terbaik dari lima puluh percobaan. Pada simulasi berkendara, Lv et al. (2022) memadukan PBRS dinamis dan aturan keselamatan pada algoritma DDPG tetapi mencatat ketiadaan optimasi *hyperparameter* sistematis, sedangkan Choi dan Kim (2025) mengusulkan potensi keselamatan prediktif di simulator CARLA pada SAC tanpa membandingkan DQN, PPO, maupun Optuna. Sementara itu, Müller dan Kudenko (2025), Gupta et al. (2023), serta Park et al. (2025) membuktikan secara teoretis dan empiris pada domain kontrol umum bahwa dampak PBRS dipengaruhi oleh prediksi awal jaringan nilai, keterbatasan anggaran pelatihan, dan perbedaan karakteristik pembaruan berbasis nilai terhadap berbasis kebijakan, sejalan dengan temuan Eimer et al. (2023), Ito et al. (2026), Becktepe et al. (2026), dan Özkaya dan Gauger (2026) yang menyoroti pentingnya pemisahan *seed* pada Optuna serta keterkaitan parameter algoritma terhadap konfigurasi *reward shaping*.

Sintesis pustaka tersebut menunjukkan adanya dua celah mekanistik yang belum terisolasi secara bersamaan dalam satu eksperimen terkendali pada simulasi jalan tol `highway-env`: (1) belum terukurnya perbedaan respons PBRS antara pembaruan nilai *off-policy* satu langkah pada DQN terhadap estimasi keunggulan ternormalisasi *on-policy* pada PPO di atas skenario pengambilan keputusan lajur dan kecepatan jalan tol, dan (2) belum terujinya apakah penyetelan satu konfigurasi *hyperparameter* manual tetap menghasilkan kesimpulan peringkat algoritma atau manfaat PBRS yang berbeda apabila dibandingkan dengan optimasi independen Optuna beranggaran setara di bawah pemisahan *seed* penalaan dan *seed* uji.

Karena mekanisme dari literatur memperlihatkan bahwa PBRS maupun strategi HPO berpotensi memberikan efek positif, netral, ataupun negatif pada anggaran pelatihan terbatas, penelitian ini mengajukan empat hipotesis kerja dua arah untuk diuji secara empiris pada Bab IV:

1. **Hipotesis 1 (Efek Utama PBRS).** Agen yang dilatih dengan tambahan PBRS kanonik menghasilkan perbedaan kinerja yang terukur dibandingkan agen yang dilatih memakai *reward* asli saja pada sekurang-kurangnya satu ukuran utama evaluasi (*return* evaluasi tanpa *shaping*, tingkat tabrakan, kecepatan rata-rata, atau efisiensi sampel).
2. **Hipotesis 2 (Efek Utama Strategi HPO).** Agen yang dikonfigurasi melalui optimasi Optuna independen menghasilkan perbedaan kinerja evaluasi tanpa *shaping*, keselamatan berkendara, atau stabilitas antar-*seed* dibandingkan konfigurasi tetap manual, disertai kebutuhan waktu komputasi total yang lebih tinggi akibat proses pencarian kandidat.
3. **Hipotesis 3 (Interaksi Kondisi Imbalan dan Penalaan).** Besaran maupun arah selisih kinerja antara pelatihan dengan PBRS dan pelatihan dengan *reward* asli bergantung pada strategi pemilihan *hyperparameter* (Kondisi *Reward* X Strategi *Hyperparameter*, yakni konfigurasi tetap manual terhadap Optuna) yang menyertainya.
4. **Hipotesis 4 (Moderasi Algoritma DQN terhadap PPO).** Pengaruh utama PBRS, pengaruh strategi *hyperparameter*, serta interaksi dua arah keduanya memiliki arah atau besaran yang berbeda antara algoritma berbasis nilai *off-policy* DQN dan algoritma *actor-critic on-policy* PPO.

### 2.3 Perangkat Lunak yang Digunakan

Seluruh perangkat lunak inti yang digunakan dalam implementasi penelitian telah diinventarisasi dan dikunci versinya pada berkas spesifikasi lingkungan Python 3.12.16 di repositori proyek.

#### 2.3.1 Python

Python versi 3.12.16 digunakan sebagai bahasa pemrograman utama untuk menyatukan pembacaan konfigurasi eksperimen, pemrosesan lingkungan dan PBRS, eksekusi pelatihan, pencatatan log serta metadata eksperimen, evaluasi deterministik tanpa *shaping*, dan analisis statistik. Ekosistem pustaka komputasi pendukung yang terpasang meliputi `PyTorch` 2.15.0, `NumPy` 2.5.4, `Pandas` 3.1.1, `SciPy` 1.18.1, `Matplotlib` 3.11.2, `PyYAML` 6.0.4, dan `pytest` 9.2.0.

#### 2.3.2 Gymnasium

Gymnasium versi 1.4.0 (Kwiatkowski et al., 2025) berfungsi sebagai antarmuka standar komunikasi antara agen dan lingkungan simulasi melalui metode `reset()` dan `step()`, pendefinisian ruang observasi kontinu serta ruang aksi diskret, dan pembedaan resmi status terminasi sejati (`terminated`) terhadap pemotongan batas durasi (`truncated`) yang menjaga kebenaran penerapan PBRS episodik.

#### 2.3.3 HighwayEnv

HighwayEnv versi 1.12.1 (Leurent, 2018; Bécsi et al., 2018) menyediakan simulator lalu lintas jalan tol multi-lajur dengan perilaku kendaraan sekitar berbasis IDM/MOBIL, observasi kinematika lima kendaraan terdekat, lima pilihan aksi taktis diskret, serta fungsi *reward* asli yang dipertahankan utuh selama pelatihan maupun evaluasi akhir.

#### 2.3.4 Stable-Baselines3

Stable-Baselines3 versi 2.9.2 (Raffin et al., 2021) menyediakan implementasi baku DQN dan PPO berbasis PyTorch beserta utilitas penyimpanan model, status pengoptimal, dan penyangga pengalaman sehingga perbandingan kedua algoritma berjalan di atas satu kerangka seragam tanpa pengkodean ulang komponen jaringan maupun algoritma inti.

#### 2.3.5 Optuna

Optuna versi 5.1.0 (Akiba et al., 2019) digunakan sebagai kerangka optimasi *hyperparameter* untuk mengelola jalannya studi optimasi, pencuplikan kandidat Bayesian *TPESampler*, penghentian dini *MedianPruner*, serta penyimpanan metadata setiap uji coba pada empat kombinasi eksperimen yang memakai HPO.

## BAB III PERANCANGAN PERANGKAT LUNAK

[TBD: Bab III disusun secara lengkap setelah studi pendahuluan pada komputer utama membekukan varian lingkungan terpilih, konfigurasi tetap manual untuk DQN dan PPO, parameter akhir fungsi potensial PBRS, ruang pencarian serta anggaran Optuna, jumlah *random seed*, anggaran langkah pelatihan, dan ambang efisiensi sampel. Penamaan serta susunan rinci subbab mengikuti konfirmasi pembimbing terhadap pedoman penulisan Tugas Akhir.]

### 3.1 Perancangan Arsitektur Eksperimen dan Perangkat Lunak

[TBD: Mencakup arsitektur modular kode eksperimen, matriks faktorial penuh delapan kombinasi perlakuan, konfigurasi lingkungan simulasi terpilih, serta rancangan implementasi komponen PBRS.]

### 3.2 Perancangan Eksperimen dan Analisis Statistik

[TBD: Mencakup penetapan variabel penelitian, skenario pelatihan, anggaran interaksi, pemisahan *random seed* penalaan dan pengujian, skenario evaluasi deterministik tanpa *shaping*, metrik penilaian, serta prosedur uji statistik terencana.]

## BAB IV IMPLEMENTASI DAN PENGUJIAN

[TBD: Bab IV diisi setelah studi pendahuluan dan seluruh eksekusi delapan kombinasi eksperimen utama selesai dijalankan serta dianalisis.]

## BAB V KESIMPULAN DAN SARAN

### 5.1 Kesimpulan

[TBD: Diisi setelah hasil pengujian Bab IV menjawab seluruh rumusan masalah dan menguji hipotesis kerja penelitian.]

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

Bécsi, T., Aradi, S., Fehér, Á., Szalay, J., & Gáspár, P. (2018). Highway environment model for reinforcement learning. *IFAC-PapersOnLine*, *51*(22), 429-434. https://doi.org/10.1016/j.ifacol.2018.11.596

Becktepe, J., Dierkes, J., Benjamins, C., Mohan, A., Salinas, D., Rajan, R., Hutter, F., Hoos, H. H., Lindauer, M., & Eimer, T. (2026). ARLBench: Flexible and efficient benchmarking for hyperparameter optimization in reinforcement learning. *Journal of Data-centric Machine Learning Research (DMLR)* (arXiv:2409.18827v2).

Behboudian, P., Satsangi, Y., Taylor, M. E., Harutyunyan, A., & Bowling, M. (2022). Policy invariant explicit shaping: An efficient alternative to reward shaping. *Neural Computing and Applications*, *34*, 1673-1686. https://doi.org/10.1007/s00521-021-06259-1

Berducci, L., Aguilar, E. A., Ničković, D., & Grosu, R. (2025). HPRS: Hierarchical potential-based reward shaping from task specifications. *Frontiers in Robotics and AI*, *11*, 1444188. https://doi.org/10.3389/frobt.2024.1444188

Berta, R., Lazzaroni, L., Capello, A., Cossu, M., Forneris, L., Pighetti, A., & Bellotti, F. (2024). Development of deep-learning-based autonomous agents for low-speed maneuvering in Unity. *Journal of Intelligent and Connected Vehicles*, *7*(3), 229-244. https://doi.org/10.26599/JICV.2023.9210039

Bouthillier, X., Delaunay, P., Bronzi, M., Trofimov, A., Nichyporuk, B., Szeto, J., Sepah, N., Raff, E., Madan, K., Voleti, V., Kahou, S. E., Michalski, V., Serdyuk, D., Arbel, T., Pal, C., Varoquaux, G., & Vincent, P. (2021). Accounting for variance in machine learning benchmarks. *arXiv preprint arXiv:2103.03098v1*. https://arxiv.org/abs/2103.03098

Chen, Y., Ji, C., Cai, Y., Yan, T., & Su, B. (2024). Deep reinforcement learning in autonomous car path planning and control: A survey. *arXiv preprint arXiv:2404.00340v1*. https://arxiv.org/abs/2404.00340

Choi, J., & Kim, S. (2025). Predictive risk-aware reinforcement learning for autonomous vehicles using safety potential. *Electronics*, *14*(22), 4446. https://doi.org/10.3390/electronics14224446

Colas, C., Sigaud, O., & Oudeyer, P.-Y. (2018). How many random seeds? Statistical power analysis in deep reinforcement learning experiments. *arXiv preprint arXiv:1806.08295v2*. https://arxiv.org/abs/1806.08295

Czechowski, P., Kawa, B., Sakhai, M., & Wielgosz, M. (2025). Deep reinforcement and IL for autonomous driving: A review in the CARLA simulation environment. *Applied Sciences*, *15*(16), 8972. https://doi.org/10.3390/app15168972

de la Fuente, N., & Vidal Guerra, D. A. (2024). A comparative study of deep reinforcement learning models: DQN vs PPO vs A2C. *arXiv preprint arXiv:2407.14151v1*. https://arxiv.org/abs/2407.14151

De Moor, B. J., Gijsbrechts, J., & Boute, R. N. (2022). Reward shaping to improve the performance of deep reinforcement learning in perishable inventory management? *European Journal of Operational Research*.

Devlin, S. M., & Kudenko, D. (2012). Dynamic potential-based reward shaping. In *Proceedings of the 11th International Conference on Autonomous Agents and Multiagent Systems (AAMAS 2012)* (pp. 433-440). IFAAMAS.

Dulac-Arnold, G., Levine, N., Mankowitz, D. J., Li, J., Paduraru, C., Gowal, S., & Hester, T. (2021). Challenges of real-world reinforcement learning: Definitions, benchmarks and analysis. *Machine Learning*, *110*(9), 2419-2468. https://doi.org/10.1007/s10994-021-05961-4

Eimer, T., Lindauer, M., & Raileanu, R. (2023). Hyperparameters in reinforcement learning and how to tune them. *arXiv preprint arXiv:2306.01324v1*. https://arxiv.org/abs/2306.01324

Falkner, S., Klein, A., & Hutter, F. (2018). BOHB: Robust and efficient hyperparameter optimization at scale. In *Proceedings of the 35th International Conference on Machine Learning (ICML 2018)*, *PMLR 80*, 1437-1446.

Forbes, G. C., Gupta, N., Villalobos-Arias, L., Potts, C. M., Jhala, A., & Roberts, D. L. (2024a). Potential-based reward shaping for intrinsic motivation. In N. Alechina, V. Dignum, M. Dastani, & J. S. Sichman (Eds.), *Proceedings of the 23rd International Conference on Autonomous Agents and Multiagent Systems (AAMAS 2024)*. https://arxiv.org/abs/2402.07411

Forbes, G. C., Villalobos-Arias, L., Wang, J., Jhala, A., & Roberts, D. L. (2024b). Potential-based intrinsic motivation: Preserving optimality with complex, non-Markovian shaping rewards. *arXiv preprint arXiv:2410.12197v1*. https://arxiv.org/abs/2410.12197

Ghasemi, M. (2025). *Reinforcement learning for scheduling and routing: Electric vehicles charging and patrol scheduling* [Master's thesis, Wilfrid Laurier University]. Scholars Commons @ Laurier. https://scholars.wlu.ca/etd/2764

Grześ, M. (2017). Reward shaping in episodic reinforcement learning. In *Proceedings of the 16th International Conference on Autonomous Agents and Multiagent Systems (AAMAS 2017)* (pp. 565-573). ACM.

Gupta, D., Chandak, Y., Thomas, P. S., Jordan, S. M., & da Silva, B. C. (2023). Behavior alignment via reward function optimization. *arXiv preprint arXiv:2310.19007v2*. https://arxiv.org/abs/2310.19007

Henderson, P., Islam, R., Bachman, P., Pineau, J., Precup, D., & Meger, D. (2018). Deep reinforcement learning that matters. *Proceedings of the Thirty-Second AAAI Conference on Artificial Intelligence (AAAI-18)*.

Huang, S., Kanervisto, A., Raffin, A., Wang, W., Ontañón, S., & Dossa, R. F. J. (2022). A2C is a special case of PPO. *arXiv preprint arXiv:2205.09123v1*. https://arxiv.org/abs/2205.09123

Huang, S., Gallouédec, Q., Felten, F., Raffin, A., Dossa, R. F. J., Zhao, Y., Sullivan, R., Makoviychuk, V., Makoviichuk, D., Danesh, M. H., Roumégous, C., Weng, J., Chen, C., Rahman, M. M., Araújo, J. G. M., Quan, G., Tan, D., Klein, T., Charakorn, R., ... Yi, B. (2024). Open RL benchmark: Comprehensive tracked experiments for reinforcement learning. *arXiv preprint arXiv:2402.03046v1*. https://arxiv.org/abs/2402.03046

Ibrahim, S., Mostafa, M., Jnadi, A., Salloum, H., & Osinenko, P. (2024). Comprehensive overview of reward engineering and shaping in advancing reinforcement learning applications. *IEEE Access*, *12*. https://doi.org/10.1109/ACCESS.2024.3504735

Ito, K., Muff, J., & Eiben, A. E. (2026). Reinforcement learning for drone control: Lessons from hyperparameter optimization.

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

Mnih, V., Kavukcuoglu, K., Silver, D., Graves, A., Antonoglou, I., Wierstra, D., & Riedmiller, M. (2013). Playing Atari with deep reinforcement learning. *arXiv preprint arXiv:1312.5602v1*. https://arxiv.org/abs/1312.5602

Mnih, V., Kavukcuoglu, K., Silver, D., Rusu, A. A., Veness, J., Bellemare, M. G., Graves, A., Riedmiller, M., Fidjeland, A. K., Ostrovski, G., Petersen, S., Beattie, C., Sadik, A., Antonoglou, I., King, H., Kumaran, D., Wierstra, D., Legg, S., & Hassabis, D. (2015). Human-level control through deep reinforcement learning. *Nature*, *518*(7540), 529-533. https://doi.org/10.1038/nature14236

Mnih, V., Badia, A. P., Mirza, M., Graves, A., Harley, T., Lillicrap, T. P., Silver, D., & Kavukcuoglu, K. (2016). Asynchronous methods for deep reinforcement learning. *arXiv preprint arXiv:1602.01783v2*. https://arxiv.org/abs/1602.01783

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
