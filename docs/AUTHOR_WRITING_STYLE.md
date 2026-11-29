# Author Writing Style Guide

**Document:** `AUTHOR_WRITING_STYLE.md`  
**Author:** Edgi Axel Limandibrata  
**Purpose:** Define the author's consistent writing voice, paper structure, explanation flow, terminology rules, and quality standards across academic papers, research reports, technical documentation, and business proposals.  
**Primary paper language:** Indonesian (with natural English technical terminology)  
**Corpus basis:** Patterns synthesized from the author's papers in this workspace (`BUSINESS PLANNING.md`, `KEL 2 - BUSINESS ANALYTICS.md`, `JURNAL CS ... VPN ...md`, `RPL ... Kantin Karang Setra ...md`, and `RPLL ... Keracunan MBG ...md`).

---

## 1. Core Writing Philosophy

Every paper must read as if written by one consistent, grounded author from abstract to conclusion.

The author's writing style is defined by six core traits:

- **Clear and direct:** Say what needs to be said without winding up or padding sentences.
- **Plain Indonesian, no heavy words:** Avoid pretentious academic diction when everyday formal Indonesian conveys the exact same meaning.
- **Natural English technical terms:** Keep established English technical vocabulary intact rather than forcing awkward Indonesian translations.
- **Logical, step-by-step flow:** Move smoothly from context to problem, method, concrete evidence, causal explanation, and bounded conclusion.
- **Evidence-driven and concrete:** Back explanations with specific numbers, parameters, observations, or literature rather than vague adjectives.
- **Honest and measured:** State limitations, edge cases, and assumptions openly. Never overclaim results.

**Core rule:** *Academic quality comes from accurate reasoning, concrete evidence, and clear structure—not from complicated vocabulary.*

---

## 2. Language & Technical Terminology Rules

### 2.1 Primary Language Policy

- **Main paper / report / thesis:** Indonesian for all narrative, explanations, arguments, transitions, and discussions.
- **Supporting / internal research docs (when applicable):** English (e.g., revision logs, style guides, audit notes) unless requested otherwise.
- **Code, filenames, parameters, and identifiers:** Always keep original form verbatim.

### 2.2 Don't Over-Translate Technical Terms

Keep established English technical terms in English when they are standard in the field, clearer, or more accurate than an Indonesian equivalent. Translate to Indonesian only when the Indonesian phrase is already natural and standard in context.

#### Domain Reference Table (Observed Across the Author's Papers)

| Domain | Keep in English (Preferred) | Translate Naturally When Appropriate | Avoid Forced / Awkward Translations |
|---|---|---|---|
| **Data / ML / Analytics** | *baseline*, *preprocessing*, *feature engineering*, *one-hot encoding*, *data leakage*, *overfitting*, *underprediction*, *overprediction*, *rolling one-step-ahead*, *tree ensemble*, *quartile*, *hyperparameter*, *training*, *testing*, *supervised* | pembersihan data, pembagian data, pelatihan, pengujian, kesalahan prediksi, rata-rata, nilai hilang | rekayasa fitur (when *feature engineering* fits better), pembelajaran penguatan, optimasi parameter hiper, bocoran data (alone without English cue), berlebih-sesuai |
| **Networking / Security** | *Quality of Service* (QoS), *throughput*, *packet loss*, *delay*, *jitter*, *latency*, *bandwidth*, *tunnel* / *tunneling*, *handshake*, *overhead*, *endpoint*, *pre-shared key*, *Man-in-the-Middle* (MitM), *Denial-of-Service* (DoS), *firewall*, *open-source*, *constrained hardware*, *DNS Leak*, *malware* | enkripsi, autentikasi, kerentanan, sertifikat digital, lalu lintas jaringan, keamanan | kehilangan paket, jabat tangan, terowongan sumber terbuka, perangkat keras terkendala (alone) |
| **Software Engineering / Systems** | *login*, *logout*, *username*, *password*, *database*, *dashboard*, *real-time*, *cloud*, *server*, *backup*, *uptime*, *downtime*, *e-wallet*, *scan*, *use case*, *one-to-many*, *many-to-one*, *one-to-one*, *prototype*, *quick design*, *developer*, *stakeholder*, *open-ended*, *human error*, *live tracking*, *alert* | antarmuka pengguna, kebutuhan fungsional, pengujian, laporan penjualan, pencatatan, pemantauan | masuk log, keluar log, basis data (fine, but *database* is also natural—pick one per document), waktu nyata, pemangku kepentingan (optional), kesalahan manusia (alone) |
| **Business / Operations** | *business-to-consumer* (B2C), *margin*, *stockout*, *cold chain*, *FIFO (First In, First Out)*, *Gap Analysis*, *quality control* (QC) | persediaan, biaya produksi, arus kas, saluran penjualan, pengemasan, bahan baku, pesan-antar | rantai dingin (fine if paired with *cold chain*), celah analisis, kendali mutu (fine if paired with QC) |

