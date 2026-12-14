# Dari diskusi ke spec yang dapat dipakai tanpa chat

Ikuti The Written Design dari [Superpowers](upstream/brainstorming.md). Sesuaikan kedalaman dengan risiko. Untuk perubahan kecil boleh gabungkan bagian. Untuk fitur lintas layer, buat pembaca dapat menjawab hal berikut tanpa menebak.

1. **Konteks dan tujuan.** Siapa, masalah saat ini, alasan perubahan dan hasil yang bisa diamati. Tautkan card, PRD beserta US, frame atau komentar yang mengunci perilaku. Jelaskan batas snapshot.
2. **Batas.** Pisahkan pekerjaan yang ditunda (non-goals) dari hasil yang tidak boleh terjadi (anti-goals). Sebut pemilik alur lain bila diketahui.
3. **Aturan dan batasan.** Bedakan fakta dari sumber, keputusan pengguna, rekomendasi teknis, serta hal terbuka. Cantumkan nilai, akses, constraint dan dependency yang menentukan rancangan.
4. **Alternatif.** Untuk pilihan material, tulis masalah, opsi layak, alasan pilihan dan konsekuensi. Cukup beri bukti untuk default yang jelas. Jangan menyodorkan pilihan semu.
5. **Rancangan.** Tunjukkan siapa memiliki aturan, identitas dan relasi data, input/output utama, alur pemanggil, penyimpanan dan transaksi, state UI atau integrasi bila relevan. Bedakan contoh usulan dari kode existing. Gunakan satu visual struktur dan jejak perilaku jika keduanya menjelaskan hal berbeda. Tetap ringkas, pindahkan detail sekunder ke lipatan Obsidian.
6. **Bukti perilaku.** Telusuri satu contoh sukses dan kegagalan yang paling berisiko. Nyatakan data yang berubah dan tetap utuh, serta apa yang dilihat pengguna. Pastikan setiap anti-goal punya contoh pemeriksaan.
7. **Batas kebebasan implementer.** Bedakan detail yang bebas diputuskan, pertanyaan produk dan dampak yang terblokir. Daftar seluruh file, command dan langkah TDD masuk plan.

## Bisakah pembaca memahami alur hanya dari spec?

Telusuri satu contoh dari awal sampai hasilnya bisa dilihat kembali. Pilih pemeriksaan berikut sesuai fitur. Gabungkan kasus serupa agar dokumen mudah dipindai.

- **Awal dan perubahan.** Perlihatkan input paling sedikit yang sah, nilai yang ditentukan sistem dan keadaan awal. Bedakan aturan saat membuat, mengedit, menerbitkan atau membatalkan. Tunjukkan arti field yang hilang, null atau daftar kosong bila dampaknya berbeda.
- **Kombinasi aturan.** Gunakan matriks kecil untuk flag atau izin yang saling memengaruhi. Pisahkan syarat melakukan aksi, dampak pada data dan hasil yang dilihat tiap peran. Jangan mengisi celah sumber dengan asumsi.
- **Asal nilai.** Perlihatkan mana yang berasal dari sesi, route, form dan data tersimpan. Bedakan identitas, posisi dan versi. Jelaskan apa yang dipertahankan, diganti atau dimuat ulang setelah sukses dan setelah gagal.
- **Keputusan lintas PR.** Untuk setiap keputusan material dalam plan, temukan padanannya dalam spec. Catat alasan, konsekuensi, status dan sumber. Jika pengguna sudah menjawab pertanyaan terbuka, perbarui juga contoh dan daftar pertanyaan. Simpan detail file, signature dan langkah tes di plan PR.
- **Konsistensi contoh.** Ikuti nilai yang sama sepanjang alur. Jika memakai fixture terpisah, jelaskan titik awalnya agar pembaca tidak salah mengartikan perubahan ID, status atau versi.

## Builder check

Untuk spec besar gunakan [prompt pemeriksa](upstream/builder-check-prompt.md) dengan reviewer baca saja bila diizinkan dan bermanfaat, atau periksa sendiri tanpa konteks chat. Kelompokkan hasil sesuai prosedur upstream.

- Sudah terjawab sumber atau diskusi → masukkan jawabannya beserta rujukan.
- Detail kecil atau pilihan jelas → putuskan, jelaskan asumsi yang berdampak.
- Hanya pemilik keputusan bisa menjawab → catat dampaknya dan prioritaskan pertanyaan yang material sesuai filter lokal. Jangan menunda seluruh rancangan demi detail yang dapat dipisahkan.

Perbaiki kontradiksi antara diagram, kontrak dan alur gagal. Tautkan plan terkait, sebut perbedaan yang belum diselaraskan. Jangan mengklaim draf disetujui atau implementasi teruji.
