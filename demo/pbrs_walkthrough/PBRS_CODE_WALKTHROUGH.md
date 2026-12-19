# Panduan Walkthrough Kode PBRS (`PBRSRewardWrapper` & `speed_headway_exp`)

Dokumen ini merangkum **4 bagian kode inti** dari implementasi PBRS aktual di repositori agar mudah ditampilkan dan dijelaskan ke penguji saat sidang skripsi.

---

## 1. Verifikasi Konfigurasi PBRS terhadap Rancangan Skripsi

Sumber konfigurasi: [`configs/experiments/pbrs_speed_headway_exp.yaml`](../../configs/experiments/pbrs_speed_headway_exp.yaml) (baris 1–14) dan [`src/utils/config.py`](../../src/utils/config.py) (`PBRSConfig`, baris 40–56).

| Parameter Rancangan | Nilai di Kode Aktual | Nama Field di `PBRSConfig` | Status |
|---|---|---|---|
| Target speed ($v^*$) | `30.0` m/s | `v_target_mps` | Sesuai |
| Speed sigma ($\sigma_v$) | `5.0` m/s | `sigma_v_mps` | Sesuai |
| Reference headway ($d_0$) | `30.0` m | `d0_m` | Sesuai |
| Speed weight ($w_{\text{speed}}$) | `0.5` | `w_speed` | Sesuai |
| Headway weight ($w_{\text{headway}}$) | `0.5` | `w_headway` | Sesuai |
| Rentang output potensial $\Phi(s)$ | `[0.0, 0.5]` (`alpha=0.5`, `bias=0.0`) | `alpha`, `bias` | Sesuai (`phi_speed in (0, 1]`, `phi_headway in [0, 1]`, plus `0.0` saat `terminated=True`) |
| Diskon shaping ($\gamma_{\text{shaping}}$) | Wajib sama dengan `gamma` algoritma | `gamma_shaping` | Dijaga oleh `validate_pbrs_config()` |

**Catatan detail implementasi (jujur terhadap kode):**
- `PBRSRewardWrapper` mewarisi `gym.Wrapper` (bukan `gym.RewardWrapper`) supaya bisa menyimpan state `_phi_prev`, mereset metrik episode, dan menambahkan log terpisah `info["pbrs"]` dan `info["pbrs_episode"]`.
- `gamma_shaping` di `pbrs_speed_headway_exp.yaml` bernilai `null`, lalu otomatis diisi sama dengan `gamma` algoritma oleh `validate_pbrs_config()` (`src/utils/config.py:164-170`) saat konfigurasi eksperimen dimuat.

---

## 2. Empat Bagian Kode Paling Penting untuk Ditampilkan

### Bagian A — Aktivasi PBRS & Pemisahan Jalur Evaluasi (`src/environments/factory.py`)

**Lokasi:** `src/environments/factory.py` — `make_env()` (baris 27–59) dan `make_eval_env()` (baris 62–64).

```python
# src/environments/factory.py (baris 43-48 & 62-64)
    env = gym.make(env_config.env_id, **make_kwargs)

    # Keep Original conditions on the unmodified environment reward path.
    if pbrs_config is not None and pbrs_config.enabled:
        lanes_count = int(env.unwrapped.config.get("lanes_count", 4))
        env = PBRSRewardWrapper(env, config=pbrs_config, lanes_count=lanes_count)
...
def make_eval_env(env_config: EnvironmentConfig, seed: int | None = None) -> gym.Env:
    """Create a strictly unshaped environment for deterministic evaluation."""
    return make_env(env_config=env_config, pbrs_config=None, seed=seed, monitor_path=None)
```

**Fungsi bagian ini:**
- Kontrol aktivasi PBRS dilakukan lewat `pbrs_config.enabled` (diatur `false` pada `e01`/`e03`/`e05`/`e07` dan `true` pada `e02`/`e04`/`e06`/`e08`).
- Saat evaluasi (`make_eval_env`), `pbrs_config=None` sehingga **evaluasi selalu memakai reward asli `HighwayEnv` tanpa shaping**.

**Kalimat sederhana untuk penguji:**
> "Pembungkus PBRS hanya dipasang saat pelatihan pada kondisi PBRS (`enabled=true`). Saat evaluasi, `make_eval_env` sengaja mengirim `pbrs_config=None` agar perbandingan seluruh model tetap adil menggunakan reward asli simulator."

---

### Bagian B — Fungsi Potensial `speed_headway_exp` (`src/rewards/pbrs.py`)

**Lokasi:** `src/rewards/pbrs.py` — `compute_speed_headway_exp_potential()` (baris 14–75).

```python
# src/rewards/pbrs.py (baris 31-75; diringkas dari versi berkomentar)
    vx_ego = config.speed_scale_mps * float(obs_arr[0, 3])
    vy_ego = config.speed_scale_mps * float(obs_arr[0, 4])
    v_ego = float(np.clip(math.hypot(vx_ego, vy_ego), 0.0, config.max_speed_mps))

    speed_diff = v_ego - config.v_target_mps
    phi_speed = math.exp(-(speed_diff * speed_diff) / (2.0 * config.sigma_v_mps * config.sigma_v_mps))

    y_scale = config.lane_width_m * float(lanes_count)
    half_lane = 0.5 * config.lane_width_m
    front_distances: list[float] = []
    for row_idx in range(1, obs_arr.shape[0]):
        presence = float(obs_arr[row_idx, 0])
        dx = config.perception_distance_m * float(obs_arr[row_idx, 1])
        dy = y_scale * float(obs_arr[row_idx, 2])
        if presence > 0.5 and dx > 0.0 and abs(dy) < half_lane:
            front_distances.append(dx)

    if front_distances:
        d_front: float | None = float(min(front_distances))
        phi_headway = 1.0 - math.exp(-max(d_front, 0.0) / config.d0_m)
    else:
        d_front = None
        phi_headway = 1.0

    phi = config.alpha * (config.w_speed * phi_speed + config.w_headway * phi_headway) + config.bias
    return float(phi), float(v_ego), d_front
```

