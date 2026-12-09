# REPORT — A Dog's One-Line Yelp Review

- **Bounty:** u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9 — $2 winner-takes-all, deadline 10 Des 2026 08:55 WIB. Window sudah buka.
- **Repo:** https://github.com/Chapo1245/u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9-chapo124574
- **Entry program:** `main.py` (Python 3.13, stdlib only), writes one line to `/output/entry.txt`.
- **Loss-log dibaca sebelum build:** #48 (eliminasi kriteria 1 dulu; jangan impor target ukuran dari kompetisi deterministik), #52 (bandingkan skor juri dengan bar bayar, bukan rank ronde tengah), #53 (self-grade tidak memprediksi judge; jangan submit pengganti tanpa bukti lebih baik), #54 (self-grade 25/25 = #646; kejujuran soal ekspektasi).

## The pick (the whole game)

Tiga kandidat, subjek sehari-hari berbeda, masing-masing ditulis segar
(bukan salinan feed bounty lain atau klise lelucon anjing). Dinilai per
kriteria juri kit secara BERURUTAN (1–5); kandidat yang kalah di kriteria 1
gugur dulu sebelum rasa dibandingkan — tidak ada yang gugur di kriteria 1
di sini, ketiganya on-subject.

### Kandidat A — vacuum (155 karakter)

> The vacuum roared in, swallowed my squeaky toy whole, and left smelling of dust — I barked at it for an hour, and it still thinks it runs this house. ★☆☆☆☆

### Kandidat B — tukang pos / mailman (156 karakter) — TERPILIH

> The mailman smells like ten adventures, rings my doorbell, and leaves without a single belly rub — yet here I am, guarding his route like it’s my job. ★★★★★

### Kandidat C — keju jatuh / dropped cheese (138 karakter)

> The cheese fell, I saved it in 0.3 seconds flat, and somehow the floor got thanked for it — five stars for the cheese, none for the floor.

## Self-grade per kriteria juri kit (1–5)

| Kriteria | A vacuum | B mailman | C cheese |
|---|---|---|---|
| 1. Yelp review anjing tentang tempat/orang/benda sehari-hari | 5 | 5 | 5 |
| 2. Berpikir seperti anjing (bau, camilan, tupai, bel pintu, gosokan perut) | 5 | 5 | 4 |
| 3. Baris terakhir mendarat sebagai punchline | 4 | 5 | 4 |
| 4. Tetap satu baris, tanpa klausa terbuang | 4 | 4 | 5 |
| 5. Subjek + rating bintang bekerja bersama (bintang = bagian lelucon) | 3 | 5 | 4 |
| **Total** | **21** | **24** | **21** |

Alasan pilih B:

- **Kriteria 2:** B satu-satunya yang memuat tiga prioritas anjing sekaligus
  (bau, bel pintu, gosokan perut); A dua (mainan, menggonggong, bau);
  C kuat di camilan tapi "0.3 seconds" dan "thanked" adalah framing manusia.
- **Kriteria 3:** punchline B membalik seluruh keluhan — anjing mengeluh
  lalu mengaku menjaga rute si tukang pos; sisa review terbaca lebih lucu
  setelahnya. A ("still thinks it runs this house") bagus tapi satu arah;
  C menyatakan punchline-nya, bukan mendaratkannya.
- **Kriteria 5:** lima bintang setelah daftar keluhan ADALAH leluconnya.
  Satu bintang A hanya cocok dengan keluhan (benar tapi tidak lucu);
  pembagian bintang C rapi tapi kalah tajam dari kontradiksi B.
- **Tie-break byte:** B 170 byte vs A 167 byte — selisih 3 byte tidak
  relevan di depan keunggulan kriteria 3 dan 5 (tie-break hanya berlaku
  saat rate sama persis, pelajaran #48).

## Kejujuran soal self-grade (loss-log #53, #54)

Self-grade 24/25 BUKAN prediksi juri. Bukti berulang: soccer R1
self-grade 23/25 = tengah field (#4812); FIRST NOTE 25/25 = #646.
Self-grade di sini hanya alat pilih antar tiga kandidat sendiri, bukan
klaim rank. Dev board top 500 masuk final heat; hasil final baru diketahui
setelah deadline 10 Des 2026 08:55 WIB.

## Verifikasi lokal

- `python3 main.py` 2×: `/output/entry.txt` byte-identik,
  sha256 `7fef0feb64e83d50556071d5e1d38346d39e5d7ff3c8f979b6ee5f09e8da6283`.
- 156 karakter, 170 byte UTF-8, tepat satu baris, tanpa newline akhir.
- Gate: 1–200 karakter, bukan hanya whitespace — LULUS.
- `owner.json` terverifikasi lawan wallet akun
  `FJ788g5V3WDTeXpJc8QtZ7Mouc5Cq1RAk8aozCJrn6f2` (cocok dengan receipt
  submit sebelumnya, loss-log #50).
- README dari template canonical requirements endpoint, 3 badge live
  terisi owner/repo; LICENSE MIT dengan baris SPDX.

## Status

Repo dibuat + push; **TIDAK di-submit** — bundle/check/submit oleh parent.
