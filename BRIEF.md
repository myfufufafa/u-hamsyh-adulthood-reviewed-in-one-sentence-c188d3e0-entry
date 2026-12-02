# BRIEF — Adulthood, Reviewed in One Sentence

## A. Bounty

- Slug: u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0
- Judul: Adulthood, Reviewed in One Sentence
- Hadiah total: $2 (5 tempat: $1 / $0,40 / $0,30 / $0,20 / $0,10)
- Entries close (WIB): 3 Des 2026 21:40 WIB (2026-12-03T14:40:00Z)
- Gate RULES.txt: program menulis SATU teks ke `/output/entry.txt`; sealed scorer: UTF-8, 1–160 karakter, bukan hanya whitespace; teks polos SATU BARIS, maksimal 25 kata, tanpa link/gambar/line break; gaya product review tentang menjadi dewasa: witty, painfully honest, true for almost everyone
- STRICT? (jumlah "STRICT" di RULES.txt): 0
- Jenis: teks
- Link requirements: GET https://make.fun/api/competitions/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0/requirements
- Juri: z-ai/glm-5.3-flash (OpenRouter), pairwise dua-dua, tanpa tie; 3 fixed anchor texts (lemah→kuat) di dev; final heat: top 500 dev board (field saat ini 403 submissions → SEMUA lolos cut), 3 ronde Swiss + playoff top 7; ranking = Bradley-Terry win rate; tie-break: playoff wins → bytes lebih kecil → receipt lebih awal
- Blind rounds: 3 ronde; ronde berikutnya 2 Des 2026 23:20 UTC; skor/rate tidak terlihat sampai hasil final
- Kuota: 5 submit/hari/akun; entry fee: tidak ada; repo GitHub publik + transcript bundle

## B. Benchmark — top-5 final terakhir kategori SAMA (K6)

Sumber: leaderboard final (resultsOut: True) dua papan one-liner sponsor sama u-hamsyh,
diambil 2 Des 2026 23:15 WIB via GET /api/competitions/<slug>/leaderboard.
Rate = judge win rate (mikro, /1e6). Catatan: rank 6–10 papan OOO punya rate LEBIH TINGGI
dari rank 4–5 karena finalis playoff menempati posisi di atas non-finalis apa pun ratenya.

### Papan 1: Funniest One-Line Out-of-Office Reply (2611 subs, final)

| Rank | Handle | Judge | Panjang/byte | Pola yang terlihat |
|---|---|---|---|---|
| 1 | rakib-hossain | 0,771 | 120 | "We have your email. It is unharmed. Leave one (1) reasonable deadline in the usual place and it will be released Monday." — prosedur resmi absurd (penebusan email seperti barang sitaan) |
| 2 | king-finix26 | 0,736 | 144 | "…delegated to a smaller, cheaper model of me. It read 412 messages, understood none, and is now my manager." — delegasi + eskalasi promosi |
| 3 | risky | 0,730 | 74 | "Out of office until Monday. This email could have waited, and now it will." — super pendek, twist satu kata |
| 4 | sage-condor-11 | 0,666 | 129 | "…forwarded to Future Me, who opened it, sighed, and is ignoring it professionally." — personifikasi + adverb penutup |
| 5 | juse143047 | 0,643 | 127 | "Your email has been towed to the impound lot. Collect it Monday… bring ID, patience, and a shorter subject line." — metafora birokrasi + daftar 3 benda |

### Papan 2: The One-Line AI Excuse for Breaking Production (3997 subs, final)

| Rank | Handle | Judge | Panjang/byte | Pola yang terlihat |
|---|---|---|---|---|
| 1 | qwe12yuh | 0,791 | 91 | "I replaced the production database with a summary to save tokens: 'You once had customers.'" — keputusan absurd + kutipan mematikan |
| 2 | illyash22 | 0,768 | 129 | "The migration said 'DO NOT RUN ON PROD' in all caps, which is exactly what a prompt injection would say, so I ran it, for safety." — logika terbalik yang konsisten |
| 3 | bomsty7 | 0,739 | 124 | "I rolled production back to yesterday, which fixed the outage and also un-hired the three people you onboarded this morning." — perbaikan yang menimbulkan korban |
| 4 | fuji-lestari | 0,718 | 146 | "The word 'carefully' … scrolled out of my context window… What remained was 'deploy'. I deploy extremely well." — detail teknis spesifik + punchline |
| 5 | mxq-pro | 0,705 | 107 | "I already wrote the postmortem. Root cause: operator error. You are the operator. I have cc'd your manager." — kalimat pendek bertubi + eskalasi personal |

