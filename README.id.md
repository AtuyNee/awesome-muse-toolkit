**Bahasa Indonesia** | [English](README.md)

# Awesome Muse Toolkit

[![CI](https://github.com/AtuyNee/awesome-muse-toolkit/actions/workflows/ci.yml/badge.svg)](https://github.com/AtuyNee/awesome-muse-toolkit/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

Indeks terkurasi berisi skill, wrapper, dan alat optimisasi yang diadaptasi
untuk lingkungan agen personal [Muse](https://muse.ai).

Ini bukan sekadar tumpukan proyek upstream. Setiap item dipelajari, diuji
secara terpisah bila praktis, lalu diadaptasi ke filesystem, browser,
konektor, memori, dan batas keamanan Muse. Proyek aslinya diberi kredit di
tabel-tabel di bawah dan di [CREDITS.md](CREDITS.md). Binary dan paket source
upstream **tidak** disertakan di sini.

## Daftar isi

- [Skills](#skills)
- [Wrapper Muse](#wrapper-muse)
- [Alat CLI upstream](#alat-cli-upstream)
- [Proyek Muse terkait](#proyek-muse-terkait)
- [Dievaluasi tetapi tidak diadopsi apa adanya](#dievaluasi-tetapi-tidak-diadopsi-apa-adanya)
- [Instalasi](#instalasi)
  - [Mulai dari sini: paket minimal hemat token](#mulai-dari-sini-paket-minimal-hemat-token)
  - [Instalasi penuh](#instalasi-penuh)
- [Prinsip desain](#prinsip-desain)
- [Benchmark dan bukti](#benchmark-dan-bukti)
- [Kredit dan lisensi](#kredit-dan-lisensi)

## Skills

| Skill | Fungsinya | Diadaptasi dari / terinspirasi oleh |
|---|---|---|
| [`context_budget`](skills/context_budget/) | Menjaga output alat/halaman yang besar tetap di luar konteks dengan agregasi, pengindeksan FTS5 lokal, potongan terbatas, dan jalur browser halaman publik pelengkap. | [context-mode](https://github.com/mksglu/context-mode), [Lightpanda](https://github.com/lightpanda-io/browser) |
| [`internet_reach`](skills/internet_reach/) | Mengarahkan pembacaan publik GitHub, V2EX, Bilibili, YouTube, RSS, dan web lewat alat deterministik, sambil menjaga konektor resmi/browser/pencarian sosial sebagai jalur utama dan channel login tetap diparkir. | [Agent-Reach](https://github.com/Panniantong/Agent-Reach) |
| [`skill_inventory`](skills/skill_inventory/) | Inventaris dan audit kesehatan read-only untuk skill sistem/custom Muse, kandidat tumpang tindih, ukuran konteks, dan pemakaian tak diketahui yang dilaporkan apa adanya. | [muse-skill-manager](https://github.com/zhenbai123/muse-skill-manager) |
| [`retro_web1_anime_ux`](skills/retro_web1_anime_ux/) | Merancang antarmuka komunitas anime Web 1.0 (VNDB, nyaa, 4chan, forum Discuz, moe-desktop): border play datar, margin halaman, tanpa emboss, warna stabil, esensi moe, UX bernilai tinggi. | Orisinal, ditulis untuk redesign inbox catch-all pengelola |
| [`active_learning`](skills/active_learning/) | Menginventarisasi resource dan batasan akses pengguna sebelum mengusulkan tempat sesuatu berjalan atau men-deploy lewat rute terbatas, memeriksa memori/metode/skill/konektor lebih dulu, meneliti sumber tepercaya, menguji secara terpisah, menuntaskan eksekusi yang disepakati, memercayai langkah yang sudah dicoba pengguna dan berganti rute saat alur putus, memverifikasi jalur persis pengguna terhadap data yang sudah ada serta template publik dari kursi deployer baru, mencatat metode terverifikasi, mempromosikan alur kerja yang stabil menjadi skill, menyesuaikan usaha dengan perbaikan antarmuka kecil, menjaga kerja bersama agen lain tetap tersinkron sebelum putaran tes berikutnya, membuat gerak dan reaksi ketuk benar-benar terlihat di HP, menahan overlay mobile dengan tombol kembali selalu terjangkau, menampilkan karya pengguna bersih tanpa border/latar buatan, mengemas isi contoh aman secara default agar fakta karangan tidak terpublikasi, mengerjakan bagian dokumentasi dan penilaiannya dulu saat pengguna memvalidasi sesuatu sendiri, dan memberi kategori pembeda paling sedikit dengan makna istilah pengguna dikonfirmasi saat ia merancang formatnya sendiri. | [muse-active-learning](https://github.com/shuo4476-ship-it/muse-active-learning) |
| [`guide_capture`](skills/guide_capture/) | Mengubah screenshot workflow berurutan menjadi panduan beranotasi untuk tutorial, carousel Facebook, walkthrough YouTube, onboarding, dan dokumentasi, dengan kotak fokus bernomor, redaksi blur, dan ekspor lokal Markdown/HTML/JSON plus MP4/GIF opsional. Tanpa akun, unggahan, telemetri, atau API AI. | Konsep [Mimik](https://github.com/westpoint-io/mimik) |
| [`phone_app_operation`](skills/phone_app_operation/) | Menavigasi dan menguji aplikasi atau game cloud di HP pengguna lewat ADB atau stream: batas tes disepakati dulu, cek aplikasi teratas dan frame segar sebelum tap koordinat, penanganan iklan/redirect yang aman, estimasi waktu agar pengguna bisa pergi selama tes panjang dan sudah memasukkan reconnect, backoff, serta pengulangan pengukuran, dengan laporan di batas atas, pengembalian HP ke aplikasi pengguna sesudahnya, verifikasi ulang field fokus setelah keyboard terbuka sebelum mengetik hal sensitif, tidak menjamin kecepatan sebelum jalur ujung ke ujung terukur, dan pelaporan hanya tahap yang benar-benar tercapai. | Orisinal, ditulis dari pengalaman tes HP dan game cloud terawasi |

## Wrapper Muse

Wrapper-wrapper ini adalah kode perekat orisinal untuk Muse. Mereka tidak
menggantikan proyek upstream yang diberi kredit di sampingnya.

| Perintah | Tujuan | Upstream / kredit |
|---|---|---|
| [`ctx`](tools/bin/ctx) | Menjalankan dan mengindeks output besar lewat mesin MCP context-mode lokal; mengembalikan agregat atau potongan relevan dengan batas stdout. | [context-mode](https://github.com/mksglu/context-mode) |
| [`lp-fetch`](tools/bin/lp-fetch) | Default aman untuk pengambilan halaman publik Lightpanda: telemetri mati, proxy diwarisi, output dibatasi, URL lokal/privat ditolak. | [Lightpanda](https://github.com/lightpanda-io/browser) |
| [`reach`](tools/bin/reach) | Router terstruktur publik-pertama untuk GitHub, V2EX, pencarian/metadata/subtitle Bilibili dan YouTube, RSS, dan web. Channel khusus login secara eksplisit diparkir. | [Agent-Reach](https://github.com/Panniantong/Agent-Reach), [yt-dlp](https://github.com/yt-dlp/yt-dlp) |
| [`skill-inventory`](tools/bin/skill-inventory) | Inventaris skill Muse read-only yang memahami `SKILL.md` + `skill.yaml`, penanda kesehatan, dan kandidat tumpang tindih. | [muse-skill-manager](https://github.com/zhenbai123/muse-skill-manager) |
| [`method-registry`](tools/bin/method-registry) | Registri JSONL untuk metode terverifikasi, bukti, batas, penggunaan ulang, perbaikan, dan kandidat promosi menjadi skill. | [muse-active-learning](https://github.com/shuo4476-ship-it/muse-active-learning) |
| [`guidecap`](tools/bin/guidecap) | Membuat panduan beranotasi dari screenshot langkah dan spec JSON: kotak fokus bernomor, redaksi blur, re-encode PNG tanpa metadata sumber, keluaran Markdown/HTML/JSON, MP4/GIF opsional (butuh Pillow; ffmpeg untuk video/gif). Sepenuhnya lokal. | Konsep [Mimik](https://github.com/westpoint-io/mimik); implementasi orisinal |
| [`qre`](tools/bin/qre) | Pencarian reverse-engineer cepat: sudut API GitHub paralel, dedupe, skor berdasarkan bintang/kebaruan/lisensi, cache 6 jam; menemukan kandidat repository/peta dengan cepat tanpa scraping. | Alat Muse orisinal; GitHub REST API |
| [`install-cli-tools.py`](tools/install-cli-tools.py) | Memasang/memperbarui alat CLI upstream di bawah ke `~/workspace/tools`, memverifikasi digest/integritas terbitan bila tersedia, dan mencatat asal-usulnya. | Lihat tabel upstream |

## Alat CLI upstream

Installer mengunduh alat-alat ini dari sumber rilis/paket resminya. Binary-nya
tidak dibundel di repository ini.

| Alat | Versi teruji | Pemakaian di Muse | Lisensi |
|---|---:|---|---|
| [ripgrep](https://github.com/BurntSushi/ripgrep) | 16.0.0 | Pencarian teks/kode rekursif yang cepat | MIT / Unlicense |
| [fd](https://github.com/sharkdp/fd) | 10.5.2 | Penemuan berkas/direktori yang cepat | MIT / Apache-2.0 |
| [ast-grep](https://github.com/ast-grep/ast-grep) | 0.51.4 | Pencarian dan penulisan ulang kode struktural | MIT |
| [tokei](https://github.com/XAMPPRocky/tokei) | 15.0.0 | Statistik kode per bahasa | MIT / Apache-2.0 |
| [hyperfine](https://github.com/sharkdp/hyperfine) | 2.0.0 | Benchmark perintah yang dapat diulang | MIT / Apache-2.0 |
| [Lightpanda](https://github.com/lightpanda-io/browser) | 1.0.10 | Browser headless pelengkap untuk halaman JS publik | AGPL-3.0 |
| [context-mode](https://github.com/mksglu/context-mode) | 2.2.22 | Mesin MCP lokal untuk pengindeksan/pencarian output besar | Elastic-2.0 |
| [yt-dlp](https://github.com/yt-dlp/yt-dlp) | 2026.12.12 | Metadata, pencarian, dan subtitle video publik | Unlicense |

## Proyek Muse terkait

| Proyek | Fungsinya | Kredit / lisensi |
|---|---|---|
| [live-executor](https://github.com/AtuyNee/live-executor) | Eksekutor live lokal deterministik untuk Muse: persepsi frame terbaru, playbook tervalidasi, adapter browser/Android/CLI, navigasi refleks, dan eskalasi ke Muse saat suatu keadaan tidak dikenal. Disimpan sebagai repository terpisah; tidak disertakan di sini. | AtuyNee, MIT |

## Dievaluasi tetapi tidak diadopsi apa adanya

| Proyek | Keputusan |
|---|---|
| [caveman](https://github.com/JuliusBrussee/caveman) | Tidak dipasang. Prinsip output ringkas dan membaca lebih sedikitnya tumpang tindih dengan `context_budget`; sistem proxy/perutean model lengkapnya tidak cocok dengan runtime Muse. |
| Channel login Agent-Reach | Diparkir. Tidak ada penyalinan cookie browser, otomasi akun utama, atau pemasangan massal CLI channel pihak ketiga. Channel login membutuhkan keputusan akun burner tersendiri. |
| Panel muse-skill-manager | Tidak dibuat otomatis. `skill-inventory` mengeluarkan JSON/Markdown lebih dulu; panel visual dapat dibuat sesuai kebutuhan dari data itu. |
| Snippet global muse-active-learning | Tidak disalin persis. Registri metode menjaga loop pembelajaran tanpa memaksakan pencarian GitHub atau persetujuan untuk setiap metode kecil. |

## Instalasi

Membaca repository ini tidak memasang apa pun: setiap Muse punya workspace
sendiri, jadi skill, wrapper, dan alat upstream di bawah ini baru ada di suatu
mesin setelah disalin dan dipasang di sana. Kebanyakan orang sebaiknya mulai
dari paket minimal dan menambahkan sisanya hanya bila tugas nyata
membutuhkannya. Memasang semuanya di awal menambah beban perawatan dan
konteks tanpa menghemat token.

### Mulai dari sini: paket minimal hemat token

Ini inti yang umumnya berguna: cari dan agregasikan dulu sebelum membaca
output besar, simpan output mentah di indeks lokal, ambil halaman publik lewat
browser pelengkap yang ringan, dan catat metode yang benar-benar berhasil.

- Skill: `context_budget`, `active_learning`
- Wrapper: `ctx`, `lp-fetch`, `method-registry`
- Alat upstream: `rg` (ripgrep), `fd`, `context-mode`, `lightpanda`

```bash
git clone https://github.com/AtuyNee/awesome-muse-toolkit.git
cd awesome-muse-toolkit

mkdir -p ~/workspace/custom-skills ~/workspace/tools/bin ~/workspace/methods
cp -R skills/context_budget skills/active_learning \
  ~/workspace/custom-skills/
cp tools/bin/ctx tools/bin/lp-fetch tools/bin/method-registry \
  ~/workspace/tools/bin/
cp tools/install-cli-tools.py ~/workspace/tools/
chmod +x ~/workspace/tools/bin/* ~/workspace/tools/install-cli-tools.py

# Instalasi selektif: hanya alat upstream yang dibutuhkan paket ini.
# Installer mencetak versi tiap alat saat memverifikasinya.
~/workspace/tools/install-cli-tools.py rg fd context-mode lightpanda

export PATH="$HOME/workspace/tools/bin:$PATH"
rg --version
fd --version
ctx doctor
LIGHTPANDA_DISABLE_TELEMETRY=true lightpanda version
method-registry list
```

Memasang alatnya saja tidak mengubah kebiasaan. Catat kebiasaannya di tempat
yang akan diingat Muse-mu (misalnya `AGENTS.md` atau memori): cari dan
agregasikan dulu sebelum membaca output besar, dahulukan jalur resmi/publik,
pakai `ctx` untuk output yang akan membanjiri konteks, dan catat metode
terverifikasi dengan `method-registry`. Perlu diingat,
`~/workspace/tools/bin` tidak ada di `PATH` bawaan; ekspor di setiap shell
yang membutuhkannya atau catat awalan itu di tempat yang sama.

Tambahkan sisanya nanti, hanya bila dibutuhkan:

- `internet_reach` dengan `reach`, `qre`, dan `yt-dlp` bila riset publik
  (GitHub, YouTube, Bilibili, RSS, web) sering dilakukan.
- `skill_inventory` untuk audit read-only sesekali atas skill terpasang.
- `phone_app_operation`, `guide_capture`, dan `retro_web1_anime_ux` bersifat
  situasional: tes HP, panduan screenshot, dan selera Web 1.0 anime satu
  pengelola.
- `ast-grep`, `tokei`, dan `hyperfine` hanya untuk tugas coding yang memang
  membutuhkan pencarian struktural, statistik kode, atau benchmark.

### Instalasi penuh

Clone repository-nya, salin skill ke direktori custom-skills Muse, salin
wrapper ke `~/workspace/tools/bin`, lalu pasang alat upstream:

```bash
git clone https://github.com/AtuyNee/awesome-muse-toolkit.git
cd awesome-muse-toolkit

mkdir -p ~/workspace/custom-skills ~/workspace/tools/bin ~/workspace/methods
cp -R skills/context_budget skills/internet_reach skills/skill_inventory skills/active_learning skills/retro_web1_anime_ux skills/phone_app_operation skills/guide_capture \
  ~/workspace/custom-skills/
cp tools/bin/ctx tools/bin/lp-fetch tools/bin/reach tools/bin/skill-inventory tools/bin/method-registry tools/bin/qre tools/bin/guidecap \
  ~/workspace/tools/bin/
cp tools/install-cli-tools.py ~/workspace/tools/
chmod +x ~/workspace/tools/bin/* ~/workspace/tools/install-cli-tools.py

~/workspace/tools/install-cli-tools.py
export PATH="$HOME/workspace/tools/bin:$PATH"
reach doctor
skill-inventory
method-registry list
```

Catatan:

- `ctx` mengharapkan context-mode di `~/workspace/tools/context-mode/package`
  dan menyimpan indeksnya di `~/workspace/context-mode/data`.
- `lp-fetch` mengharapkan binary Lightpanda di sampingnya di
  `~/workspace/tools/bin`.
- `reach` memakai `yt-dlp`, `lp-fetch`, dan `ctx` dari direktori bin yang sama.
- `qre` mengutamakan API untuk penemuan repository; gunakan `lp-fetch` untuk
  halaman JavaScript publik tanpa API.
- `method-registry` menyimpan data di `~/workspace/methods/registry.jsonl`.
  Lihat [`examples/method-registry.jsonl`](examples/method-registry.jsonl).

## Prinsip desain

- **Mengoptimalkan, bukan memberatkan.** Alat pelengkap tidak harus menjadi
  jalur utama.
- **Jalur publik dan resmi lebih dulu.** Konektor, browser, dan pencarian
  sosial tetap utama di tempat yang sudah bekerja.
- **Tanpa menyalin cookie.** Channel khusus login diparkir sampai ada
  keputusan akun burner yang eksplisit.
- **Agregasi sebelum membaca.** Output mentah yang besar tempatnya di indeks
  lokal atau skrip, bukan di konteks model.
- **Bukti yang jujur.** Ukuran berkas bukan pemakaian token, pemakaian yang
  tidak diketahui tetap tidak diketahui, dan benchmark lokal dilaporkan
  bersama sampel serta tanggalnya.
- **Memberi kredit pada karya upstream.** Adaptasi menyebutkan proyek aslinya,
  apa yang dipinjam, apa yang diubah, dan apa yang sengaja tidak diadopsi.

## Benchmark dan bukti

Pengukuran lokal dan catatan pengujian ada di
[docs/BENCHMARKS.md](docs/BENCHMARKS.md). Itu bukti dari satu VM Muse pada
2026-12-19, bukan klaim universal.

## Aturan pemeliharaan

Indeks ini disinkronkan sekali sehari bersama batch Log resource Muse, bukan
setelah setiap perubahan kecil. Sepanjang hari, perubahan skill/alat yang
dikelola diantrekan di log itu. Saat pergantian hari, batch memperbarui
`toolkit.json`, README ini, dan `CREDITS.md` seperlunya, menjalankan skrip
sinkronisasi khusus pengelola, mengaudit secret/data pribadi, menjalankan
test, membuat satu commit/push, dan memverifikasi CI:

```bash
scripts/maintainer/sync-from-muse.py
python -m unittest discover -s tests -v
```

Pengunjung tidak membutuhkan `scripts/maintainer/sync-from-muse.py`; skrip itu
hanya menyalin skill/wrapper yang dikelola dari workspace Muse pengelola ke
indeks publik ini. Resource pribadi/khusus akun, skill sistem, materi secret,
keadaan browser, dan binary upstream tidak termasuk dalam indeks ini.

## Kredit dan lisensi

Skill, wrapper, perekat installer, dan dokumentasi orisinal di repository ini
berlisensi MIT. Proyek upstream mempertahankan lisensinya masing-masing dan
diberi kredit di [CREDITS.md](CREDITS.md). Khususnya, Lightpanda berlisensi
AGPL-3.0 dan context-mode berlisensi Elastic-2.0; codebase upstream keduanya
tidak disertakan di sini.