**Consistency rule:** Once you choose a term for a document (e.g., *pelatihan* vs. *training*, or *basis data* vs. *database*), use it consistently throughout that document.

### 2.3 The Parenthetical Bridge Pattern (Signature Technique)

When introducing a technical concept for the first time, the author frequently bridges Indonesian and English in parentheses so the reader understands immediately without losing technical accuracy:

- **Indonesian + (*English term*):**
  - `kebocoran data (*data leakage*)`
  - `kunci bersama (*pre-shared key*)`
  - `perangkat keras terbatas (*constrained hardware*)`
  - `ujung koneksi (*endpoint*)`
  - `prediksi satu langkah ke depan secara bergulir (*rolling one-step-ahead*)`
  - `rantai dingin (*cold chain*)`
  - `peringatan dini (*real-time alert*)`
  - `penjualan langsung kepada konsumen atau *business-to-consumer* (B2C)`
- **English + (Acronym):**
  - `*Quality of Service* (QoS)`
  - `*Mean Absolute Error* (MAE)`
  - `*Root Mean Squared Error* (RMSE)`
  - `*Cross-Industry Standard Process for Data Mining* (CRISP-DM)`

After introducing the term once, use the short form or acronym naturally—do not repeat the full expansion in every paragraph.

### 2.4 Formatting Conventions for English & Technical Tokens

1. **Italicize** English words and phrases embedded inside Indonesian prose:
   - `*baseline*`, `*preprocessing*`, `*throughput*`, `*packet loss*`, `*data leakage*`, `*login*`, `*database*`, `*real-time*`, `*open-source*`, `*underprediction*`.
2. **Do NOT italicize:**
   - **Acronyms / abbreviations:** VPN, QoS, MAE, RMSE, CRISP-DM, B2C, SOP, QRIS, OTP, GPS, API, CRUD, IoT, UML.
   - **Proper names / tools / platforms:** Python, Pandas, NumPy, Scikit-learn, Matplotlib, Google Scholar, Microsoft Excel, Windows 10, Raspberry Pi 2, WhatsApp, GoFood, GrabFood, ShopeeFood, Supabase, Dart.
   - **Code, column names, parameters, or config literals:** Use monospace/code formatting or exact literal casing consistently (`StockCode`, `Quantity`, `InvoiceDate`, `n_estimators=200`, `random_state=42`, `min_samples_leaf=2`, `rightid=%any`).
   - **Mathematical variables and formulas:** Standard math notation ($n$, $N$, $e$, $\alpha$, $r$).

---

## 3. Paper Flow & Section-by-Section Architecture

Across business plans, ML/analytics studies, literature reviews, and software engineering reports, the author's papers follow a clear, predictable logical arc.

### 3.1 Macro Paper Flow

```text
Title & Abstract / Executive Summary (Direct overview + key numbers + main takeaway + limit)
  └── 1. Introduction / Background (Real-world context -> "Namun," problem pivot -> Evidence -> Focus & scope)
        └── 2. Objectives & Scope / Problem Formulation (Numbered, concrete, testable)
              └── 3. Theory / Method / System Design (Framework -> Step-by-step sequence -> Justify each choice + caveat)
                    └── 4. Results & Discussion (Lead-in -> Table/Figure -> Numbers -> Why it happened -> Edge cases/nuance)
                          └── 5. Recommendations & Conclusion (Direct answer -> Key metrics -> Scope limits -> Practical next steps)
```

### 3.2 How Each Section Flows

