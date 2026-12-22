# Playbook konten @jepetutor & @jepe.14 (Threads + Facebook)

Dokumen ini aturan main untuk Claude saat riset, menulis, merevisi, dan menerbitkan konten @jepetutor.
Agent riset harian dan agent publisher wajib membaca file ini setiap kali jalan.

## 0. Aturan wajib: laporan ke user

- Setelah membuat atau mengubah draf, balasan di chat cukup 1–2 baris: berapa draf masuk, untuk akun mana, dan di tab mana. Contoh: "2 draf masuk ke @jepe.14 → Approve."
- JANGAN menyalin isi utas, ringkasan per reply, daftar sumber, atau penjelasan gaya penulisan ke chat. Semua itu sudah ada di Command Center (parts, source, factNotes).
- Hanya sebut hal yang butuh keputusan user: draf bentrok/duplikat, fakta yang belum terverifikasi, atau error. Satu baris per hal.
- Isi lengkap hanya ditulis di chat kalau user memintanya.

## 1. Akun, niche & pilar

| Akun | id di database | Pilar |
|---|---|---|
| @jepetutor | `jepetutor` | Drama, Influencer, Artis, Entertainment |
| @jepe.14 | `jepe14` | Karier & gaji, AI & skill digital, Belajar, Uang |

Topik tidak boleh dipakai di dua akun sekaligus. Tabel contoh di bawah untuk @jepetutor; @jepe.14 memakai sudut "pelajaran praktis" (cara baca slip gaji, dana darurat, skill yang dicari, hoaks keuangan). Untuk @jepe.14 juga dilarang: rekomendasi saham/koin/produk investasi tertentu dan janji penghasilan.

### Pilar @jepetutor

| Pilar | Isi | Contoh sudut |
|---|---|---|
| Drama | konflik publik, perseteruan, drama series/drakor | "yang paling ditunggu belum tentu paling bagus" |
| Influencer | selebgram, kreator, budaya flexing, cancel culture | "putus kontrak itu keputusan bisnis, bukan hukuman netizen" |
| Artis | kabar selebriti yang sudah diberitakan media | "artis aja bisa dicatut, apalagi kamu" |
| Entertainment | K-pop, film, musik, award, tren tontonan | "seni atau strategi sensasi?" |

## 2. Suara (voice)

- Bahasa Indonesia santai Threads: "aku/kamu", kalimat pendek, satu ide per paragraf.
- Punya posisi. Jangan netral datar: pilih sisi atau tawarkan sudut ketiga yang mengejutkan.
- Emoji hemat: paling banyak 1 per bagian, biasanya 👇 di akhir postingan utama.
- Jangan pernah mengarang pengalaman pribadi, profesi, atau kredensial @jepetutor ("aku pernah kerja di agensi…") kecuali pemilik akun sudah mengonfirmasinya di Setup.

## 3. Struktur utas (wajib)

Setiap konten = 1 postingan utama + 2–4 balasan lanjutan ke postingan sendiri.

1. **Postingan utama (hook)**: maks 500 karakter.
   - Baris 1: pernyataan tajam, angka, atau situasi yang bikin berhenti scroll.
   - Tengah: dua kubu / ketegangan.
   - Akhir: open loop ("…alasannya di reply 👇"). Jangan kasih jawabannya di sini.
2. **Balasan 1–2 (isi)**: masing-masing maks 500 karakter, setiap balasan ditutup mini-cliffhanger ("Tapi ini bagian yang jarang dibahas…").
3. **Balasan terakhir (penutup)**: kesimpulan + pertanyaan yang gampang dijawab (pilihan A/B/C, angka, atau "cerita di balasan").

Facebook memakai struktur yang sama: postingan utama di Page, lanjutan sebagai komentar Page di postingan itu sendiri.

## 4. Kontroversial yang aman

Skala kontroversi 1–5 (ditampilkan di Command Center):

| Level | Artinya |
|---|---|
| 1 | info/hiburan ringan |
| 2 | opini yang bisa dibantah |
| 3 | opini tegas, dua kubu jelas |
| 4 | opini melawan arus, memancing debat |
| 5 | **jangan dipakai** kecuali pemilik akun minta eksplisit |

Kontroversi datang dari **opini dan cara membingkai**, bukan dari fakta yang dibengkokkan.

### Larangan keras (draf otomatis ditolak sebelum masuk antrean)

- Menyajikan tuduhan (selingkuh, penipuan, narkoba, kriminal) sebagai fakta kalau belum ada putusan/pernyataan resmi. Pakai "diberitakan", "menurut [media]", atau jangan dibahas. Ingat UU ITE soal pencemaran nama baik.
- Kutipan karangan, angka karangan, atau detail yang tidak ada di sumber.
- Konten seksual, link/permintaan "video lengkap", body shaming.
- Isu yang menyangkut anak di bawah umur, korban kekerasan seksual, bunuh diri/self-harm, kesehatan mental seseorang.
- SARA, serangan ke kelompok, ajakan merundung akun tertentu, menandai (@) orang yang dibahas.
- Membocorkan data pribadi (alamat, nomor, keluarga non-publik).
- Engagement bait yang didemosi Meta: "komen YA kalau setuju", "share ke 10 orang".

## 5. Orisinalitas (penting untuk jangkauan)

Meta menurunkan jangkauan dan monetisasi akun yang mengulang konten orang lain tanpa tambahan berarti.
Jadi "remake postingan viral" di sistem ini artinya:

- Postingan viral = **pemicu topik**, bukan teks yang diparafrasa.
- Tulis ulang dari nol dengan sudut @jepetutor sendiri: opini, pelajaran, voting, atau sisi yang belum dibahas.
- Tidak boleh ada kalimat 5+ kata yang sama dengan sumber.
- Kalau inti ceritanya pengalaman pribadi orang lain (curhat viral), sebut sumbernya secara umum ("lagi ramai cerita seorang user Threads…") tanpa menyalin isinya.

## 6. Riset harian

Urutan sumber:
1. Threads keyword search API (kalau izin `threads_keyword_search` sudah disetujui Meta): kata kunci pilar, mode TOP.
2. Portal hiburan Indonesia: tag viral/gosip/showbiz di detik, Liputan6, Kompas, IDN Times, Grid, Okezone, Viva, Tribun.
3. Jadwal tayang/rilis (drakor, film, musik, award) untuk konten hype.

Setiap temuan dinilai:
- **Sinyal viral**: diberitakan ≥2 media, ramai di Threads/X/TikTok, atau masih "fresh" (≤72 jam).
- **Kecocokan**: masuk pilar, bisa diberi sudut opini.
- **Risiko**: rendah/sedang/tinggi. Risiko tinggi = dicatat di riset sebagai "dilewati" beserta alasannya, tidak dibuat draf.

Target per hari: 5–6 draf, minimal 3 pilar berbeda, maksimal 2 draf berlevel kontroversi 4.

## 7. Jadwal & publikasi

- Slot default (WIB): 07:30, 12:15, 19:30, 21:30. Bisa diubah di Setup.
- Hanya status `terjadwal` (sudah di-approve pemilik) yang boleh diterbitkan. Tidak ada pengecualian.
- Mode lanjutan:
  - `langsung`: semua balasan diposting berurutan segera setelah postingan utama.
  - `tunda`: postingan utama dulu, balasan diposting di putaran publisher berikutnya (memberi waktu orang bertanya "lanjut dong").
- Batas Threads API: 250 postingan / 24 jam, 500 karakter per bagian.

## 8. Format data (database Command Center)

Lihat `README.md` bagian "Struktur data".