**Fungsi bagian ini:**
- Mengubah matriks observasi `(5, 5)` yang ternormalisasi menjadi besaran fisik (`v_ego` m/s, `dx` m, `dy` m).
- Komponen kecepatan (`phi_speed`): kurva Gaussian dengan puncak `1.0` di target `30.0 m/s` (`sigma=5.0 m/s`).
- Komponen jarak aman (`phi_headway`): hanya memeriksa kendaraan di depan pada jalur yang sama (`dx > 0` dan `|dy| < 2.0 m`). Jika lajur depan kosong, `phi_headway = 1.0`.
- Menggabungkan keduanya dengan bobot `0.5` dan skala `alpha = 0.5` sehingga $\Phi(s) \in [0, 0.5]$.

**Kalimat sederhana untuk penguji:**
> "Fungsi potensial membaca observasi kinematika 5x5 yang memang dilihat agen, bukan state tersembunyi. Potensialnya naik bila kecepatan mendekati 30 m/s dan jarak ke mobil di depan di lajur yang sama cukup aman, lalu dibatasi antara 0 sampai 0,5."

---

### Bagian C — Alur `step()`, Rumus Shaping, dan Penanganan Terminal vs Truncation (`src/rewards/pbrs.py`)

**Lokasi:** `src/rewards/pbrs.py` — `PBRSRewardWrapper.reset()` (baris 134–156) dan `PBRSRewardWrapper.step()` (baris 158–223).

```python
# src/rewards/pbrs.py (baris 165-190; diringkas dari versi berkomentar)
        obs_next, r_env, terminated, truncated, info = self.env.step(action)
        r_env_float = float(r_env)

        if self.config.enabled:
            phi_prev = float(self._phi_prev)
            raw_phi_next, v_ego_mps, d_front_m = self._compute_potential(obs_next)
            # Zero terminal state potential to enforce policy invariance across variable episode lengths.
            phi_next = 0.0 if terminated else raw_phi_next
            f_shaping = self.gamma_shaping * phi_next - phi_prev
            r_train = r_env_float + f_shaping
            self._phi_prev = phi_next
        else:
            phi_prev = 0.0
            phi_next = 0.0
            f_shaping = 0.0
            r_train = r_env_float
```

**Fungsi bagian ini (urutan aliran transisi):**
1. `self.env.step(action)` menghasilkan `obs_next` dan `r_env` (reward asli HighwayEnv).
2. `phi_prev` diambil dari `_phi_prev` (yang dihitung pada `reset()` atau langkah sebelumnya).
3. `raw_phi_next` dihitung dari `obs_next`.
4. **Penanganan terminal vs truncation (baris 175):**
   - Jika `terminated == True` (tabrakan / keluar jalan terminal): `phi_next = 0.0`, sehingga $F = \gamma \cdot 0 - \Phi(s_t) = -\Phi(s_t) \le 0$. Ini mencegah agen mendapat bonus potensial positif saat tabrakan dan menjaga teori *policy invariance* pada episode panjang variabel (Grześ, 2017).
   - Jika `truncated == True` dan `terminated == False` (batas durasi 30 detik tercapai tanpa tabrakan): `phi_next = raw_phi_next` tetap dievaluasi normal karena episode hanya dihentikan batas waktu, bukan kegagalan terminal.
5. Menghitung $F(s_t, s_{t+1}) = \gamma_{\text{shaping}} \Phi(s_{t+1}) - \Phi(s_t)$ dan $R_{\text{shaped}} = R_{\text{original}} + F$.
6. Mengembalikan `r_train` ke agen sambil mencatat `r_env`, `phi_prev`, `phi_next`, `f_shaping`, dan `r_train` secara terpisah di `info["pbrs"]` (baris 201–213).

**Kalimat sederhana untuk penguji:**
> "Di setiap langkah, wrapper menerima reward asli dari HighwayEnv, menghitung potensial state saat ini dan state berikutnya, lalu menambahkan selisih diskon `gamma * Phi(s') - Phi(s)` ke reward asli. Khusus jika episode berhenti karena tabrakan (`terminated=True`), `Phi(s')` dinolkan; tetapi jika berhenti karena batas waktu habis (`truncated=True`), `Phi(s')` tetap dihitung normal."

---

### Bagian D — Penjaga Kesamaan Gamma (`src/utils/config.py`)

**Lokasi:** `src/utils/config.py` — `validate_pbrs_config()` (baris 164–170).

```python
# src/utils/config.py (baris 164-170)
    if cfg.enabled and algo_gamma is not None:
        if cfg.gamma_shaping is None:
            cfg.gamma_shaping = float(algo_gamma)
        elif abs(float(cfg.gamma_shaping) - float(algo_gamma)) > 1e-12:
            raise ValueError(
                f"PBRS gamma_shaping ({cfg.gamma_shaping}) must equal algorithm gamma ({algo_gamma})"
            )
```

**Fungsi bagian ini:**
- Memastikan $\gamma_{\text{shaping}} = \gamma_{\text{algoritma}}$ (syarat teorema *policy invariance* Ng et al., 1999), baik pada konfigurasi Fixed maupun saat Optuna melakukan sampling nilai `gamma`.

**Kalimat sederhana untuk penguji:**
> "Validasi konfigurasi memastikan faktor diskon PBRS selalu identik dengan faktor diskon DQN atau PPO, sehingga syarat teori Ng et al. (1999) tetap terpenuhi."
