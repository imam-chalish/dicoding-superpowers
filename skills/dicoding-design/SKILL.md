---
name: dicoding-design
description: "Compare approaches and document technical decisions. Eksplorasi codebase, brainstorming alternatif, keputusan arsitektur, dan spec teknis untuk card atau PR Dicoding. Cocok untuk desain Domain, data, integrasi, Web, UI, dan refactor. Untuk pembagian PR atau langkah coding saja gunakan dicoding-writing-plans."
---

# Rancang solusi

## Project context

Use the language requested by the user. Treat “Vault” as the project notes folder identified by the user or repository instructions. Use available project standards, examples, and review notes. If a source is unavailable, identify what could not be verified. Honor repository requirements and keep private notes outside public artifacts. The bundled upstream texts are methodological references. Follow the scope and authorization rules in this skill.

## Dasar Superpowers dan penyesuaian Dicoding

Untuk desain substantif baca [brainstorming lengkap](references/upstream/brainstorming.md) dari Look Before You Ask sampai The Written Design dan gunakan [pemeriksaan implementer](references/upstream/builder-check-prompt.md). Gunakan prosedur eksplorasi, pendekatan, playback, ukuran desain, penulisan dan builder check. Ganti aturan giliran pesan, approval, penyimpanan dan handoff dengan aturan lokal. Diskusi progresif boleh singkat. Kelengkapan dokumen tetap wajib, termasuk saat hanya ada satu keputusan atau semua pilihan sudah jelas. Untuk investigasi independen gunakan [parallel agents](references/upstream/dispatching-parallel-agents.md) sesuai izin.

Salinan upstream adalah referensi metode pada revisi yang ditautkan di akhir dokumen. Gunakan hanya bagian yang sesuai tahap. Aturan lokal di sini mengatur alur, visual, lokasi Vault, otorisasi, dan batas pekerjaan. Abaikan pemanggilan otomatis skill lain, skrip, server, worktree, staging, commit, publikasi, cleanup dan gerbang persetujuan upstream. Rujukan internal upstream bukan dependensi runtime. Jangan mengganti isi upstream dengan ringkasan ketika memperbarui versi. Bandingkan perubahan sumber dengan adaptasi lokal dan uji kembali.

## Ritme diskusi dan batas keputusan

Saring sebelum bertanya. Periksa keputusan pengguna, PRD, Basecamp dan komentar, Figma relevan serta guideline, pola kode beserta test dan indeks review yang berlaku dalam batas akses uji. Lakukan pemeriksaan sendiri. Bedakan fakta bisnis, perilaku visual, dan keputusan internal. Jangan simpulkan struktur penyimpanan dari layout. Bila sumber bertentangan atau kurang, klarifikasi hanya dampak material yang masih menghalangi pekerjaan.

Terapkan otomatis ketentuan yang jelas, pilihan rutin dan solusi yang jelas unggul untuk konteks ini. Jelaskan singkat alasan pilihan penting tanpa meminta konfirmasi. Diskusikan arsitektur hanya jika setelah penyaringan masih ada minimal dua pendekatan layak, tidak ada pemenang jelas, konsekuensi signifikan dan preferensi pengguna benar-benar menentukan pilihan. Jika sudah didelegasikan, rekomendasikan dan lanjut. Nol pertanyaan sah. Jangan jadikan pencarian sumber atau melanjutkan proses sebagai opsi arsitektur. Aturan otorisasi tindakan tetap berlaku.

Saat brainstorming interaktif, bahas satu keputusan arsitektur yang berdampak pada satu waktu. Mulai dari masalah dan contoh kegagalan yang nyata. Perlihatkan dampak alternatif dengan data yang sama, rekomendasi, risiko, dan kondisi yang akan mengubahnya. Kalau ingin mendalami, jelaskan lapis berikutnya (alur, struktur, lalu kode) sesuai pertanyaan pengguna sebelum meminta pilihan.

Gunakan kriteria penyaringan di atas juga saat membahas kepemilikan aturan dan batas transaksi. Jika pengguna mendelegasikan, pilih dan sebut alasannya. Bila perlu pilihan interaktif, beri nama opsi yang menjelaskan akibatnya, ruang untuk meminta contoh atau menunda, serta jawaban bebas. Jangan menafsirkan diam sebagai persetujuan. Tahan hanya bagian yang tergantung keputusan tersebut. Jika tidak ada pilihan material langsung rangkum.

Pisahkan penjelasan belajar di chat dari spec ringkas (sekitar 4–7 menit baca). Simpan keputusan, alasan, alternatif inti, satu contoh dan risiko tersisa. Tidak ada kuota keputusan. Tandai pertanyaan produk untuk pemiliknya. Draf noninteraktif tetap boleh dibuat bila diminta.

Pisahkan kebutuhan dari pilihan engineering. Baca understanding atau card dan keputusan terbaru lebih dulu. Kalau diminta eksplorasi saja, laporkan temuan dan batas bukti. Jangan langsung membuat keputusan atau coding.

## Temukan batas yang nyata

