# Demonstrasi Interaktif HighwayEnv (`highway-v0` & `highway-fast-v0`)

Hasil verifikasi langsung pada paket terpasang `highway-env 1.12.1` (`gymnasium 1.4.0`, `pygame-ce 2.5.8`) menunjukkan bahwa **kedua** varian lingkungan (`highway-v0` dan `highway-fast-v0`) mewarisi `AbstractEnv` dan mendukung `render_mode="human"` serta kontrol keyboard bawaan (`config={"manual_control": True, "real_time_rendering": True}`).

## Cara Menjalankan

Jalankan dari root repositori (secara default berjalan pada **30 FPS** agar halus saat demonstrasi; gunakan `--native-fps` untuk melihat kecepatan bawaan `5 Hz` / `15 Hz`):

```bash
# 1. Jalankan simulasi kontrol manual pada highway-fast-v0 (default 30 FPS agar halus)
.venv/bin/python demo/highway_interactive/manual_drive_highway_fast_v0.py

# Opsional: tampilkan FPS bawaan eksperimen (5 FPS pada highway-fast-v0)
.venv/bin/python demo/highway_interactive/manual_drive_highway_fast_v0.py --native-fps

# 2. Jalankan simulasi kontrol manual pada highway-v0 (default 30 FPS)
.venv/bin/python demo/highway_interactive/manual_drive_highway_v0.py

# 3. Cadangan (fallback) tanpa jendela GUI (menghasilkan fallback_comparison.png)
.venv/bin/python demo/highway_interactive/fallback_render_demo.py
```

## Catatan Visual: Mengapa Default Bawaan Terasa Patah-patah & Mobil Lain Seolah Mundur?

1. **FPS bawaan sangat rendah (`5 FPS` vs `15 FPS`):** Di `EnvViewer.display()`, ketika `real_time_rendering=True`, Pygame dibatasi oleh `clock.tick(simulation_frequency)`. Karena `highway-fast-v0` memakai `simulation_frequency=5` Hz, jendela bawaan hanya ter-render **5 FPS** (`1` frame setiap `200 ms`), sedangkan `highway-v0` ter-render **15 FPS**. Pada skrip demo ini, `simulation_frequency` dinaikkan ke `30` Hz **khusus untuk kelancaran tampilan demo** (konfigurasi eksperimen aktual di `configs/environments/` tidak diubah).
2. **Ilusi arah berlawanan:** Seluruh kendaraan (`ego` dan `IDMVehicle`) sebenarnya bergerak searah (`heading = 0.0`, ke kanan `+x`). Namun kamera mengikuti mobil ego (`25–30 m/s`), sedangkan lalu lintas sekitar bergerak lebih lambat (`~20–24 m/s`), sehingga mobil yang lebih lambat bergeser ke kiri secara relatif. Pada `5 FPS`, garis putus-putus jalan melompat `~5 m` per frame sehingga menimbulkan efek stroboskopik yang membuat mobil lain tampak seperti melaju dari arah berlawanan. Di `30 FPS`, gerakan menyalip terlihat jelas searah.

## Referensi Kontrol Keyboard

> Klik jendela simulasi `Highway-env` terlebih dahulu agar fokus keyboard aktif.

| Tombol Keyboard | Aksi di `HighwayEnv` (`DiscreteMetaAction`) | Efek |
|---|---|---|
| `Panah Kanan` (`->`) | `FASTER` | Menaikkan kecepatan target |
| `Panah Kiri` (`<-`) | `SLOWER` | Menurunkan kecepatan target / mengerem |
| `Panah Atas` (`^`) | `LANE_LEFT` | Pindah satu lajur ke kiri |
| `Panah Bawah` (`v`) | `LANE_RIGHT` | Pindah satu lajur ke kanan |
| `R` | *(kontrol skrip)* | Reset episode saat ini |
| `Q` / `ESC` / tombol `X` | *(kontrol skrip)* | Menutup jendela simulasi dengan aman |

Catatan implementasi dari `highway_env.envs.common.abstract.AbstractEnv`:
- Ketika `manual_control=True`, `step()` tetap dijalankan per `policy_frequency` (`1 Hz`), sedangkan input keyboard ditangkap di `EnvViewer.handle_events()` melalui `EventHandler.handle_discrete_action_event()`.
- Mengaktifkan `real_time_rendering=True` membatasi kecepatan tampilan sesuai `simulation_frequency` (`5 Hz` pada `highway-fast-v0`, `15 Hz` pada `highway-v0`) agar bisa dikemudikan manusia.

## Perbandingan `highway-v0` vs `highway-fast-v0`

Keduanya **bukan lingkungan yang identik** secara dinamika maupun kepadatan lalu lintas; terdapat 5 perbedaan parameter bawaan (`src/environments/verify.py`):

| Parameter | `highway-v0` | `highway-fast-v0` | Dampak Praktis |
|---|---:|---:|---|
| `lanes_count` | `4` | `3` | Ruang manuver lebih sempit di `fast` |
| `vehicles_count` | `50` | `20` | Lalu lintas lebih padat di `highway-v0` |
| `duration` | `40` s | `30` s | Batas panjang episode dan *return* maksimum berbeda |
| `simulation_frequency` | `15` Hz | `5` Hz | Integrasi fisika lebih halus vs lebih cepat |
| `ego_spacing` | `2` | `1.5` | Jarak awal antar kendaraan lebih rapat di `fast` |

Selain itu, `HighwayEnvFast._create_vehicles()` menonaktifkan pengecekan tabrakan antar kendaraan non-ego (`vehicle.check_collisions = False` untuk kendaraan lain). Pada **Pilot P5**, `highway-fast-v0` terbukti **10,35x lebih cepat untuk DQN** dan **11,16x lebih cepat untuk PPO**, sehingga dipilih agar desain faktorial penuh `E01`–`E08` layak dijalankan secara komputasi, dengan batasan bahwa kesimpulan eksperimen hanya digeneralisasikan ke konfigurasi `highway-fast-v0`.