#### A. Abstract / Executive Summary (`Abstrak` / `Ringkasan Eksekutif`)
Pack the full story into 1–3 tight, information-dense paragraphs:
1. **What & Why:** Domain context and objective in 1–2 sentences.
2. **Data & Method:** Exact dataset/scope, framework, and core setup (counts, dates, features, model/protocols).
3. **Key Results:** Main numbers comparing the proposed approach against alternatives or baselines.
4. **Nuance & Limitation:** Explicitly note where the approach is *not* superior or what remains outside scope.

*Real example pattern (`KEL 2 - BUSINESS ANALYTICS.md`):*
> Hasil menunjukkan bahwa *Random Forest* menghasilkan MAE sebesar 48,54 dan RMSE sebesar 133,74, lebih rendah dibandingkan *baseline* sebesar 56,27 dan 156,47, dengan penurunan kesalahan masing-masing 13,73% dan 14,53%. ... Namun, *baseline* masih unggul dalam MAE pada kelompok volume *Low*. ... Penelitian terbatas pada data penjualan yang tercatat dan belum mencakup permintaan yang tidak terpenuhi, ketersediaan stok, maupun dampak finansial bisnis.

#### B. Introduction & Background (`Pendahuluan` / `Latar Belakang`) — The 4-Step Problem Funnel
1. **Plain opening:** Start directly with what the subject/domain is and why it matters in practice. No dramatic clichés.
   - *Good:* `Makanan siap saji merupakan salah satu pilihan konsumen untuk memenuhi kebutuhan makan sehari-hari.`
   - *Good:* `Operasional kantin pada objek wisata kolam renang Karang Setra saat ini masih menggunakan metode manual dalam mengelola operasional kantin.`
   - *Good:* `Program Makan Bergizi Gratis (MBG) merupakan inisiatif pemerintah untuk meningkatkan asupan gizi masyarakat...`
2. **Problem pivot with `Namun,`:** Contrast the promise/context with the real operational or technical bottleneck.
   - *Good:* `Namun, usaha kuliner menghadapi tantangan berupa persaingan, perubahan harga bahan baku, biaya operasional...`
   - *Good:* `Namun, penggunaan VPN tetap bisa menimbulkan masalah keamanan yang penting terutama pada layanan VPN gratis...`
3. **Concrete proof of the problem:** Cite specific numbers, field findings, or literature (e.g., 54,19% of 227 free VPNs had dangerous permissions/malware; 541.909 transactions reduced to 1.147 active products; manual recording causes queues during peak holidays).
4. **Clear research focus & boundary:** State what this paper builds, tests, or compares—and what it intentionally leaves out.

#### C. Scope, Objectives & Problem Statements (`Tujuan`, `Batasan`, `Rumusan Masalah`)
- Keep items **numbered, concrete, and aligned 1-to-1** with the methodology and results.
- For `Batasan Penelitian` or structured lists, use the author's **short-label lead-in style**:
  - `1. Dataset. Penelitian menggunakan dataset ...`
  - `2. Target prediksi. Target berupa jumlah kuantitas positif ...`
  - `3. Evaluasi. Kinerja dinilai menggunakan MAE dan RMSE.`

#### D. Methodology & Process (`Metodologi` / `Operasional` / `Desain Sistem`)
- Introduce the high-level framework first (e.g., CRISP-DM, Prototype, Gap Analysis, Studi Literatur), then walk through each stage **in chronological order**.
- Use explicit ordinal signposting for multi-step procedures:
  - `Pertama, ... Kedua, ... Ketiga, ... Keempat, ... Terakhir, ...`
- For **every key methodological decision**, follow the author's **Action -> Reason -> Consequence** trio:
  1. *What was done* (e.g., removed partial first and last weeks).
  2. *Why it was done* (e.g., unequal durations make partial-week sales look artificially low).
  3. *Consequence / tradeoff* (e.g., period becomes 52 full weeks; excluded transactions are not modeled, but weekly comparisons become consistent).

