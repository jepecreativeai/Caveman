# Agent Threads + Facebook @jepetutor & @jepe.14

Agent konten teks untuk dua akun: **@jepetutor** (drama, influencer, artis, entertainment) dan **@jepe.14** (karier & gaji, AI & skill digital, belajar, uang). Command Center punya tombol pindah akun; semua data memakai field `account` (`jepetutor` default, `jepe14`).
Claude meriset isu yang viral setiap hari dan menulis utas orisinal yang kontroversial dengan cliffhanger.
Pemilik akun approve, revisi, atau tolak setiap utas di Command Center. Setelah itu publisher menerbitkan
postingan utama, lalu membalas postingan sendiri untuk lanjutan utasnya.

- **Command Center:** https://claude.ai/artifact/JcTfvuRnW4qmH7NxoWbR1v (slug `8e9ed36c-c546-4f09-9dcf-f561b9008cb5`)
- **Aturan konten:** [PLAYBOOK.md](PLAYBOOK.md)
- **Connect akun:** [SETUP-META.md](SETUP-META.md)
- **Skrip API:** [scripts/meta.py](scripts/meta.py) (Python stdlib, `--dry-run` untuk uji)

## Alur

```
05:17 WIB  Agent riset (scheduled task Claude)
           └─ riset web → research/<tanggal> + 5–6 draf posts/* (status draft)
Kapan saja Kamu di Command Center
           ├─ Approve → status terjadwal + slot jam kosong berikutnya
           ├─ Revisi  → Claude menulis ulang langsung di halaman (atau agent di putaran berikutnya)
           └─ Tolak   → Arsip
Jam slot   Agent publisher (aktif setelah akun terhubung)
           ├─ terbitkan posts terjadwal yang sudah waktunya (Threads + Facebook Page)
           ├─ lanjutan utas = balasan ke postingan sendiri (Threads) / komentar Page (FB)
           └─ tarik metrik 7 hari terakhir → posts/*.metrics → tab Laporan
```

## Struktur data (database Command Center)

| Path | Ditulis oleh | Isi |
|---|---|---|
| `posts/{id}` | agent + halaman | satu utas (lihat di bawah); id @jepe.14 diawali `p-jepe14-` |
| `research/{YYYY-MM-DD}` (@jepetutor), `research/jepe14-{YYYY-MM-DD}` | agent | `summary`, `generatedAt`, `items[]` {title, pillar, risk, status: draf/kandidat/dilewati, postId, whyViral, angle, source, url, skipReason} |
| `config/setup`, `config/setup-jepe14` | halaman | handle, pillars[], slots[] "HH:MM" WIB, maxPerDay, maxControversy, replyMode, platforms, voice, banned, fbPageId |
| `config/agent`, `config/agent-jepe14` | agent | lastResearchAt, lastPublishRunAt, publisherActive, threads{connected, username}, facebook{connected, name, pageId}, threadsTokenExpiresAt, reportNote |

`posts/{id}`:

```json
{
  "id": "p-20261206-01", "account": "jepetutor", "date": "2026-12-06", "order": 1,
  "status": "draft | revisi | terjadwal | terbit | gagal | ditolak | arsip",
  "title": "...", "pillar": "Drama", "controversy": 1-5, "risk": "rendah|sedang|tinggi",
  "parts": ["postingan utama ≤500", "balasan 1", "..."],
  "whyViral": "...", "source": {"label": "...", "url": "https://..."}, "factNotes": ["..."],
  "platforms": {"threads": true, "facebook": true}, "replyMode": "langsung | tunda",
  "revisionNote": "arahan revisi dari pemilik", "version": 1,
  "scheduledAt": "2026-12-06T19:30:00+07:00", "approvedAt": "...", "publishedAt": "...",
  "threads": {"ids": ["..."], "permalink": "https://...", "pending": 0},
  "facebook": {"postId": "...", "commentIds": ["..."], "permalink": "https://..."},
  "error": "pesan bila gagal",
  "metrics": {"threads": {"views":0,"likes":0,"replies":0,"reposts":0,"quotes":0,"shares":0},
              "facebook": {"views":0,"likes":0,"replies":0,"shares":0}, "updatedAt": "..."},
  "history": [{"at": "...", "by": "claude|kamu", "action": "..."}]
}
```

Aturan tulis untuk agent: selalu baca dokumen dulu (versi), lalu `update`/`merge` dengan `ifVersion`.
Agent **tidak pernah** mengubah status ke `terjadwal`; itu hanya hasil approve pemilik.

## Tugas agent publisher (setelah akun terhubung)

Setiap putaran:
1. Baca `config/setup` dan `posts` dengan status `terjadwal`/`terbit` (yang `threads.pending > 0`).
2. Untuk setiap `terjadwal` dengan `scheduledAt <= sekarang`:
   - Threads: `meta.py threads-thread --file post.json` (mode `langsung`) atau `--only-main` (mode `tunda`).
   - Facebook (kalau `platforms.facebook` dan `fbPageId` ada): `fb-post` lalu `fb-comment` untuk tiap balasan (mode `tunda`: komentar di putaran berikutnya).
   - Sukses → `status: terbit`, isi `publishedAt`, `threads.ids`, `threads.permalink`, `threads.pending`.
   - Gagal → `status: gagal`, `error`.
3. Untuk `terbit` dengan `threads.pending > 0`: terbitkan sisa bagian sebagai balasan ke id terakhir.
4. Tarik metrik postingan 7 hari terakhir (`threads-insights`, `fb-insights`) → `metrics`.
5. Tulis `config/agent.lastPublishRunAt`.
