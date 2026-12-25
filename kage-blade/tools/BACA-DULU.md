# Alat untuk memasang hero dan skin musim baru

Dipakai Claude, bukan pemain. Jalur di dalam skrip menunjuk ke `/home/claude/...`, jadi salin dulu:
`gambar/rig` ke `/home/claude/rig`, `gambar/sheets` ke `/home/claude/sheets`, `uji` ke `/home/claude/audit/t`,
dan isi folder `kage-blade` (index.html + assets) ke `/home/claude/kageblade`.

## Urutan kerja satu hero atau skin (contoh lengkap: `gambar/sheets/kagsk`)
1. Poster 2:3, latar hitam: `cutposter.py` -> `assets/shop/<id>.webp` (tinggi 480) dan `assets/card/<id>.webp`.
2. Lembar tarung 7 pose: `cutfight.py` memotong pada 4x. Kalau senjata menimpa pose sebelah, tulis garis luar senjatanya sebagai poligon, lalu isi bagian yang tertutup. `packfight.py <skala>` menyusun urutan game: 0 siaga, 1 angkat, 2 tusuk, 3 rendah, 4 lompat, 5 kena, 6 berlutut. Tinggi badan pose siaga kira-kira 292 px. `cmp.py` menumpuknya dengan versi lain supaya ukuran dan titik tengahnya sama.
3. Lembar lari 4 pose: `cutrun.py` -> `normrun.py` (tinggi tanpa mahkota 300 px) -> tandai sendi di `<id>_ann.py` (pinggul, lutut, pergelangan, ujung kaki, tumit, batas rok) -> `rigk.py` -> `assets/rig/<id>_g.webp` + data sendi. `sy` = baris batas supaya senjata tetap lurus saat selendang berkibar.
4. Data ke kode: `SPF.<id>`, `SPRUN.<id>`, `RIG.<id>`, `SKINS`, `HEROES`, `HB[id].mus`, `MUS[n-1].s`. Lihat `contoh-kagami/` (e2 hero dan jurus, e3 aturan jual, e4 skin).
   Skin yang terpasang membuka penjualan hero + skin dan Tiket Musim secara otomatis (`msJual`).
5. Uji: `uji/mk.sh`, lalu `musim.py`, `logic.py`, `shop.py`, `touch.py`, `ui.py`, `skinmain.py <hero> <skin>`, `lari.py`, `kg.py`.
6. Rilis: naikkan versi di index.html, jalankan `python3 kage-blade/tools/mksw.py <versi>`, cek `node --check kage-blade/sw.js`, uji `uji/swnaik.py`.

## Gambar kecil dan sisa latar putih (sejak v1.73)

- `gambar/putih/kartu.py` membuat gambar kecil 220x175 dari pose berdiri (pose 0 lembar tarung), jadi toko, pilih ninja, cerita, dan bar nyawa selalu sama dengan ninja di pertarungan. Setiap hero baru wajib dibuatkan dengan cara yang sama.
- Titik wajah gambar kecil dicatat di `FCZ`, titik wajah gambar besar toko di `AFX` (keduanya di index.html). Hero atau skin baru harus ditambahkan ke dua daftar itu.
- `gambar/putih/bersih.py` (fungsi `hapus`) membuang latar putih yang terkurung di sela lengan dan kaki; `tepi.py` (`buang`, `bintik`) membuang pinggiran putih tipis. Pilih bagian putih lewat `lihat.py`, karena baju putih tidak boleh ikut terhapus.
- Potongan layar jurus pamungkas memakai gambar besar toko (`assets/shop/<id>.webp`), bukan potongan poster.

## Potong ulang skin dari lembar latar hitam dan warna rambut (sejak v1.74)

- Aturan: warna rambut skin mengikuti ninja aslinya (Hana hitam, Aria hijau tua, Kohaku oranye). Baju boleh jauh berbeda, rambut dan wajah tidak.
- `gambar/putih/kupas.py` memotong lembar mentah berlatar hitam (2576x1449): badan utuh, lubang di sela rambut dan tali bersih, cahaya pedang lembut. Yang perlu diisi untuk skin baru: `PD` (pangkal, ujung, dan jari-jari tiap pedang), `INTI` (satu titik di badan tiap pose), `GLOW` (rentang warna cahaya).
- `pas.py` / `pasr.py` / `pasc.py` mencocokkan skala dan letak dengan gambar lama, supaya data pose tidak berubah. Hasilnya di `r4.json`, `r4r.json`, `r4c.json`.
- `hana_r.py`, `aria_r.py`, `kohaku_r.py`, `lari_r.py` berisi poligon rambut tiap pose (0-6 tarung, 7 badan lari) dan tangga warnanya. `rambut.py` (`warnai`) memetakan terang-gelap lama ke warna baru.
- `pasang3.py` menulis semua gambar ketiga skin (strip tarung, badan lari, kartu kecil, gambar toko) dan `meta174.json` (data `SPF`).
- `tembus.py` mencari bagian badan yang tembus pandang. Jalankan setiap kali ada gambar baru; hasil "kulit" di file `_f` harus nol.
- Contoh skin tanpa ganti warna rambut: `yuki3.py` (Arctic Polaris, v1.75). Urutannya: `pas4.py <id> <folder lembar>`, isi `PD`, `INTI`, `GLOW`, `PROF` di `kupas.py`, `pasr.py <id>`, isi `PDR`, `TW`, `TI` di `lari3.py`, tepi kaki lewat `kaki4.py`, `pasc.py <cadangan> <id>`, lalu isi `SET` di `kartu3.py`.