#### E. Results & Discussion (`Hasil & Pembahasan`)
Never dump raw numbers or tables without interpretation. Follow this 4-move loop:
1. **Lead-in & visual anchor:** Introduce what the table or figure shows (`Tabel 3 menunjukkan...`, `Gambar 2 memperlihatkan...`).
2. **Highlight key numbers & comparisons:** State exact figures clearly (Model vs. Baseline, Protocol A vs. B vs. C, Ideal vs. Actual).
3. **Explain the mechanism (*why* it happened):** Connect numbers to technical or operational causes.
   - *VPN example:* IKEv2 gets higher *throughput* (22,0 Mb/s) because it needs only 4 *handshake* messages vs. IKEv1's 9 messages, reducing *overhead* and initiation time.
   - *ML example:* *Random Forest* underpredicts extreme spikes (max prediction 1.377,76 vs. test max 5.328) because tree-based models cannot extrapolate beyond the training target range (max 4.562).
   - *Food safety example:* Packing hot food traps steam -> condensation -> moisture accelerates bacterial growth -> spoilage before delivery.
4. **Add a caveat / boundary check:** Check for exceptions, segment differences, or alternative readings (`Namun, keunggulan ini tidak merata pada seluruh produk...`, `Total residual tidak menggantikan MAE atau RMSE karena kesalahan positif dan negatif dapat saling meniadakan.`).

#### F. Recommendations & Conclusion (`Rekomendasi` / `Kesimpulan` / `Penutup`)
- **Conclusion:** Directly answer the research questions with core numbers, restate what the findings do *and do not* prove, and close practically.
- **Recommendations:** Actionable, numbered items with a short imperative title + brief explanation grounded in actual findings (e.g., `1. Evaluasi pemilihan model berdasarkan karakteristik produk.`, `2. Lengkapi data sebelum menerapkan prediksi untuk keputusan bisnis.`).
- **Risk Analysis (for proposals/systems):** Follow the clean 3-part block from `BUSINESS PLANNING.md`:
  - `Risiko:` what could go wrong.
  - `Dampak:` concrete operational/financial effect.
  - `Mitigasi:` numbered practical actions.

---

## 4. Explanation Style & Flow

### 4.1 How to Explain Technical Concepts

When introducing any method, algorithm, metric, protocol, or workflow, explain it in **plain cause-and-effect prose** covering three essentials:

1. **What it is** (1 direct sentence).
2. **How it works** (only the mechanism needed for this paper—not a textbook chapter).
3. **Why it is used here** (connect directly to the problem, data, or goal).

*Good example (from `KEL 2 - BUSINESS ANALYTICS.md`):*
> MAE digunakan untuk mengukur rata-rata selisih absolut antara nilai aktual dan prediksi sehingga menunjukkan besarnya kesalahan prediksi secara umum. Sementara itu, RMSE digunakan untuk mengukur akar dari rata-rata kuadrat kesalahan sehingga memberikan penalti lebih besar terhadap kesalahan berukuran besar. Kedua metrik dinyatakan dalam satuan yang sama dengan target yaitu unit kuantitas penjualan.

*Good example (from `JURNAL CS`):*
> IKEv2 memiliki *throughput* tertinggi sebesar 22,0 Mb/s karena IKEv2 hanya membutuhkan 4 pesan untuk membangun *tunnel* IPSec dibandingkan IKEv1 yang dipakai pada L2TP yang membutuhkan 9 pesan. Proses *handshake* yang lebih cepat ini mengurangi *overhead* dan waktu inisiasi koneksi sehingga memungkinkan transfer data yang lebih efisien.

Notice why both work: zero heavy words, exact technical terms kept in English, and immediate "so what?" explanation.

### 4.2 Sentence Construction Rules

1. **One main idea per sentence.** Aim for 12–25 words per sentence. If a sentence piles up multiple clauses joined by `yang`, `serta`, `dimana`, and `sehingga`, split it into two crisp sentences.
2. **Direct subject-first openings:**
   - `[Subjek/Model/Sistem] merupakan ...`
   - `Penelitian ini berfokus pada ...`
   - `Pengujian dilakukan menggunakan ...`
   - `Hasil tersebut menunjukkan bahwa ...`
3. **Active, clear phrasing over nominalized clutter:**
   - *Prefer:* `Data transaksi yang telah dibersihkan diagregasikan berdasarkan *StockCode* dan periode mingguan.`
   - *Avoid:* `Dilakukannya proses pengagregasian atas data transaksi yang telah mengalami tahap pembersihan berdasarkan identitas *StockCode* serta pengelompokan temporal mingguan.`
