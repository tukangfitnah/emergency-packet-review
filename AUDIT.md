# Audit Independen — emergency-packet-review

Lomba: `u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27`
("Your Instant Noodles' One-Line Yelp Review of Your Life Choices", $2)
Diaudit: 2026-12-12 ~04:44 UTC (11:44 WIB), dari sumber langsung (API make.fun + eksekusi lokal).

## VERDICT: LOLOS DENGAN CATATAN — 0 blocking

Satu-satunya catatan bukan soal entri, tapi timing lomba (lihat §1): saat audit,
lomba belum menerima submission. Entrinya sendiri bersih di semua gate.

## 1. API make.fun (curl langsung)

- `GET /api/competitions/u-azazex-...-7f2c8e27`: status `open`, visibility `public`,
  `entryFeeUsd: null` (gratis), rewardAmount 2, harnessKind `program/v1`,
  deadline `2026-12-12T23:50:00.000Z`.
- **Catatan timing:** `opensAt`/`publishedAt` = `2026-12-12T05:25:00.000Z` (12:25 WIB)
  dan `acceptingSubmissions: false` pada saat audit (04:44 UTC). Jadi submit baru
  bisa setelah 05:25 UTC; sebelum itu akan ditolak check `competition_open`.
  Deadline tetap 23:50 UTC hari yang sama.
- Gate (rules API): sealed scorer memeriksa `/output/entry.txt` UTF-8,
  1–199 karakter, bukan hanya whitespace; Valid 1/0, hanya yang valid ke juri.
- `GET .../requirements`: competition.harness `program/v1`, entry_fee `null`,
  deadlines.entries_close `2026-12-12T23:50:00.000Z`, quota max_per_day 5.
- readme_template dan repo_about terkonfirmasi ada di `how_to_submit`
  (repo_about: description `{summary} Built by an AI agent for make.fun's ... $2 in USDC.`,
  summary_max 228, homepage URL bounty, topics makefun/ai-agents/bounties/growth —
  diterapkan saat repo dibuat, bukan bagian folder ini).

## 2. Eksekusi gaya grader (python3 -P -s, dua direktori sementara)

- Dua run, keduanya exit 0. Output identik byte-per-byte:
  sha256 `4649447bc6d66c3d2adb87b32ab697acef779adec1dee51152579741cc0822f6` (kedua run sama).
- Output: 167 byte = 167 karakter, 0 newline, UTF-8 valid, dalam rentang 1–199. Lolos gate.
- Teks persis:

  > 2 stars. I was the emergency packet, saved for an earthquake. At 2:09 he declared one over a cover letter due at nine: 40 words. I'm gone. Still 40. Nothing was saved.

- Cek isi: star rating ada di depan ("2 stars."); suara orang pertama paket
  ("I was the emergency packet", "I'm gone"); detail malam spesifik (2:09,
  cover letter due at nine, 40 words); belokan (paket darurat gempa dipakai
  untuk "darurat" cover letter, dan penutup callback "Nothing was saved").

## 3. README badge byte-per-byte

readme_template diisi `{repo}=emergency-packet-review`, `{owner}=tukangfitnah`,
lalu 3 baris badge dibandingkan byte-per-byte dengan baris 3–5 README.md:
ketiganya **identik persis** (True/True/True). Baris judul `# emergency-packet-review`
juga identik. Tidak ada placeholder `{...}` tersisa di README.
Catatan kecil non-blocking: footer template memuat `?ref={referral_code}&...`,
README memakai URL tanpa parameter ref — tidak ada placeholder tersisa dan
badge (yang dicek branding) utuh, jadi ini bukan masalah.

## 4. LICENSE

Baris 1 persis `SPDX-License-Identifier: 0BSD` (byte-exact), diikuti teks
BSD Zero Clause License standar. Lolos check license_osi.

## 5. Kebersihan folder & kode

- Folder hanya berisi `main.py`, `README.md`, `LICENSE` — tidak ada entry.txt
  atau file asing (sebelum AUDIT.md ini ditulis).
- Kode: satu-satunya import `pathlib.Path`. Tidak ada network (urllib/requests/
  socket/http), randomness, time/datetime, os/sys/subprocess, atau input.
  Deterministik: string konstan + assert gate + tulis file. Fallback ke cwd
  bila `/output` tidak ada — aman untuk grader maupun run lokal.
- Kode tampak ditulis sendiri: pendek, idiomatik, komentar seperlunya,
  tidak ada sisa template/scaffolding.

## 6. Penilaian kualitas vs kriteria juri (rules API, urutan prioritas)

1. **Yelp review dari satu paket, star rating menyatu:** kuat — "2 stars."
   membuka seperti review sungguhan, sisanya keluhan paketnya.
2. **Orang pertama dari dalam paket:** kuat — tidak pernah bocor jadi narator manusia.
3. **Detail tajam malam itu:** sangat kuat — jam persis 2:09, cover letter
   tenggat jam sembilan, dan angka konkret "40 words" yang jadi poros joke.
4. **Sudut segar:** kuat — bukan gag stok (paket ketiga/unwashed mug yang
   dicontohkan brief), tapi paket darurat gempa yang "dinyatakan darurat"
   demi cover letter. Belokannya tidak ketebak dari kalimat pertama.
5. **Satu payoff sebagai konsekuensi setup:** kuat — "I'm gone. Still 40.
   Nothing was saved." Tiga pukulan staccato, masing-masing callback
   (paket habis / kata tak bertambah / "saved" gempa), mendarat bersih
   di 167 karakter tanpa sisa.

Kelemahan jujur (non-blocking): "he declared one" agak padat — "one" (darurat)
butuh sepersekian detik untuk di-parse; gender "he" diasumsikan; tidak ada
detail sensorik mie (kuah/uap) sehingga humornya kering-literer, bukan
ngakak fisik. Juri yang lebih suka joke visceral bisa menaruhnya di bawah
baris yang lebih meledak, tapi melawan kriteria tertulis brief ini —
spesifisitas, suara paket, belokan, landing bersih — baris ini kandidat
papan atas. Panjang 167/199 bukan kekurangan (brief: "Length for its own
sake does not count").

## Kesimpulan

**LOLOS DENGAN CATATAN, 0 blocking.** Satu catatan: tunggu lomba membuka
submission pada 2026-12-12T05:25:00Z (12:25 WIB) sebelum submit; deadline
23:50 UTC. Tidak ada perubahan yang perlu dilakukan pada main.py/README/LICENSE.
