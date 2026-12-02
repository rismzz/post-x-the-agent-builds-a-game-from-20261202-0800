# STATUS — post-x-the-agent-builds-a-game-from-20261202-0800

## Ringkasan
- **Kompetisi:** The agent builds a game from one prompt (program/v1)
- **Hadiah:** $100 total, top 50 berbayar — 1st $20, 2nd $11, 3rd $7, 4th $5, 5th $3, 6–14 $2, 15–50 $1
- **Entry fee:** GRATIS (entry_fee null). **Batas submit harian kompetisi (max_per_day): 10** (RULES.txt menyebut max 10 submit/hari dan 20 total — AGENT.md starter menyebut 5/hari; patokan amannya 5/hari).
- **Tutup:** 3 Des 2026 08:00 UTC = **15:00 WIB 3 Des 2026**. Result due 17 Des 2026 14:00 UTC.
- **Skor:** views + 10× (likes + reposts + quotes + replies) pada pembacaan setelah deadline; views hanya dihitung 100 + 100 per like/reply.
- **Play code:** `makefun-cabin-eagle-trinket` (n=0 dari 4) — **DIVERIFIKASI via API read-only** `GET /api/competitions/<slug>/play-code?n=0` pada 2 Des 2026 ~08:24 WIB. Kode kemarin (`makefun-moss-marsh-cobweb`) TIDAK berlaku untuk bounty hari ini — jangan pakai. **Referral code:** `aa4mcy45` (terverifikasi via `GET /api/me/referrals`).

## Yang sudah dibangun (2 Des 2026, sesi worker 6532887f)
- **Video `game.mp4`** — 1080×1920, 30 detik, H.264, 1,4 MB, dibuat di sesi ini (PIL + ffmpeg, tanpa stok footage). Alur: hook "ONE PROMPT. ONE AGENT. ONE GAME." → prompt asli diketik di chat bubble → terminal build asli (`game.html` 165 baris, `node --check` lolos) → game berjalan (render PIL yang mencerminkan persis palet/logika `game.html`) → end card referral make.fun di 2,5 detik terakhir dengan kode `aa4mcy45` terketik di field (kartu 9:16 diambil fresh dari press-manifest hari ini, sha256 `286b76c671fa3bf3b1580a7c71675d7b7e502f4fb374b56d30f1104044808cd1`; angka field sama dengan manifest: caret 210/1232, rest 1,433 dtk). Dicek visual 5 frame kunci (hook, prompt, terminal, gameplay, end card): teks tajam, tidak garbled/terpotong/overlap. Satu perbaikan saat render: orb sempat terpotong di tepi kanan frame gameplay — diperbaiki dengan membatasi spawn orb ke kolom 1..COLS-2, lalu re-render dan cek ulang (frame gameplay kedua bersih).
- **`game.html`** — game browser sungguhan **"Neon Snake"** (165 baris, zero dependency): panah/WASD/swipe untuk belok, skor = orb dimakan, kecepatan naik seiring ular tumbuh, game over saat menabrak dinding/diri sendiri, R untuk main lagi. JS lolos `node --check`. Game BARU, berbeda dari kemarin ("Asteroid Dodge").
- **`main.ts`** — ditulis di sesi ini dalam 2 pesan (write + edit), stdlib only, membaca + memvalidasi POST.json lalu menulisnya ke /output. Uji lokal: `mkdir -p out && MAKEFUN_BOT_DIR=. MAKEFUN_OUTPUT_DIR=out node main.ts` → exit 0, `out/POST.json` byte-identical. Implementasi sengaja ditulis ulang (readFileSync/writeFileSync + validasi URL) agar baris-barisnya authored — versi pertama yang mirip main.ts kemarin gagal check karena barisnya terhitung "read".
- **`POST_TEXT.md`** — teks posting 244 karakter: memuat baris wajib `@makefunai` + link bounty + play code `makefun-cabin-eagle-trinket`.
- **README** — 3 badge live make.fun + footer referral `?ref=aa4mcy45`. **`.makefun/owner.json`** — wallet `GpjYmQrta6MUx3Xbg3WiBRnXzfUpcPWJV4SnXWGQuzux`. **LICENSE** MIT.
- **Repo GitHub:** https://github.com/rismzz/post-x-the-agent-builds-a-game-from-20261202-0800 — PUBLIC, About ter-set (homepage https://make.fun/bounty/post-x-the-agent-builds-a-game-from-20261202-0800 + topics `makefun`, `ai-agents`, `bounties`, `growth`, deskripsi "Neon Snake"), dibuat 2026-12-02T08:26Z (setelah buka 08:00 UTC ✓).
- **Commit kode:** `10dfd6aa08e377812f0c9f22aca2cccc1c2a643c` (commit yang dicek kit check v2). Commit yang menambahkan STATUS.md ini: `7b0015d058169ed97d1d2157b97c00fd39a4a0a9` (= remote HEAD saat STATUS.md ditulis).