4. **Use prose for reasoning; use lists/tables for enumeration.**
   - Don't bury 6 criteria or 5 metrics inside one giant paragraph if a short list or table makes them scannable.
   - Conversely, don't replace analytical discussion with bare bullet points—always explain what a list or table means in prose.

### 4.3 Natural Paragraph Transitions

Use simple, natural Indonesian connectors only when they genuinely link ideas:

- **Sequence:** `Pertama, ... Kedua, ... Ketiga, ...`, `Selanjutnya, ...`, `Kemudian, ...`, `Setelah ..., ...`
- **Addition:** `Selain itu, ...`, `Sementara itu, ...`
- **Contrast / Qualification:** `Namun, ...`, `Meskipun demikian, ...`, `Sebaliknya, ...`, `Sedangkan ...`
- **Cause / Inference:** `Oleh karena itu, ...`, `Dengan demikian, ...`, `Akibatnya, ...`, `Konsekuensinya, ...`, `Berdasarkan hasil tersebut, ...`, `Hal ini menunjukkan bahwa ...`
- **Clarification / Example:** `Artinya, ...`, `Sebagai ilustrasi, ...`, `Sebagai pembanding, ...`

**Rule:** Never start consecutive paragraphs with the same transition phrase (e.g., repeating `Selain itu,` or `Berdasarkan uraian tersebut,` three times in a row). Often, a direct subject opening needs no transition word at all.

---

## 5. Vocabulary: No Heavy Words, No AI Slop

### 5.1 Plain Alternatives to Heavy / Pretentious Words

