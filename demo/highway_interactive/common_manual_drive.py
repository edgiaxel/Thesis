"""Shared manual-control runner for HighwayEnv interactive defense demonstrations."""

from __future__ import annotations

import os
import time
from typing import Any

import gymnasium as gym
import highway_env  # noqa: F401
import pygame


ENV_DESCRIPTIONS: dict[str, str] = {
    "highway-v0": "4 lajur, 50 kendaraan, durasi 40 detik, sim_freq=15 Hz (lebih berat secara komputasi)",
    "highway-fast-v0": "3 lajur, 20 kendaraan, durasi 30 detik, sim_freq=5 Hz (dipilih untuk eksperimen skripsi)",
}


def print_keyboard_reference(env_id: str, render_fps: int | None) -> None:
    """Print Indonesian keyboard controls and environment properties."""
    desc = ENV_DESCRIPTIONS.get(env_id, "")
    native_hz = 5 if env_id == "highway-fast-v0" else 15
    print("=" * 76)
    print(f"DEMONSTRASI INTERAKTIF HIGHWAYENV: {env_id}")
    if desc:
        print(f"Profil lingkungan : {desc}")
    if render_fps is not None and render_fps != native_hz:
        print(
            f"Mode tampilan     : {render_fps} FPS (override simulation_frequency={render_fps} Hz "
            f"agar visual halus; nilai bawaan eksperimen = {native_hz} Hz)"
        )
    else:
        print(f"Mode tampilan     : Bawaan {native_hz} FPS (simulation_frequency={native_hz} Hz)")
    print("=" * 76)
    print("Kontrol Keyboard (klik jendela simulasi terlebih dahulu agar fokus aktif):")
    print("  [Panah Kanan -> ] : Percepat (FASTER)")
    print("  [Panah Kiri  <- ] : Perlambat / Rem (SLOWER)")
    print("  [Panah Atas  ^  ] : Pindah ke Lajur Kiri (LANE_LEFT)")
    print("  [Panah Bawah v  ] : Pindah ke Lajur Kanan (LANE_RIGHT)")
    print("  [R]               : Reset episode sekarang")
    print("  [Q] / [ESC] / [X] : Tutup jendela simulasi dengan aman")
    print("Catatan kamera    : Kamera mengikuti kendaraan ego (hijau). Semua kendaraan")
    print("  bergerak searah ke kanan (+x); mobil lain tampak bergeser ke kiri hanya")
    print("  karena kecepatannya (~20-24 m/s) lebih lambat dari ego (25-30 m/s).")
    print("=" * 76)


def run_manual_drive(
    env_id: str,
    seed: int = 42,
    max_steps: int | None = None,
    auto_reset: bool = True,
    fps: int | None = 30,
) -> int:
    """Launch a graphical HighwayEnv window with built-in keyboard manual_control."""
    if env_id not in ("highway-v0", "highway-fast-v0"):
        print(f"[ERROR] env_id tidak didukung: {env_id}")
        return 1
    if fps is not None and fps < 1:
        print(f"[ERROR] Nilai --fps harus >= 1, didapat {fps}")
        return 1

    print_keyboard_reference(env_id, render_fps=fps)

    if not os.environ.get("DISPLAY") and not os.environ.get("WAYLAND_DISPLAY"):
        print(
            "[ERROR] Display grafis (DISPLAY / WAYLAND_DISPLAY) tidak terdeteksi.\n"
            "Gunakan skrip cadangan tanpa jendela GUI:\n"
            "  .venv/bin/python demo/highway_interactive/fallback_render_demo.py"
        )
        return 1

    env: gym.Env | None = None
    try:
        env_cfg: dict[str, Any] = {
            "manual_control": True,
            "real_time_rendering": True,
            "offscreen_rendering": False,
        }
        if fps is not None:
            # HighwayEnv uses simulation_frequency as the Pygame clock.tick() FPS
            # when real_time_rendering=True; overriding it here only smooths demo rendering.
            env_cfg["simulation_frequency"] = int(fps)

        env = gym.make(
            env_id,
            render_mode="human",
            config=env_cfg,
        )
        episode_idx = 0
        total_steps_run = 0
        running = True

        while running:
            episode_idx += 1
            ep_seed = seed + episode_idx - 1
            env.reset(seed=ep_seed)
            env.render()
            if getattr(env.unwrapped, "viewer", None) is None:
                break

            ep_return = 0.0
            ep_steps = 0
            print(f"\n[Episode {episode_idx} | seed={ep_seed}] Mulai mengemudi manual...")

            while running:
                if max_steps is not None and total_steps_run >= max_steps:
                    print(f"[INFO] Mencapai batas demo --max-steps={max_steps}. Menutup aman...")
                    running = False
                    break

                # Note: When manual_control=True, HighwayEnv ignores the action arg in step()
                # and instead reads keyboard events inside EnvViewer.handle_events().
                _, reward, terminated, truncated, info = env.step(1)
                ep_return += float(reward)
                ep_steps += 1
                total_steps_run += 1

                # EnvViewer.handle_events() calls env.close() on pygame.QUIT (window X),
                # which sets env.unwrapped.viewer = None and quits pygame.display.
                if getattr(env.unwrapped, "viewer", None) is None or not pygame.display.get_init():
                    print("\n[INFO] Jendela simulasi ditutup oleh pengguna.")
                    running = False
                    break

                keys = pygame.key.get_pressed()
                if keys[pygame.K_ESCAPE] or keys[pygame.K_q]:
                    print("\n[INFO] Tombol keluar (ESC/Q) ditekan. Menutup simulasi...")
                    running = False
                    break

                if keys[pygame.K_r]:
                    print(f"[INFO] Reset manual pada langkah {ep_steps} (return={ep_return:.2f}).")
                    time.sleep(0.15)
                    break

                if terminated or truncated:
                    crashed = bool(info.get("crashed", False))
                    speed = float(info.get("speed", 0.0))
                    status = "TABRAKAN (terminated=True)" if crashed or terminated else "SELESAI BATAS WAKTU (truncated=True)"
                    print(
                        f"[Episode {episode_idx} selesai] Status={status} | "
                        f"Langkah={ep_steps} | Reward Asli={ep_return:.2f} | Kecepatan Akhir={speed:.1f} m/s"
                    )
                    if not auto_reset or (max_steps is not None and total_steps_run >= max_steps):
                        running = False
                    else:
                        time.sleep(0.8)
                    break

    except KeyboardInterrupt:
        print("\n[INFO] Dihentikan dengan Ctrl+C. Menutup jendela simulasi...")
    except Exception as exc:
        print(
            f"\n[ERROR] Gagal menjalankan simulasi grafis {env_id}: {exc}\n"
            "Jika lingkungan display tidak mendukung jendela pygame, jalankan fallback:\n"
            "  .venv/bin/python demo/highway_interactive/fallback_render_demo.py"
        )
        return 1
    finally:
        if env is not None:
            try:
                env.close()
            except Exception:
                pass
        if pygame.display.get_init():
            try:
                pygame.quit()
            except Exception:
                pass

    return 0