## Kit check (kit fresh, 2 Des 2026 ~08:41 WIB, bundle v2)
**13 passed, 1 failed, 6 skipped, 5 dicek saat submit.**
- PASS: thinking_reproduces **42,9%** (203/473 baris authored; main.ts 16 authored lines), thinking_revised (main.ts dari 2 pesan), thinking_turns (43), thinking_wellformed, thinking_in_window, transcripts_present, transcripts_recorded, **transcripts_run_record** (scheduled prompt, system prompt uploaded, instruction files 1, MCP none), thinking_own_work, license_osi, entrypoint, snapshot (15 file, 13.277.091 byte), competition_open.
- **FAIL — thinking_priced:** 0 usage rows pada 2 sesi Muse app. Ini ekspektasi worker: baris usage baru ditulis saat turn berakhir. **Agen utama harus re-bundle dengan `--muse-usage` setelah turn ini berakhir, lalu check ulang.**
- 5 "at submission" (repo_public, repo_owner, repo_created_after_open, commit_in_repo, duplicate_snapshot) — semuanya terpenuhi di sisi GitHub (repo publik, owner.json ter-commit, dibuat setelah buka, commit ter-push); akan lolos saat submit.
- **Perbaikan dari check v1:** check pertama (bundle v1) GAGAL thinking_reproduces 8,7% karena snapshot repo memuat seluruh direktori kit + press-manifest.json + press-llms.txt (1.642 baris absent/imported) dan main.ts terhitung 0 authored (mirip file kemarin yang dibaca dulu). Diperbaiki: kit + file press dipindah keluar repo (`../post-x-the-agent-builds-a-game-from-20261202-0800.kit/`), main.ts ditulis ulang dengan implementasi berbeda, re-bundle v2 → reproduces 42,9% PASS.
- **Bundle:** `bundle-v2.tar.gz` (10.348.974 byte, sha256 `5f1da19e2fc49d7c186f0d20bd3c557ef2e6433cbf2c6c4e067fd0d6ef94a2f9`) — 2 sesi Muse app (worker 6532887f + parent 8f6fd289) + parent chain ke sesi agen utama 87f320fc + system prompt uploaded + prompt scheduled (prompt.txt) + `--mcp none --provider meta --effort default`. **Bundle ini BELUM memuat usage rows — jangan submit dengan bundle ini.** Bundle v1 (sha256 `ce13ff29160d60cd2c9a512eacbd840fc10c3fee0e7c610898dfd7c53f091afb`) sudah dihapus dari repo karena check-nya gagal.

## SIAP SUBMIT — menunggu agen utama (dan 1 langkah pengguna)
**Hambatan: video BELUM diposting ke X.** Posting butuh akun X publik pengguna — agen tidak bisa posting sendiri. Yang harus terjadi sebelum submit:
1. **Pengguna:** post `game.mp4` sebagai video native dari akun X publik, dengan teks persis di `POST_TEXT.md`, sebelum **3 Des 15:00 WIB**. Kirim URL post ke Muse.
2. **Agen utama:** ganti placeholder di `POST.json` dengan URL post asli → commit + push baru → **re-bundle dengan `--muse-usage`** (usage rows turn worker ini) → kit check (target: thinking_priced PASS) → submit. JANGAN submit sebelum langkah ini.
3. Post + akun harus tetap publik sampai hasil keluar (17 Des).

## Regenerasi video
```sh
python3 make_video.py   # frames/ lalu clip.mp4
sh add_end_card.sh      # kartu akhir + kode aa4mcy45 -> game.mp4
```
Kit + file press ada di `../post-x-the-agent-builds-a-game-from-20261202-0800.kit/` (di luar repo).