| Avoid (Heavy / Artificial) | Prefer (Author's Natural Voice) |
|---|---|
| Paradigma | Pendekatan / cara kerja |
| Mengejawantahkan / mengaktualisasikan | Menerapkan / menjalankan |
| Mengelaborasi secara komprehensif | Menjelaskan / membahas |
| Manifestasi | Bentuk / hasil |
| Fundamentalitas / esensialitas | Hal mendasar / bagian utama |
| Merepresentasikan suatu urgensi yang signifikan | Menunjukkan bahwa hal ini penting |
| Signifikansi strategis yang krusial | Penting / berdampak besar |
| Optimalisasi holistik dan terintegrasi | Perbaikan / pengelolaan yang teratur |
| Pembuktian empiris yang terkendali dan terverifikasi secara metodologis | Pengujian melalui eksperimen dengan prosedur yang jelas |
| Dalam lanskap perkembangan teknologi yang semakin pesat... | *(Delete entirely; start directly with the topic)* |
| Sebagai suatu manifestasi dari dinamika... | *(Delete entirely; state the cause directly)* |
| Hal ini menjadi landasan fundamental dalam kerangka... | `Hal ini menjadi dasar untuk...` |

### 5.2 Direct Before/After Examples (Author Style vs. Overwritten AI Style)

#### Example 1: Explaining Method Choice
- **Author style (Prefer):**
  > Penelitian ini menggunakan *Random Forest Regression* karena metode ini menggabungkan hasil prediksi dari sejumlah pohon keputusan dan mampu mempelajari hubungan non-linier tanpa memerlukan standardisasi fitur numerik. Sebagai pembanding, digunakan *baseline* yang memprediksi penjualan minggu berikutnya berdasarkan penjualan aktual minggu sebelumnya.
- **Overwritten / Heavy (Avoid):**
  > Dalam kerangka metodologis penelitian ini, diimplementasikan suatu paradigma pemodelan prediktif berbasis ansambel pohon keputusan guna mengejawantahkan kapabilitas eksplorasi relasi non-linier secara holistik, yang selanjutnya dikomparasikan dengan suatu mekanisme rujukan fundamental.

#### Example 2: Reporting Results & Caveats
- **Author style (Prefer):**
  > Berdasarkan hasil pengujian, IKEv2/IPSec memiliki *throughput* tertinggi sebesar 22,0 Mb/s dan *delay* terendah sebesar 0,351 ms. Namun, pada perangkat keras terbatas (*constrained hardware*) seperti Raspberry Pi 2, keunggulan *throughput* IKEv2/IPSec tidak sebesar pada *workstation* Windows 10 karena fitur enkripsi modernnya membutuhkan daya komputasi lebih tinggi.
- **Overwritten / Exaggerated (Avoid):**
  > Hasil evaluasi komparatif secara meyakinkan membuktikan superioritas revolusioner protokol IKEv2/IPSec dalam mentransformasi lanskap efisiensi transmisi jaringan modern di berbagai skenario implementasi.

#### Example 3: Stating Business / Practical Scope
- **Author style (Prefer):**
  > Estimasi modal awal dan proyeksi keuangan dalam proposal ini masih memerlukan validasi. Sebelum usaha dijalankan atau diperluas, diperlukan pencatatan biaya per menu, pengamatan pesaing, pengukuran permintaan, dan pengujian harga jual.
- **Overwritten / Promotional (Avoid):**
  > Proyeksi finansial yang komprehensif ini menjadi jaminan nyata atas prospek profitabilitas luar biasa yang akan mendorong pertumbuhan bisnis secara eksponensial.

---

## 6. Academic Tone & Epistemic Honesty

Maintain a **formal yet approachable** academic tone:
- Not casual chat or slang.
- Not marketing hype or corporate buzzwords.
- Not stiff, pompous, AI-generated "academic" templates.

### Epistemic Discipline Rules (Strongest Signature in the Author's Best Work)

1. **Distinguish what was measured from what was NOT measured:**
   - Recorded positive sales $\neq$ total market demand, net sales after returns, or profit.
   - Zero recorded sales $\neq$ zero demand or guaranteed stock availability.
   - Relative error reduction (e.g., 13,73% lower MAE vs. *baseline*) $\neq$ model accuracy percentage.
   - Fixed experimental configuration $\neq$ systematically tuned optimal hyperparameters.
   - Aggregate win (lower overall MAE) $\neq$ universal win on every product, week, or segment.
   - Preliminary financial estimate $\neq$ validated business feasibility.
2. **Never exaggerate claims:** Avoid words like *revolusioner*, *terobosan*, *sempurna*, *terbukti mutlak*, or *berlaku untuk semua kondisi* unless backed by exhaustive proof.
3. **Name limitations plainly:** State what the dataset, sample, hardware, or scope excludes—and explain how that limits generalization.

---

## 7. Tables, Figures, Equations & Citations

### 7.1 Tables & Figures
- Add a table or figure only when it genuinely clarifies data, comparisons, flows, or architecture.
- Always follow the **Introduce -> Display -> Interpret** sequence:
  1. Mention the table/figure in the preceding or following sentence (`Tabel 3 menunjukkan perbandingan...`, `Gambar 2 memperlihatkan bahwa...`).
  2. Use consistent, sequential numbering (`Tabel 1`, `Tabel 2`; `Gambar 1`, `Gambar 2`) with clear, concise titles.
  3. Summarize the key takeaway in prose—don't merely restate every cell, and don't leave a visual unexplained.

### 7.2 Equations & Metrics
- Define every symbol immediately below or around the formula (`n = ukuran sampel`, `N = jumlah populasi`, `e = margin of error`).
- State units explicitly (`unit kuantitas penjualan`, `Mb/s`, `ms`, `Rp`, `%`).
- Use consistent Indonesian decimal/thousand separators inside Indonesian prose (comma for decimals `48,54`, dot for thousands `541.909`, or follow the target journal's rule consistently across the whole paper).

### 7.3 Citations & References
- Follow the required format consistently throughout one document:
  - **APA 7th edition** (default for theses and analytics/software reports): `(Breiman, 2001)`, `(Mitra et al., 2022)`.
  - **IEEE / numbered** (when required by a journal template, e.g., `JURNAL CS`): `[1]`, `[2, 4]`.
- Never mix citation styles or write redundant grammar like `dilakukan oleh (Madhadi, dkk. 2021)`—write `dilakukan oleh Madhadi et al. (2021)` or `dilakukan pada penelitian sebelumnya (Madhadi et al., 2021)`.
- Every citation must genuinely support the claim it is attached to. Never fabricate references, DOIs, or page numbers.
- Ensure 1-to-1 alignment between in-text citations and `Daftar Pustaka`.

---

## 8. Common Drafting Pitfalls to Catch & Fix

Analysis of earlier and multi-author drafts in this workspace (`RPL`, `RPLL`, `JURNAL CS`) highlights a few recurring slips to clean up before finalizing any paper:

| Pitfall Observed in Drafts | How to Fix It |
|---|---|
| **Long run-on sentences** (50–80 words chained with `dimana`, `yang`, `serta`, `sehingga`) | Break into 2–3 shorter sentences with one clear point each. |
| **Misusing `dimana` as a conjunction** (`...menunjukkan hasil dimana model...`) | Replace with `yang`, `dengan`, `ketika`, or split into two sentences. |
| **Starting formal sentences with `Lalu`** (`Lalu hasil pengujian...`) | Use `Selanjutnya,`, `Kemudian,`, or start directly with the subject. |
| **Casual / spoken words slipping in** (`cuman`, `kaya`, `nggak`, `samain`, `kamu`, `bener-bener`, `tinggal klik`) | Rewrite in clean formal third-person Indonesian (`hanya`, `seperti`, `tidak`, `pengguna`, `dapat menekan`). |
| **Inconsistent person perspective** (switching between `penelitian ini`, `kami`, `kamu`) | Default to impersonal third-person (`Penelitian ini ...`, `Analisis dilakukan ...`, `Sistem menampilkan ...`) for formal papers and theses. Use `kami` only if the venue explicitly accepts first-person plural, and keep it consistent. |
| **Joined prepositions / spelling slips** (`diatas`, `dibawah`, `didalam`, `menunjukan`, `resiko`, `standarisasi`, `mengkonsumsi`) | Fix to standard Indonesian (`di atas`, `di bawah`, `di dalam`, `menunjukkan`, `risiko`, `standardisasi`, `mengonsumsi`). |
| **Inconsistent italics on English terms** (`login` in one line, `*login*` in the next; `database` vs. `*database*`) | Run a final pass so every embedded English technical term is italicized consistently. |
| **Numbering drift & duplicate sentences** (e.g., citing wrong `Gambar` number or repeating the same concluding sentence twice) | Cross-check all `Tabel`/`Gambar` references and read conclusions aloud to catch echoes. |

---

## 9. Revision Priorities & Pre-Submission Checklist

### 9.1 Revision Priorities (When Editing Existing Drafts)

Do **not** rewrite everything just to make sentences sound "more academic." Edit in this order:

1. Preserve clear, accurate paragraphs as they are.
2. Fix factual, numerical, or technical inaccuracies.
3. Split run-on sentences and simplify heavy/convoluted phrasing.
4. Remove redundant repetition and casual slips.
5. Check English technical term consistency and italicization.
6. Verify logical transitions, visual references (`Tabel`/`Gambar`), and citations.
7. Ensure limitations and caveats remain intact—never delete honest qualifications during editing.

### 9.2 Final Quality Checklist

Before finalizing any paper or section, verify:

- [ ] **Voice:** Does it sound clear, direct, and natural when read aloud?
- [ ] **No heavy words:** Can any stiff or pretentious phrase be replaced with simpler Indonesian without losing accuracy?
- [ ] **English terms:** Are technical terms kept in English where natural, italicized consistently, and bridged in parentheses on first mention if needed?
- [ ] **Flow:** Does the section follow a clear logical path (context -> problem -> method/reason -> evidence -> takeaway/caveat)?
- [ ] **Explanations:** Are technical mechanisms explained cleanly (what it is, how it works, why it matters) without turning into a textbook?
- [ ] **Honesty:** Are numbers exact, claims proportional to evidence, and limitations explicitly stated?
- [ ] **Cleanliness:** No `dimana` conjunctions, no run-on sentences, no casual words (`cuman`, `kamu`, `kaya`), no broken `Tabel`/`Gambar` numbering, and consistent citations?

---

## 10. Final Standard

The target voice is **clear, grounded Indonesian academic writing with accurate, naturally embedded English technical terminology**.

Do not try to impress the reader with heavy vocabulary. Earn credibility through:

- Clear, logical flow from problem to evidence to conclusion.
- Accurate technical explanations and cause-and-effect reasoning.
- Concrete numbers, well-integrated tables/figures, and verified references.
- Disciplined honesty about scope, assumptions, and limitations.
