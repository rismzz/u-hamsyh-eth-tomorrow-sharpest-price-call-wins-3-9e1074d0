#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins — u-hamsyh.

Program ini menulis SATU forecast ke /output/entry.txt:
deterministik, tanpa network, tanpa randomness, stdlib only.

Call: "ETH $1,240 tomorrow — ETH lost $1,400 support in the same
liquidation cascade that dragged BTC under $45,000, and leveraged
longs are still unwinding into thin weekend bids. Wrong if ETH
closes back above $1,400."

Dasar (data live 5 Des 2026 16:25 UTC, CoinGecko): ETH $1.290,27,
-17,2% dalam 24 jam; BTC $42.406 (-16,8%), jebol di bawah $45.000.
Call untuk ETH besok (6 Des): $1.240 — lanjut turun, bukan rebound.

Tiga unsur yang diminta juri, semuanya ada dalam satu teks:
(1) call jelas — ETH $1.240 besok; (2) tesis dengan mekanisme
kausal — ETH kehilangan support $1.400 dalam kaskade likuidasi yang
sama dengan BTC, dan posisi long ber-leverage masih di-unwind ke
bid akhir pekan yang tipis; (3) level invalidasi yang konkret dan
bisa dicek — salah kalau ETH close kembali di atas $1.400.
Satu pandangan tegas, tanpa hedging dua arah. Angka $1.240 dipilih
di bawah harga saat ini tapi di atas support psikologis $1.200:
cukup dekat untuk plausible sebagai close harian, cukup jauh untuk
menunjukkan arah yang tegas — call yang ragu-ragu di dekat harga
spot kalah dari call yang berani dan beralasan.

Gate (kit RULES.txt): /output/entry.txt UTF-8, 1-600 karakter, bukan
hanya whitespace. Juri menilai: (1) call + tesis + invalidasi;
(2) mekanisme kausal, bukan lore generik; (3) satu pandangan penuh;
(4) invalidasi presisi dan bisa dicek; (5) ringkas, tiap kalimat
membawa alasan.
"""

import os

LINE = (
    "ETH $1,240 tomorrow — ETH lost $1,400 support in the same "
    "liquidation cascade that dragged BTC under $45,000, and "
    "leveraged longs are still unwinding into thin weekend bids. "
    "Wrong if ETH closes back above $1,400."
)


def main() -> None:
    assert 1 <= len(LINE) <= 600, f"line is {len(LINE)} characters"
    assert "\n" not in LINE.strip(), "must be exactly one line"
    assert LINE.strip(), "line must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} characters to {out_dir}/entry.txt")


if __name__ == "__main__":
    main()
