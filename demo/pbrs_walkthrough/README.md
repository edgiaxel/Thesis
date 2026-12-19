# Demonstrasi PBRS Wrapper (`PBRSRewardWrapper` & `speed_headway_exp`)

Folder ini berisi panduan kode dan skrip demonstrasi langsung untuk menjelaskan cara kerja implementasi PBRS aktual di repositori (`src/rewards/pbrs.py`, `src/environments/factory.py`, `src/utils/config.py`, dan `configs/experiments/pbrs_speed_headway_exp.yaml`).

## Berkas

- [`PBRS_CODE_WALKTHROUGH.md`](./PBRS_CODE_WALKTHROUGH.md) — Walkthrough 4 bagian kode paling penting, nomor baris tepat, verifikasi parameter, dan kalimat penjelasan untuk penguji.
- `run_pbrs_demo.py` — Skrip demonstrasi yang memanggil `PBRSRewardWrapper` aktual pada:
  1. Rollout langsung `highway-fast-v0` (memperlihatkan `Original Reward`, `Phi(s)`, `Phi(s')`, `Shaping Reward`, dan `Shaped Reward` per langkah).
  2. Fixture demonstrasi minimal untuk membuktikan penanganan `terminated=True` (`Phi(s') = 0.0`) vs `truncated=True` (`Phi(s')` tetap dievaluasi).

## Cara Menjalankan

Jalankan dari root repositori:

```bash
.venv/bin/python demo/pbrs_walkthrough/run_pbrs_demo.py
```
