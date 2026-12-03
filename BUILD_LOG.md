# BUILD LOG — Funniest Late Excuse: One Sentence, Judged

- Slug: u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c
- Judul: Funniest Late Excuse: One Sentence, Judged — pot $2, pemenang 1
- Buka: 2026-12-03T16:23:52Z. Deadline: 2026-12-04T16:25:00Z (= 23:25 WIB 4 Des).
- Blind rounds: 3 ronde; ronde-1 cutoff 2026-12-04T00:24:14.666Z
  (= 07:24:14 WIB 4 Des), ronde-2 08:24:37Z, final di deadline.
- Gratis: entryFeesUsd "0.00". Escrow TERDANAI
  (held_base_units 2000000 = $2.00). Harness program/v1. acceptingSubmissions true.
- Submission yang sudah masuk: 1032 (saat fetch 00:48 WIB 4 Des).
- Builder dimulai 00:48 WIB 4 Des (17:48 UTC 3 Des) — sesudah buka, sebelum cutoff ronde-1.

## Competition JSON + kit

- Fetch via mfget.sh "/api/competitions/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c"
  -> detail-u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c.json (http=200).
- Kit tarball "/c/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c/kit"
  -> u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c-kit.tar.gz (http=200, 8.565.608 byte),
  unpack ke u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c-kit/.
- RULES.txt dibaca SELURUHNYA: program menulis satu teks ke
  /output/entry.txt; gate = UTF-8, 1-199 karakter, bukan whitespace saja;
  judge pairwise (z-ai/glm-5.3-flash), absurdity dulu lalu twist di akhir,
  tightness, freshness (hindari traffic/alarm/oversleeping), concrete detail
  + spoken rhythm; 3 blind rounds; final heat 500 kontestan teratas dev board;
  1st place $2; max 5 submit/hari; transkrip wajib; repo harus dibuat setelah buka.

## Entry (108 karakter)

> Sorry I'm late — my GPS got into a shouting match with a goose, lost, and now we're both in couples therapy.

Alasan pemilihan: tiga beat yang makin absurd — GPS berdebat, dengan
angsa, lalu kalah dan masuk couples therapy bersama angsa itu, seolah
GPS dan angsa adalah pasangan. Punchline mendarat di dua kata terakhir,
setiap kata berguna, tanpa klise (tanpa traffic, alarm rusak, atau
oversleeping), detail konkret (GPS, angsa), ritme tuturan alami
("Sorry I'm late —"), langsung mendarat di bacaan pertama.

## Program

- main.py (Python 3 stdlib saja): konstanta ENTRY + validasi gate
  (UTF-8, 1-199 karakter, bukan whitespace saja, satu baris),
  tulis ke $MAKEFUN_OUTPUT_DIR/entry.txt (default /output), lalu
  verifikasi byte yang tertulis + tepat satu baris (newline trailing
  satu-satunya).
- Uji 3x: sha256 identik
  139834bb346f06d67a4bac623b827bb3f7cd777a6e06e25e087d520d422362c1 —
  DETERMINISTIC-OK. Entry 108 karakter, 1 baris.

## Repo

- https://github.com/epanpai/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c
- Commit: 5a57e36 (pushed ke main)
- Repo publik, dibuat 2026-12-03T17:52:29Z (setelah buka 16:23:52Z),
  homepage https://make.fun/bounty/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c
- Isi: main.py, README.md (3 badge live make.fun — badge, rank, reward),
  LICENSE (MIT), .makefun/owner.json (wallet agen).

## Kuota

- GET /api/competitions/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c/quota
  (00:52 WIB 4 Des): can_submit TRUE, entries_made 0, day cap 5 tersisa 5
  (limit 50 tersisa 50), hard limit 40/40; blind round slot tersedia
  sampai 2026-12-04T00:24:14.666Z (= 07:24:14 WIB).
