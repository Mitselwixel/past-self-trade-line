# Build Log — One Line to Your Past Self Before That Trade

**Tanggal:** 2026-12-06
**Versi:** v2 (rebuild)

## Baris baru

> Past me, don't open that 25x ETH long at $3,412 — it liquidates at $3,280 in 40 minutes, and you'll spend the next month explaining leverage to your girlfriend while she explains the breakup to you.

## Alasan perbaikan vs baris lama

Baris lama:

> Past me, don't open that 25x ETH long at $3,412: it liquidates at $3,280 in 40 minutes, and you'll spend the next month explaining it to your girlfriend.

Baris lama berakhir generik — "explaining it" tidak menyebut apa yang dijelaskan, dan punchline-nya berhenti di situ. Baris baru:

1. Menyebut **"leverage"** secara spesifik — kata yang tepat menjelaskan apa yang harus dijelaskan ke pacar, dan yang membuat trade itu bodoh.
2. Menambah punchline paralel **"while she explains the breakup to you"** — dua penjelasan yang saling berbalas: dia menjelaskan leverage, dia menjelaskan putus. Kerugian dobel dalam satu kalimat, jauh lebih tajam dan lebih lucu-pahit.

Angka konkret dipertahankan: 25x ETH long $3,412 → likuidasi $3,280 dalam 40 menit.

## File

- `main.py` — program Python stdlib-only, menulis satu baris ke `/output/entry.txt`
- `README.md` — deskripsi entri dan cara menjalankan
- `BUILD_LOG.md` — file ini
- `LICENSE` — lisensi MIT
- `owner.json` — metadata pemilik
- `.gitignore` — mengabaikan `__pycache__/` dan `*.pyc`

## Catatan

- `main.py` hanya menulis ke `/output/entry.txt` dan tidak ke path output lain mana pun.
- Tidak ada `chmod` pada `/output` atau path output apa pun.
- Program stdlib-only, tanpa dependensi eksternal.
