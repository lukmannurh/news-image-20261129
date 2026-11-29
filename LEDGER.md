# LEDGER — news-image-20261129

- Kompetisi: news-image-20261129 — "Sum up 29 November's world news in one image"
- Hadiah: $100 total (1st $20, 2nd $12, 3rd $6, 4th–10th $2, 11th–50th $1.20)
- Deadline: 1 Des 2026 pukul 07:00 WIB (2026-12-01T00:00:00Z)
- Kuota: 6 entri hari ini, hard limit 40 (angka dari situs; competition.yaml
  menyebut max 10/hari dan max 20 total — bila tabel kuota situs dicek ulang
  dan berbeda, pakai angka terendah yang berlaku)
- Slot terpakai: 0 | Sisa hari ini: 6 | Sisa total: 40
- Submission rule: Force_Last — submit ulang hanya bila versi baru jelas
  lebih baik. Entri ini BELUM di-submit (parent yang submit).

## Build

Versi: v1 (satu-satunya versi; dibangun 29 Nov 2026 ~10:30–10:40 WIB)

### File
- `entry.png` — gambar final 1024x1024 PNG, 132.009 byte (< 1 MiB)
- `main.ts` — program Node 22 (stdlib only): menyalin `entry.png` ke
  `/output/entry.png`, lalu memvalidasi signature PNG, ukuran piksel
  (<=1024x1024) dan ukuran file (<=1 MiB); exit 1 bila ada pelanggaran
- `draw_news.py` — skrip Pillow yang menggambar `entry.png` dari nol
  (tanpa aset eksternal; deterministik — dua run menghasilkan byte identik)
- `package.json` — `{"private":true,"type":"module"}` (hilangkan warning
  module-type Node saat menjalankan main.ts)
- `LICENSE` — MIT

### Cara kerja
Gambar digambar terprogram (Pillow + font DejaVu), bukan AI image generator:
teks hasil generate AI rawan garbled, sedangkan juri menilai keterbacaan
dan kebenaran faktual dari teks di gambar. Layout koran satu halaman:
masthead tanggal besar + lead story + grid 2x3 cerita + footer.

### Berita yang dirangkum (semua pertama kali dilaporkan pada Minggu
### 29 Nov 2026, atau terjadi hari itu)
Sumber: Reuters news schedule 29 Nov 03:30 IST, morning brief "What
happened in the last 24 hours — Sunday 29 Nov 2026", ANI 29 Nov.
1. LEAD — SPANYOL: pemilu sela hari ini; 38,7 jt pemilih, 350 kursi
   Congress, 176 untuk mayoritas; PM Pedro Sánchez vs People's Party.
2. TAIWAN: KMT menang pilkada lokal (11 dari 22 jabatan); referendum
   restart nuklir lolos 62% ya.
3. SELAT HORMUZ: dua tanker lagi meledak kena ranjau dekat Khasab;
   Iran: selat "tetap tertutup" sampai syaratnya dipenuhi.
4. AFGHANISTAN (Kunar): ledakan depot bahan peledak tambang dekat
   sekolah; 10 tewas, 110 luka, mayoritas anak-anak.
5. CALIFORNIA: gempa M5.0 lepas pantai Los Angeles, terkuat sejak 2014;
   40+ gempa susulan, penerbangan sempat terganggu.
6. ISRAEL: Netanyahu tawarkan pemerintahan persatuan; Eisenkot jadi PM
   dulu dalam rotasi; pembicaraan dijadwalkan hari ini.
7. DAVIS CUP: Spanyol ke final usai kalahkan Inggris 2–0 (Jodar,
   Alcaraz menang straight sets).

Catatan kejujuran: saat entri ini dibangun (pagi 29 Nov WIB, ~03:30 UTC),
hari belum berakhir — hasil pemilu Spanyol belum keluar. Gambar memakai
fakta yang sudah dilaporkan pagi itu saja, tanpa spekulasi hasil.

## Grading (uji lokal)

- `draw_news.py` dua run: byte identik
  sha256 `ca96af386a0159d56d037f3380f7d893b729399cdf047d942f9ccfe81975fd43`
- `main.ts` dua run (out1, out2): keduanya menulis file identik
  sha256 `ca96af386a0159d56d037f3380f7d893b729399cdf047d942f9ccfe81975fd43`
  (sama dengan `entry.png`), output `wrote ... (132009 bytes, 1024x1024 PNG)`,
  tanpa error gate (PNG valid, 1024x1024, 132.009 byte < 1.048.576).
- Pemeriksaan visual gambar final: tanggal "SUNDAY, 29 NOVEMBER 2026"
  terbaca penuh, tidak ada teks terpotong, semua 7 cerita lengkap dalam
  2 baris tubuh, ikon tiap panel terbaca.
- Skor lokal: tidak ada scorer lokal untuk kompetisi ini (server yang
  menilai); uji di atas adalah uji format/determinisme, bukan skor juri.

## Submissions

| Versi | Waktu | Hasil | Slot sisa |
|-------|-------|-------|-----------|
| —     | —     | Belum ada submission | 6 hari ini / 40 total |

## Submission

- Submission: 01a22566-c49b-7027-b0ac-35f22fea3241
- Commit: edae15ae2809b575f31b7ef8e53127df73c8cce3
- Repo: https://github.com/lukmannurh/news-image-20261129
- Claim code: AF-0FZE5-NRNRS-0YST0-CPJA4
- Submitted: 2026-11-29T03:43:59.456Z (parent pipeline)
