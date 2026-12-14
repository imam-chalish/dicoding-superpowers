---
name: dicoding-writing-plans
description: "Split work into reviewable PRs and plan implementation. Bagi card Dicoding menjadi PR, buat roadmap, atau tulis dan revisi implementation plan detail per PR sebelum coding. Berlaku lintas Domain, Web, UI, database, integrasi, dan refactor."
---

# Rencanakan PR

## Project context

Use the language requested by the user. Treat “Vault” as the project notes folder identified by the user or repository instructions. Use available project standards, examples, and review notes. If a source is unavailable, identify what could not be verified. Honor repository requirements and keep private notes outside public artifacts. The bundled upstream texts are methodological references. Follow the scope and authorization rules in this skill.

## Dasar Superpowers dan penyesuaian Dicoding

Untuk plan PR gunakan [writing-plans lengkap](references/upstream/writing-plans.md) dari Scope Check sampai Self-Review sebagai dasar. Pertahankan peta file, ukuran task, constraint lintas task, risiko, kontrak, assertion dan verifikasi. Bagian commit menjadi usulan batas commit. Pada roadmap gunakan pemeriksaan scope dan aturan pembagian di bawah. Audit Dicoding berlaku juga untuk roadmap dan revisi. Jangan menyalin bagian desain yang sudah jelas ke tiap task.

Salinan upstream adalah referensi metode pada revisi yang ditautkan di akhir dokumen. Gunakan hanya bagian yang sesuai tahap. Aturan lokal di sini mengatur alur, visual, lokasi Vault, otorisasi, dan batas pekerjaan. Abaikan pemanggilan otomatis skill lain, skrip, server, worktree, staging, commit, publikasi, cleanup dan gerbang persetujuan upstream. Rujukan internal upstream bukan dependensi runtime. Jangan mengganti isi upstream dengan ringkasan ketika memperbarui versi. Bandingkan perubahan sumber dengan adaptasi lokal dan uji kembali.

## Ritme diskusi dan batas keputusan

Saring sebelum bertanya. Periksa keputusan pengguna, PRD, Basecamp dan komentar, Figma relevan serta guideline, pola kode beserta test dan indeks review yang berlaku dalam batas akses uji. Lakukan pemeriksaan sendiri. Bedakan fakta bisnis, perilaku visual, dan keputusan internal. Jangan simpulkan struktur penyimpanan dari layout. Bila sumber bertentangan atau kurang, klarifikasi hanya dampak material yang masih menghalangi pekerjaan.

Terapkan otomatis ketentuan yang jelas, pilihan rutin dan solusi yang jelas unggul untuk konteks ini. Jelaskan singkat alasan pilihan penting tanpa meminta konfirmasi. Diskusikan arsitektur hanya jika setelah penyaringan masih ada minimal dua pendekatan layak, tidak ada pemenang jelas, konsekuensi signifikan dan preferensi pengguna benar-benar menentukan pilihan. Jika sudah didelegasikan, rekomendasikan dan lanjut. Nol pertanyaan sah. Jangan jadikan pencarian sumber atau melanjutkan proses sebagai opsi arsitektur. Aturan otorisasi tindakan tetap berlaku.

Mulai dari peta PR dan satu alur yang mudah dibayangkan. Tampilkan rekomendasi pembagian secara langsung. Jangan membuka ulang keputusan spec. Untuk diskusi interaktif, bahas satu bagian sesuai kebutuhan. Kembalikan hanya pilihan arsitektur yang material dan belum terjawab ke diskusi desain. Jangan mengubah kebijakan produk sendiri.

Saat menulis Markdown, dahulukan visual struktur, alur dan hasil. Pertahankan detail checklist yang dibutuhkan implementer dalam callout Obsidian terlipat seperti `> [!example]- Kontrak dan assertion`. Awali semua baris isi dengan > termasuk baris kosong dan pagar kode. Pastikan dependensi, risiko dan blocker tetap terlihat di luar lipatan. Jangan mengirim ulang seluruh dokumen di chat.

