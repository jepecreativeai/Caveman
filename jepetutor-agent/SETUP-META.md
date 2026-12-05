# Panduan connect Claude ke Threads & Facebook (@jepetutor & @jepe.14)

**Dua akun:** ulangi Bagian A–D untuk @jepetutor dan @jepe.14. Satu app Meta cukup: tambahkan kedua akun sebagai Threads Tester, generate token masing-masing, dan ambil Page token untuk tiap Page. Karena tiap token terikat ke satu akun, Claude akan menyimpan token tiap akun di environment cloud terpisah ("jepetutor" dan "jepe14"); kamu tinggal menyetujui pembuatan environment-nya saat connect.

Total waktu sekitar 30–45 menit. Kerjakan di laptop/PC (Meta for Developers kurang nyaman di HP).
Token **tidak pernah** ditempel di chat. Di langkah terakhir Claude membuka form aman, dan nilai token tidak terlihat oleh Claude.

## Bagian A. Persiapan

1. Akun Threads @jepetutor sudah aktif (login lewat Instagram @jepetutor).
2. **Facebook harus berupa Page (Halaman), bukan profil pribadi.** API Meta tidak bisa posting ke profil pribadi.
   Kalau belum ada: facebook.com/pages/create → nama "jepetutor" → kategori "Digital creator" / "Entertainment website".
3. Akun Facebook pribadimu jadi admin Page tersebut.

## Bagian B. Buat app di Meta for Developers

1. Buka https://developers.facebook.com → **My Apps** → **Create App**.
2. Nama app: misalnya `jepetutor-agent`. Email kontak: emailmu.
3. Pilih use case:
   - **Access the Threads API** (untuk Threads)
   - **Manage everything on your Page** (untuk Facebook Page)
   Kalau wizard hanya mengizinkan satu use case, buat dulu dengan Threads, lalu tambahkan use case Page dari menu **Use cases → Add use case**.
4. Selesaikan wizard. App boleh tetap mode **Development**: untuk posting ke akun sendiri tidak perlu App Review.

## Bagian C. Token Threads

1. Di app → **Use cases → Access the Threads API → Customize**.
2. Centang izin: `threads_basic`, `threads_content_publish`, `threads_manage_replies`, `threads_read_replies`, `threads_manage_insights`.
   (Opsional `threads_keyword_search`: tanpa App Review hanya mencari postinganmu sendiri. Ajukan nanti kalau mau riset langsung dari Threads.)
3. **Settings → Roles → Threads Testers → Add** → isi `jepetutor`.
4. Buka Threads app/web dengan akun @jepetutor → **Settings → Account → Website permissions → Invites** → terima undangan.
5. Kembali ke **Customize → Settings → User Token Generator** → **Generate Access Token** di baris @jepetutor → login → salin token.
   Token dari generator ini berlaku sekitar **60 hari**. Command Center menampilkan hitung mundurnya di tab Setup.

## Bagian D. Token Facebook Page

1. Buka https://developers.facebook.com/tools/explorer.
2. Pilih app `jepetutor-agent` → **User or Page → Get Page Access Token**.
3. Centang izin: `pages_show_list`, `pages_read_engagement`, `pages_manage_posts`, `pages_manage_engagement`, `read_insights`.
4. Izinkan untuk Page jepetutor → di dropdown pilih Page jepetutor (token berubah jadi Page token).
5. Klik ikon (i) di sebelah token → **Open in Access Token Tool** → **Extend Access Token**.
   Page token yang dibuat dari user token jangka panjang biasanya tidak kedaluwarsa.
6. Catat **Page ID** (Page → About → Page transparency, atau angka `id` di Graph Explorer saat query `me`).

## Bagian E. Serahkan ke Claude (form aman)

Bilang di chat: **"connect threads jepetutor"** atau **"connect threads jepe.14"**. Claude akan:

1. Membuka form aman untuk host `graph.threads.net` → tempel token Threads di form (bukan di chat).
2. Membuka form aman untuk host `graph.facebook.com` → tempel Page token.
3. Menjalankan `python3 scripts/meta.py check` → memastikan @jepetutor dan Page terbaca.
4. Kamu boleh minta 1 postingan uji (Claude akan tanya dulu sebelum posting apa pun).
5. Menyalakan jadwal publisher (07:30, 12:15, 19:30, 21:30 WIB) dan mengisi Page ID serta status koneksi di tab Setup.

Kalau Threads menolak cara token dikirim lewat form aman, cadangannya: tambahkan variabel `THREADS_TOKEN` di pengaturan environment Claude (menu environment → Edit). Claude akan memberi tahu kalau perlu.

## Perpanjang token Threads (tiap ±50 hari)

Ulangi Bagian C langkah 5, lalu bilang ke Claude: **"perbarui token threads"**. Tab Setup memberi peringatan 10 hari sebelum habis.