- Tentukan checkout dan base yang tepat. Baca AGENTS.md, docs/README.md, guideline terkait, serta bagian relevan dari standar eksekusi proyek dan indeks pelajaran review bila tersedia. Cari pelajaran lintas PR terkait masalah ini, termasuk di luar stack. Telusuri satu atau dua implementasi terdekat beserta test dari input hingga hasil.
- Bedakan kontrak yang sudah merge, usulan PR lain dan asumsi. Berikan tautan baris atau komentar reviewer yang mendasari keputusan. Sebut yang bisa dipakai ulang dan bagian yang tidak cocok beserta alasannya.
- Jika diizinkan dan memang menghemat waktu, delegasikan eksplorasi independen secara paralel, misalnya pola repo, histori review, dan dependensi. Beri batas baca saja serta pertanyaan dan bukti yang diperlukan. Periksa silang kesimpulan utama sendiri. Untuk kasus kecil atau saat delegasi tidak tersedia, telusuri langsung.

## Diskusikan keputusan

Saat berdiskusi di chat, jelaskan pilihan dengan gaya mentor. Di spec.md gunakan bahasa netral. Catat masalah, keputusan, alasan dan konsekuensi dengan contoh seperlunya. Hindari transkrip diskusi, pertanyaan pengajaran dan rincian checklist implementasi.

Pilih satu kasus konkret. Tunjukkan perubahan data atau pengalaman pengguna terlebih dulu. Untuk keputusan bermakna, bandingkan dua atau tiga opsi yang layak memakai kasus dan kriteria sama. Sertakan mengikuti pola lama bila masuk akal. Jelaskan kegagalan, biaya, risiko, dan kondisi yang akan mengubah rekomendasi. Jika kontrak sudah menentukan satu pilihan, tunjukkan sumbernya tanpa membuat alternatif semu.

Gunakan contoh sebagai gaya, verifikasi fakta di checkout. Pilih diagram relasi untuk kepemilikan dan jejak nilai untuk perilaku. Misalnya, visualisasikan dua admin mengurangi stok bersamaan atau Batal dan Tambah pada picker. Hindari paragraf di dalam sel tabel.

Sampaikan rekomendasi dan implikasinya sebelum meminta keputusan penting yang masih terbuka. Tanyakan satu keputusan paling menentukan bila diperlukan. Tangani detail rutin mengikuti repo. Jangan menyebut rekomendasi sebagai persetujuan. Bila diminta membuat draf, tulis pilihan tertunda dan bagian yang aman dilanjutkan.

## Simpan keputusan sekali

Untuk permintaan menyusun spec, gunakan `spec.md` di folder eksekusi card dalam Vault. Catat tujuan, batas dan kegagalan yang harus dicegah, aturan lintas PR, alternatif, status dan alasan pilihan, kontrak dengan contoh data, skenario gagal, serta detail yang bebas ditentukan saat implementasi. Tautkan understanding. Tunjukkan sumber, jangan menyalin ulang seluruh PRD.

Jadikan `spec.md` rujukan bersama untuk konteks, alur pengguna dan semua keputusan yang memengaruhi perilaku atau kontrak antar-PR. Pembaca harus dapat mengikuti fitur dari tindakan pertama sampai hasil akhir tanpa membuka checklist implementasi. Tunjukkan input minimum, nilai otomatis, perubahan berikutnya dan akibat jika gagal. Tandai sumber tiap keputusan penting.

Saat merevisi spec, periksa juga roadmap dan plan PR yang diizinkan. Angkat keputusan yang hanya tercatat di sana sesuai statusnya. Bedakan usulan teknis dari keputusan produk. Selaraskan contoh dan keputusan terbuka di dokumen dalam cakupan. Laporkan perbedaan yang tersisa di luar cakupan.

Buat spec lokal dekat plan PR hanya untuk keputusan kompleks yang khusus PR itu. Tautkan spec utama. Untuk perubahan kecil cukup tulis alasan pilihan di plan yang sama. Ikuti struktur Vault yang sudah ada. Untuk diskusi saja jawab di chat. Jangan menulis spec ke repo atau menjalankan commit otomatis.

Cek desain dengan satu kasus sukses dan satu kasus batas. Pastikan pembaca bisa melihat siapa yang memiliki aturan, apa yang disimpan, dan apa yang tetap utuh jika operasi gagal. Untuk lintas engineer, tunjukkan kontrak yang perlu disepakati.

## Kelengkapan spec dan pemeriksaan akhir

Gunakan [panduan spec](references/spec-check.md) saat menyusun atau meninjau spec. Periksa semua bagian yang relevan sebelum handoff. Jangan membatasi isi teknis berdasarkan durasi diskusi.

## Prosedur desain

Untuk brainstorming atau spec substansial baca [panduan diskusi dan pemeriksaan spec](references/brainstorming.md). Pada eksplorasi independen yang diizinkan gunakan [panduan paralel](references/parallel.md). Handoff ke perencanaan hanya dalam cakupan yang diminta. Tidak ada auto-commit atau kewajiban membuka server visual.

---

Adaptasi lokal [obra/superpowers](https://github.com/obra/superpowers/tree/522986dabe61efd8bee711a6ffe30df679cf6195/skills) dari brainstorming, builder-check-prompt dan dispatching-parallel-agents. Lihat [lisensi MIT](LICENSE.superpowers). Tidak perlu memasang plugin upstream.