Ikuti cakupan pengguna. Roadmap saja cukup sampai pembagian PR. Untuk plan satu PR, fokus pada PR tersebut. Jangan mengedit kode, menjalankan implementasi, atau memindahkan dokumen lama. Untuk pertanyaan tanpa permintaan menulis dokumen, jawab di chat.

## Pijak rancangan pada bukti

Untuk satu test lokal, batasi eksplorasi dan referensi pada perilaku serta review yang relevan. Sertakan contoh assertion konkret meski plan pendek. Untuk roadmap dan plan PR, termasuk revisi, ikuti langkah berikut.

Temukan folder card dalam catatan proyek dan checkout target. Baca kebutuhan, spec, kontrak, pedoman repo, standar pengujian dan catatan review lintas fitur yang tersedia. Telusuri implementasi dan test acuan yang benar-benar mirip. Periksa base, file existing serta komentar review lintas stack. Tandai API usulan, file existing dan dependensi yang belum merge secara berbeda.

Jika spec belum ada gunakan keputusan yang tersedia. Catat sebagai keputusan terbuka hanya pilihan yang lolos penyaringan di atas. Detailkan bagian yang tidak bergantung padanya. Jangan menciptakan keputusan tim.

## Analisis kompleksitas sebelum memilih struktur

Mulai dari hasil yang diminta dan kontrak yang tersedia. Telusuri satu alur normal dan variasi yang mengubah keputusan. Untuk tiap variasi penting, tentukan siapa menyimpan data, kapan data berubah, apa yang terjadi jika aksi terputus atau bertumpuk, dan bukti yang diperlukan. Turunkan batas modul, file dan PR dari hasil ini. Gunakan [panduan analisis](references/implementation-plan.md#analisis-kompleksitas) sesuai risiko.

Pisahkan kebutuhan bersumber, konsekuensi teknis dan usulan. Uji setiap tambahan dengan menanyakan perilaku apa yang rusak bila dihilangkan. Bila tidak ada alasan konkret, sederhanakan. Pertahankan hasil ringkas di pratinjau dan taruh detail pengujian dalam lipatan.

Pada blind test, tetapkan sumber dan revisi acuan sebelum eksplorasi. Kecualikan solusi target, turunannya, review atas solusi itu dan dokumen yang membocorkan jawabannya. Aturan ini juga berlaku untuk pencarian contoh dan indeks. Jika solusi sudah terlihat di konteks, nyatakan keterbatasannya. Turunkan keputusan dari bukti yang diizinkan dan tandai asumsi. Pisahkan perbandingan pasca-uji dari rancangan. Ukur cakupan perilaku dan keputusan yang masih harus ditebak, tanpa menargetkan kesamaan file, jumlah baris atau pendekatan dengan implementasi akhir.

## Tentukan batas PR dari sudut reviewer

Sebelum membagi pekerjaan, cari PR sejenis yang sudah merge ke base acuan. Periksa isi diff, test dan urutan dependensi dari Git atau GitHub. Tautkan contoh yang paling relevan dan jelaskan pola yang bisa ditiru. Saat blind test, gunakan hanya bukti yang diizinkan pada tanggal acuan. Jika riwayat tidak tersedia, tandai pembagian sebagai usulan berdasarkan snapshot.

- Mulai dari Domain → Web → UI bila sesuai pola fitur sejenis. Sertakan file lintas layer yang dibutuhkan untuk membuktikan satu perilaku. Jangan memaksakan jumlah PR atau memisahkan test dari perubahan yang dibuktikannya.
- Tulis satu pertanyaan utama reviewer per PR dan bukti untuk menjawabnya. Jika reviewer perlu menilai beberapa keputusan independen, pisahkan menurut operasi bisnis atau alur yang bisa diuji dan diterima sendiri. Gabungkan potongan yang hanya menghasilkan kerangka tanpa perilaku yang bisa diperiksa.
- Nilai kompleksitas aturan, risiko regresi, dependensi, kontrak bersama dan perkiraan file. Bedakan source, test dan output build. Jangan memakai ambang jumlah file atau baris yang kaku. Hindari PR perantara yang merusak build atau membuka alur setengah jadi.
- Pilih otomatis pembagian paling jelas dan jelaskan alasannya singkat. Diskusikan hanya trade-off signifikan yang lolos penyaringan keputusan. Setelah peta file dan test tersedia, evaluasi ulang batas PR sesuai checklist plan.

## Pilih ukuran dokumen

- Roadmap `plan.md` pada card memuat hasil akhir, satu tujuan yang bisa diuji per PR, urutan, base, dependensi dan apa yang bisa berjalan paralel. Tautkan understanding, spec dan plan PR. Tentukan batas menurut perilaku, risiko, dan kemudahan review.
- Detailkan PR terdekat sesuai permintaan. Pertahankan path plan PR yang sudah ada. Untuk PR substansial baru gunakan `pr/<nomor-nama>/plan.md`. PR berikutnya cukup garis besar sampai kontrak pendahulunya stabil. Untuk perubahan kecil satu plan cukup. Simpan task sebagai bagian plan kecuali butuh handoff terpisah.
- Jika kontrak berubah, jelaskan bagian plan yang terdampak. Pertahankan keputusan lama yang masih berlaku dan catatan pengguna.

## Buat implementasi bisa direview sebelum coding

Tulis plan sebagai ringkasan diff yang akan diimplementasikan. Gunakan bahasa netral, judul deskriptif dan nama file konkret. Hindari sapaan, pertanyaan retoris, tutorial, pengantar konsep dan narasi perjalanan pengguna. Penjelasan belajar tetap tersedia di chat bila diminta.

Tampilkan tujuan dan batas PR, struktur perubahan, bentuk data atau cuplikan kontrak, serta perilaku penting. Tunjukkan contoh sebelum dan sesudah jika membantu. Pilih satu bentuk penyajian per informasi. Tautkan alasan desain yang sudah ada di spec. Biarkan dependensi dan keputusan terbuka terlihat.

Untuk tiap PR substansial, tulis **satu plan dengan dua bagian**. Di awal, tampilkan pratinjau perubahan yang bisa dibaca seperti meninjau diff sebelum coding. Setelahnya, pertahankan peta file dan checklist eksekusi Superpowers dengan detail teknis terlipat. Sediakan tautan untuk melompat ke langkah kerja. Pada revisi, pertahankan checklist, status dan catatan pengguna yang masih berlaku.

Pratinjau harus memperlihatkan isi dan perilaku yang berubah. Pohon nama file saja belum cukup. Contohnya, tampilkan isi VO dan enum beserta nilai aktualnya, atau skema tabel dan perubahan row. Pilih visual sesuai masalah mengikuti [panduan pratinjau](references/implementation-plan.md#pratinjau-perubahan). Untuk perubahan kecil, cukup satu contoh yang menjelaskan hasil. Roadmap tetap ringkas.

Gunakan contoh nilai yang konsisten. Ambil inspirasi visual. Pertahankan format ringkas saat menerapkan pemeriksaan berikut. Taruh rincian teknis di lipatan tugas terkait.

1. Petakan file utama dengan path relatif akurat dan tindakan buat, ubah, gunakan ulang, atau hapus bila dibutuhkan. Jelaskan isinya, pemanggil, dan alasan pemisahan. Sertakan test dan file pendamping seperti route, terjemahan, migration, type atau export yang relevan. Tautkan contoh existing beserta barisnya.
2. Perlihatkan kontrak yang menghubungkan file. Untuk Domain tunjukkan isi objek dan batas validasi. Untuk Web telusuri caller, transaksi, mapping, dan rollback. Untuk data tunjukkan constraint, migrasi data lama dan akibat konflik. Untuk UI tunjukkan wireframe, pemilik state sementara dan permanen, payload serta respons. Untuk integrasi jelaskan perilaku saat timeout atau pengiriman ulang bila relevan. Pilih yang mengubah keputusan.
3. Pecah pekerjaan menjadi hasil kecil yang dapat diuji dan direview mandiri. Untuk setiap task jelaskan apa yang dikonsumsi dan dihasilkan, file terkait lewat peta tadi, contoh signature atau payload dan perilaku saat gagal. Pisahkan snapshot aktual dari usulan. Hindari menulis seluruh implementasi dua kali.
4. Rencanakan bukti. Sebut test dan fixture konkret, hal yang seharusnya gagal sebelum perubahan, implementasi minimum, hasil setelahnya, dan command terverifikasi dari repo. Bedakan observasi mock, database, dan browser. Gunakan regresi yang sesuai untuk refactor yang sudah hijau. Usulkan batas commit terpisah dari ukuran task.
5. Hubungkan pelajaran review relevan dengan file dan pemeriksaan spesifik. Periksa balik bahwa setiap aturan penting punya pemilik dan cara verifikasi, setiap output cocok dengan input berikutnya, serta tidak ada langkah samar seperti “integrasikan nanti” pada PR aktif. Tandai yang masih terblokir. Jangan melaporkan tes rencana sebagai sudah dijalankan.

## Audit Dicoding sebelum menyerahkan roadmap atau plan

Setelah menyusun roadmap atau menyelesaikan Self-Review Superpowers, cocokkan hasil aktual dengan standar dan indeks yang dibaca. Lakukan juga saat revisi. Gunakan pedoman repo yang berlaku pada base acuan bila contoh lama berbeda. Bila sumber tidak tersedia, sebutkan batas verifikasinya.

1. Telusuri setiap PR dari perilaku ke pemilik, input, keluaran dan bukti. Cocokkan penamaan, akses, batas VO dan aggregate, mapping eksplisit, serta kontrak lintas PR dengan pelajaran review yang relevan. Tautkan pelajaran pada keputusan konkret.
2. Periksa setiap skenario terhadap pembagian test di standar dan catatan review terkait, termasuk GET di PR UI. Mulai dari satu integration happy path per operasi. Gabungkan assertion terkait. Pindahkan penolakan ke unit pemilik keputusan dan keadaan tampilan ke page test. Periksa apakah Specification benar-benar mengambil keputusan dan apakah alur Repository sudah membuktikan lookup hingga save.
3. Tambahkan integration gagal hanya atas permintaan reviewer atau kebutuhan khusus yang disepakati. Jika bukti memerlukan database nyata, jelaskan batas unit test dan catat cara verifikasi terpisah. Pertahankan cakupan perilaku saat memindahkan tes.
4. Perbaiki konflik langsung dalam dokumen yang diminta. Cek ulang ringkasan, task, perintah, nama tes, Tested at dan handoff. Laporkan konflik di luar scope tanpa mengubah dokumen lain. Cukup tunjukkan pemilik bukti dan pengecualian yang relevan di hasil akhir.

5. Baca plan dengan semua callout terlipat. Pastikan pembaca bisa menjelaskan tujuan PR, bentuk perubahan serta satu hasil atau kegagalan. Cocokkan pratinjau dengan kontrak, fixture, assertion dan spec. Jika keputusan lintas PR hanya ada di task, selaraskan spec bila termasuk cakupan atau laporkan usulan koreksinya. Jangan menjadikan contoh visual sebagai persyaratan baru.

## Panduan per PR

Untuk membuat atau merevisi plan implementasi substansial, baca [template dan checklist Superpowers](references/implementation-plan.md) sebelum menulis. Gunakan untuk task aktif, termasuk kontrak eksplisit, contoh assertion dan self-review terhadap spec. Untuk roadmap saja cukup ringkasan per PR. Gunakan bahasa pilihan pengguna, kode sesuai repo dan diagram yang memperlihatkan keputusan.

---

Adaptasi lokal [obra/superpowers](https://github.com/obra/superpowers/tree/522986dabe61efd8bee711a6ffe30df679cf6195/skills) dari writing-plans. Lihat [lisensi MIT](LICENSE.superpowers). Tidak perlu memasang plugin upstream.
