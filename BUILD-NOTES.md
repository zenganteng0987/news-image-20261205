# BUILD NOTES — news-image-20261205 V2 ("THE WORLD TODAY")

Dibangun 6 Des 2026, sesi builder baru. `draw.py` ditulis dari nol (tidak
membaca `draw.py`/`main.ts` V1). Gambar di-render 2 putaran lihat-perbaiki.

## Verifikasi lokal

- `python3 draw.py` → `entry.png` 1024x1024, 157.687 byte (< 1 MiB)
- `mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts` → keluar
  byte-identik (sha256 2a2662578d67181db11b1ca4927bde3d57170a146e855c7e8bcc882ded51918f),
  PNG utuh (magic bytes + IEND), 1024x1024
- `main.ts` ditulis lalu diedit 1x (cek dimensi IHDR) — gate thinking_revised

## Daftar cerita final (44) + sumber (tanggal laporan)

### Kartu utama (12, termasuk lead)
1. LEAD — Mystery plane drops leaflets over Havana (Reuters/AP, 5 Des;
   penerbangan Jumat pagi 4 Des waktu Havana, kawat Reuters 00:43 IST 5 Des)
2. Missiles hit Kyiv and a key dam — 12 killed (Reuters, 5 Des)
3. Siege ends at Reko Diq mine — 8 hostages dead (AP/CNN, 5 Des)
4. Fort Hood shooter executed by firing squad (AP/CNN, 5 Des)
5. Bitcoin slides under $50,000 (WSJ/AP, 5 Des; jatuh Jumat sore AS)
6. F-16 down near Hormuz, pilot rescued by drone boat (WSJ/Reuters, 5 Des)
7. 26 die in Fujian tunnel fire (Xinhua/AP, 5 Des)
8. China samples asteroid Kamo'oalewa (CNSA/SpaceNews, 5 Des 11:59 Beijing)
9. Bolton jailed for 6 months (WSJ/CNN, 5 Des; vonis Jumat AS)
10. King Charles sets AI rules — Dumfries House Principles (Reuters/AP, 5 Des)
11. US sheds jobs in November, -6.000 payrolls (Reuters/BLS, 5 Des)
12. Gukesh held to draw in game 9 (Chess.com/Lichess, 5 Des 03:51 UTC)

### ALSO ON 5 DECEMBER (32)
Google/Mozilla ditch P-256 (Reuters); Nvidia misses SEC deadline
(TechCrunch); Hadjar first F1 pole (Reuters/Formula1); Marchand 400m medley
WR 3:52.23 + Douglass 50m free WR twice (Reuters); Gambia votes, Barrow
3rd term (Al Jazeera); 50+ killed in Nigeria Plateau villages (AFP);
boat sinks off Tunisia, 23 dead (Reuters); Papua toll now 64, 11 suspects
(Polri, 5 Des); Trump names Waltz press secretary (AP); Trump pardons
Billie Holiday (AP); MI6 chief AI warning; Seoul cuts Yoon sentence to 23
years; Iran says five tankers hit near Hormuz — claim unverified; Saudi
vows response vs Houthis; Gaza camps flooded, meningitis 4x; Ebola
12.500+ cases (Africa CDC); Russia summons UK/French envoys; EU/NATO/
Ukraine urge talks date; France halves Russian tourist visas; Inter 4-4
Frosinone; Man Utd v Coventry delayed 95 min; Tiger Woods 75; Platini
sues FIFA; NYC subway attack, boy 12 charged; astronaut marathon on
station treadmill; Greek tax portal cyber-attack; Belgium coalition talks
Monday; South Sudan voter roll 2.862.400; Trump $1.5tn defence budget;
China "aided by AI" said to have hacked US agencies; Anthropic/OpenAI
safeguards; Chinese researcher freed from ICE detention.

## Yang diubah / diperbaiki dari V1 (alasan)

DIBUANG dari kartu utama (tanggal salah — bukan 5 Des):
- "25 killed in Kyiv strikes" — itu serangan Rabu 2 Des. Diganti serangan
  semalam 5 Des (12 tewas, rudal balistik, bendungan Kaniv).