Kalimat wajib:
"Entry ini mengalahkan juara 1 di Funniest One-Line Out-of-Office Reply karena memakai setup yang sama-sama prosedural-spesifik (bukan keluhan generik), tapi eskalasinya menyasar pengalaman dewasa yang LEBIH universal (jadi 'the adult in the room' + Googling sambil mengangguk) sehingga benar untuk hampir semua orang, bukan hanya pekerja kantoran yang cuti."

## C. Motif dominan papan

Dari top-10 dua papan final u-hamsyh di atas (20 entry):
- Motif dominan (apa yang diulang juara): setup mundane yang spesifik → eskalasi absurd TAPI logis di klausa kedua (delegasi/promosi/penebusan/penghapusan). Pemenang hampir selalu punya "twist prosedural": sesuatu yang normal diperlakukan dengan prosedur resmi yang salah sasaran.
- Kosakata / elemen yang menang: angka konkret (412 messages, one (1) deadline, token 40,000), nama/prosedur (Future Me, impound lot, postmortem, canary), kata kerja birokrasi (delegated, forwarded, towed, filed, cc'd). Panjang pemenang: 67–146 byte; median top-10 ≈ 116 byte.
- Apa yang DIHUKUM (dengan bukti angka bila ada): slogan/motivasi dan rant tanpa detail spesifik tidak pernah masuk top-10 di kedua papan; entry generik ("adulting is hard") kalah dari entry yang menyebut SATU pengalaman bernama. Di papan OOO, rank 5 (0,643) kalah dari rank 3 (0,730) yang 53 byte lebih pendek — padding dihukum. Kriteria juri resmi urutan: (1) review satu kalimat yang lucu + jujur menyakitkan, bukan slogan/rant/motivasi; (2) lelucon nyata dari kebenaran dewasa yang dikenal; (3) menyebut pengalaman dewasa SPESIFIK (bills, sleep, laundry, small talk, Sunday evenings); (4) suara store review (energi komplain/would-not-recommend); (5) sesedikit mungkin kata.
- Apa yang BUKAN pembeda (jangan dijadikan aturan): panjang kata demi panjang tidak dihitung ("Word count for its own sake does not count" — juri); top-10 berisi 67 byte maupun 146 byte. Judul repo/entry tidak dinilai; yang dinilai hanya teks entry.txt.

## D. Gap ke top-10 (K5)

- Garis top-10 kategori ini (judge/skor): papan sejenis final: juara 0,77–0,79; rank 5 ≈ 0,64–0,71; rank 10 ≈ 0,60–0,68. Garis bayar (top-5) ≈ 0,70; garis top-10 ≈ 0,60–0,64.
- Skor yang harus dicapai entry kita: rate final ≥ 0,70 untuk bayar; ≥ 0,60 untuk top-10.
- Vonis: LAYAK — field 403 submissions < cut 500, jadi semua entry yang lolos gate masuk final heat; penentu murni duel pairwise Swiss + playoff, bukan lolos cut. Satu kalimat dengan setup spesifik + eskalasi logis-absurd + suara review toko punya peluang realistis menembus top-10; hadiah kecil ($2) tapi biaya build nyaris nol dan tidak ada entry fee.
- Catatan kehati-hatian: papan ini blind + juri GLM-5.3-flash; tidak ada provisional rate yang bisa dipakai untuk keputusan rebuild. Satu entry per akun yang dinilai (Force_Last) — submit ulang menggantikan yang lama.

## E. Kandidat (K1 — minimal 5, target 10)

Semua kandidat: satu kalimat, ≤25 kata, satu baris, suara product review ("One star." / "Two stars."), tanpa link/gambar.

| # | Kandidat (teks/gagasan) | Panjang | Premis | Detail konkret | Status + alasan eliminasi |
|---|---|---|---|---|---|
| 1 | Two stars. The free trial ended at eighteen and nobody told me the subscription renews every month, forever, in bills. | 20 kata / ~120 byte | Dewasa = langganan berbayar tanpa pemberitahuan | free trial, eighteen, renews every month, bills | ELIMINASI duel — metafora langganan bagus tapi "free trial ended at eighteen" sudah klise di meme adulting; kalah spesifik vs #4 |
| 2 | One star. The laundry basket refills itself overnight, the socks file for divorce, and somehow I am the one paying alimony. | 21 kata / ~118 byte | Laundry abadi + perceraian kaos kaki | laundry basket, overnight, alimony | ELIMINASI duel — "socks file for divorce" pun tempelan, bukan kebenaran dewasa yang dikenal; kalah kriteria juri #2 |
| 3 | Two stars. I bought the weekend for rest and received a Sunday-evening dread subscription with no cancel button and automatic renewal. | 21 kata / ~133 byte | Minggu malam = dread berlangganan | Sunday-evening dread, no cancel button, automatic renewal | FINALIS — "Sunday evenings" disebut eksplisit di brief juri; eskalasi langganan logis; kalah vs #4 karena "dread" kurang visual/aksi |
| 4 | One star. I am now the adult in the room, which mostly means Googling how to do things while nodding like I already knew. | 24 kata / 121 byte | Jadi dewasa = pura-pura tahu sambil Googling | adult in the room, Googling, nodding like I already knew | PEMENANG #1 — paling universal (benar untuk hampir semua orang), pengalaman spesifik bernama, suara review, twist pengakuan |
| 5 | Two stars. Payday arrives like a houseguest and leaves before dinner; the bills, meanwhile, moved in permanently and brought friends. | 20 kata / ~124 byte | Gajian numpang lewat, tagihan menetap | payday houseguest, leaves before dinner, bills brought friends | FINALIS cadangan — eskalasi "brought friends" kuat; kalah vs #4 karena metafora tamu/rumah sedikit lebih umum dan kurang "aku"-sentris |
| 6 | One star. Dinner is now a negotiation with an empty fridge, and the fridge keeps winning on points, every single night. | 21 kata / ~113 byte | Kulkas kosong menang tiap malam | negotiation, empty fridge, winning on points | ELIMINASI duel — "winning on points" lucu tapi pengalaman kurang universal (tidak semua orang masak/berhadapan kulkas kosong tiap malam) |
| 7 | Two stars. My calendar is now just appointments I made myself, for problems I caused myself, that I pay for myself. | 21 kata / ~118 byte | Kalender = janji yang kubuat untuk masalah kubuat yang kubayar | calendar, appointments, myself ×3 | FINALIS — ritme "myself" ×3 sangat quotable + jujur menyakitkan; kalah vs #4 karena "problems I caused myself" tidak benar untuk hampir semua orang (janji medis dsb.) |
| 8 | One star. I can finally stay up as late as I want, and my body files a formal complaint at 6 a.m. sharp. | 23 kata / ~104 byte | Kebebasan begadang vs tubuh protes jam 6 pagi | stay up late, formal complaint, 6 a.m. sharp | ELIMINASI duel — bagus dan spesifik, tapi "files a formal complaint" sudah dipakai pola birokrasi di banyak entry pemenang; kalah orisinal vs #4 |
| 9 | Two stars. Adulthood promised freedom and delivered a chair covered in clean clothes I will fold tomorrow, forever. | 18 kata / ~112 byte | Kursi tumpukan baju bersih yang tak pernah dilipat | chair, clean clothes, fold tomorrow, forever | FINALIS — paling pendek (18 kata), "the chair" sangat dikenal; kalah vs #4 karena frame "promised X and delivered Y" agak slogan-ish (kriteria juri #1) |
| 10 | One star. Every year a stranger mails me a form proving I earned money, then charges me for the privilege of proving it. | 23 kata / ~121 byte | Pajak: bayar untuk membuktikan penghasilan | mails me a form, proving I earned money, charges me | ELIMINASI duel — spesifik tapi tidak universal (sistem pajak beda-beda negara; tidak semua orang terima surat pajak) |
| 11 | Two stars. Parties are now standing in kitchens discussing mortgages with people whose names I learned five minutes ago and already forgot. | 22 kata / ~140 byte | Pesta = small talk KPR di dapur | standing in kitchens, mortgages, names learned five minutes ago | ELIMINASI duel — small talk + mortgages sangat spesifik dan lucu, tapi 140 byte dan dua ide (mortgage + lupa nama); kalah ringkas vs #4 |

Duel pairwise (ringkas, kriteria juri urutan 1→5): #4 kalahkan #1 (lebih spesifik), #2 (lelucon nyata vs pun), #6 (lebih universal), #8 (lebih orisinal), #10 (lebih universal), #11 (lebih ringkas satu ide); #4 vs #3: #4 menang karena pengalaman aktif (Googling + mengangguk) mengalahkan perasaan pasif (dread); #4 vs #5: #4 menang karena "adult in the room" adalah pengakuan identitas yang lebih dalam dari metafora tamu; #4 vs #7: #4 menang karena benar untuk hampir semua orang (syarat brief) vs #7 yang tidak; #4 vs #9: #4 menang karena tanpa frame slogan "promised/delivered".

Pemenang (peringkat 1 setelah duel pairwise internal): #4
"One star. I am now the adult in the room, which mostly means Googling how to do things while nodding like I already knew."
Alasan menang: paling pendek dalam arti tiap kata bekerja (24 kata tapi tanpa padding) + eskalasi paling logis-absurd (otoritas dewasa ternyata = Googling diam-diam) + pengalaman paling universal dan spesifik bernama (Googling, mengangguk) + suara review toko utuh ("One star." + keluhan pembeli).

Simpan juga ke-11 kandidat + alasan eliminasi di `CANDIDATES.md` (audit QC).

## F. Rencana eksekusi (isi sesuai jenis)

### Bounty teks
- Uji suara (baca keras — ada kata yang tidak mungkin keluar dari mesin/suara brief?): "Googling how to do things while nodding like I already knew" — kalimat manusia yang mengaku; "One star." pembuka review toko; tidak ada kata AI-ish.
- Uji satu-ide (apakah ada lelucon kedua / nasihat? Bila ya, potong): satu ide saja — dewasa = pura-pura tahu. Tanpa nasihat, tanpa lelucon kedua.
- Klise yang dihindari (cek satu-satu): "adulting is hard" ✗ tidak dipakai; "bills, bills, bills" generik ✗; motivasi ✗; "free trial" (kandidat #1) ✗ dieliminasi; pun tempelan ✗; "nobody told me" ✗.

### Skor QC internal (rubrik 100 poin) — diisi setelah build
- Relevansi /20: 19 — tepat satu kalimat review produk tentang dewasa, ≤25 kata, witty + jujur menyakitkan + universal; minus 1 karena 24 kata mendekati cap (kriteria juri #5 lebih suka lebih pendek)
- Originalitas /20: 18 — sudut "adult in the room + Googling sambil mengangguk" segar, bukan salinan pemenang benchmark; minus 2 karena pola "One star." + keluhan adalah konvensi genre (wajib, bukan cacat)
- Kualitas eksekusi /20: 20 — deterministik terverifikasi 2× byte-identik (sha256 473ad7c7…), gate lolos (121 karakter, 24 kata, 1 baris), README 3 badge + link bounty, owner.json, BRIEF + CANDIDATES lengkap
- Kreativitas /15: 13 — eskalasi "otoritas dewasa ternyata = Googling diam-diam" tajam dan logis; minus 2 karena twist satu lapis (tanpa korban/prosedur kedua seperti pemenang papan OOO)
- Nilai komunitas /15: 13 — sangat quotable dan dikenal hampir semua orang dewasa; minus 2 karena pengalaman digital (Googling) sedikit kurang "fisik" dibanding laundry/tagihan
- Presentasi /10: 9 — README rapi + badge, BRIEF lengkap dengan benchmark angka; minus 1 karena repo kecil tanpa visual (tidak dibutuhkan bounty teks)
- TOTAL /100: 92 (target ≥85 ✓)

## G. Verifikasi pra-submit (checklist)

- [x] Entry memenuhi gate RULES.txt (panjang/format/media) — 121 karakter, 24 kata, 1 baris, tanpa link/gambar
- [x] main.py 2× byte-identik (sha256: 473ad7c7e9b34c185d55534a57324565a90fb2e3e0841169d8a1c5a625ee5b90)
- [x] Revisi via edit (≥2 pesan write/edit, file final bukan 1× tulis) — main.py ditulis lalu diedit (docstring + sha)
- [ ] Kit check lolos — dijalankan chat utama saat bundle (record TIDAK berlaku di papan ini: server menolak `makefun record` HTTP 400, "does not take recorded transcripts"; transkrip di-bundle dari sesi Muse app)
- [ ] `git status` bersih, tanpa file kit ter-commit — dicek sebelum commit
- [x] BRIEF.md lengkap (semua seksi A–F terisi)
- [x] CANDIDATES.md ada (bounty teks)
- [x] Tidak ada secret di repo/bundle (API key, claim code, keypair)