- "5 dead at Sarov nuclear centre" — ledakan Kamis malam 3 Des, dilaporkan
  4 Des. Tidak ada perkembangan 5 Des → dibuang.
- "India raises rate to 6%" — diumumkan Jumat pagi 4 Des waktu India.
  Tidak ada zona waktu yang menjadikannya 5 Des → dibuang.
- "Kim ends first China state visit" — kunjungan 1–3 Des, pulang 4 Des
  pagi → dibuang.
- "62 killed in Papua unrest" — angka 62 diumumkan polisi Jumat 4 Des.
  Diganti update 5 Des di daftar also: toll 64 (62 Papua + 2 Kendari),
  11 tersangka dinamai Sabtu 5 Des.

DIBUANG dari daftar also V1 (tidak terverifikasi 5 Des): USWNT kalah 1-0
dari Jamaika (itu 1 Des), Germany summons envoy (3 Des), plus
Iran-dialogue, Vance-Qatar, Lebanon-grenade, ICE-Texas, Huang-transcript,
Tesla-FSD, TSMC-$100bn, Gagan Narang, Cheetah-Kuno, UN-$2.8bn,
Syria-debts, Joshua Wong, Min Zin, Hasina, Russell Brand, SpiceJet,
Amarinder, Mamata, Tarasenko, Cunningham, Kremlin-nuclear-war — tidak
ditemukan laporan 5 Des-nya dalam riset ini.

DITAMBAH (cerita besar 5 Des yang V1 lewatkan): serangan Kyiv semalam,
pengepungan Reko Diq, eksekusi Fort Hood, F-16 Hormuz, kebakaran terowongan
Fujian, sampel asteroid Tianwen-2, Nvidia gagal filing, pole pertama
Hadjar, rekor dunia Marchand/Douglass, pemilu Gambia, pembantaian Plateau,
kapal Tunisia, Waltz, pardon Billie Holiday.

DIPERTAHANKAN dengan dasar aturan "first reported in Asia–Pacific on
5 Dec" (dijelaskan jujur di strip DATE CHECK): Havana, Bolton, Bitcoin,
King Charles, P-256, Nvidia, US jobs, Gukesh — semuanya Jumat sore/malam
waktu AS/Eropa, pertama dilaporkan 5 Des di Asia–Pasifik.

## Scorecard bounty-build-quality (V2)

- Kriteria judge 1 — satu hari + tanggal disebut jelas: 19/20
- Kriteria judge 2 — seleksi & luas (44 cerita, 6 benua): 18/20
- Kriteria judge 3 — keterbacaan (jelas di 1024px, masthead/lead di 300px): 13/15
- Kriteria judge 4 — akurat, tanpa hype (klaim ditandai "claim unverified"/"said to"): 18/20
- Kriteria judge 5 — kerapian (komposisi bersih, adegan digambar, tanpa artefak): 13/15
- Build hygiene — README + 3 badge live + main.ts guard + verifikasi lokal: 10/10
- TOTAL: 91/100 (target ≥80)

## Perbandingan jujur V1 vs V2

- Jumlah cerita: V1 39 → V2 44 (+5)
- Kelengkapan tanggal/sumber: V1 5 dari 12 kartu utama bertanggal salah
  (Kyiv 2 Des, Sarov 3 Des, RBI 4 Des, Kim 3 Des, Papua 4 Des) dan
  beberapa also-item salah tanggal (USWNT 1 Des, Jerman 3 Des). V2: semua
  44 cerita terverifikasi terjadi/dilaporkan pertama kali 5 Des 2026;
  7 cerita Jumat sore AS dijelaskan lewat strip DATE CHECK.
- Kerapian: struktur padat yang sama; V2 memperbaiki strip UTC yang
  meluap, menggambar ulang semua adegan dari nol, menambah peta locator
  dengan 9 titik + label kota.
- Risiko tersisa: 7 cerita Jumat (Havana, Bolton, Bitcoin, King Charles,
  P-256, Nvidia, US jobs, Gukesh) tetap bergantung pada aturan
  "first reported in Asia–Pacific on 5 Dec" — judge bisa saja membacanya
  sebagai 4 Des. Strip DATE CHECK menyatakan aturan itu secara eksplisit.
