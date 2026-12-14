---
name: dicoding-understanding
description: "Explore requirements, user flows, and open questions. Pahami dulu task Dicoding, grooming kebutuhan, atau jelaskan apa yang diminta card dari PRD, Basecamp, dan diskusi. Fokus pada pengguna, alasan, batas, dan contoh perilaku sebelum desain teknis."
---

# Pahami card

## Project context

Use the language requested by the user. Treat “Vault” as the project notes folder identified by the user or repository instructions. Use available project standards, examples, and review notes. If a source is unavailable, identify what could not be verified. Honor repository requirements and keep private notes outside public artifacts. The bundled upstream texts are methodological references. Follow the scope and authorization rules in this skill.

## Dasar Superpowers dan penyesuaian Dicoding

Untuk memahami kebutuhan, gunakan bagian Look Before You Ask, Your First Message, dan Play It Back dari [brainstorming](references/upstream/brainstorming.md). Ambil hanya penggalian tujuan, konteks, contoh dan konfirmasi makna. Hentikan di kebutuhan. Jangan mengulang pertanyaan yang sudah dijawab atau memaksa panjang pesan.

Salinan upstream adalah referensi metode pada revisi yang ditautkan di akhir dokumen. Gunakan hanya bagian yang sesuai tahap. Aturan lokal di sini mengatur alur, visual, lokasi Vault, otorisasi, dan batas pekerjaan. Abaikan pemanggilan otomatis skill lain, skrip, server, worktree, staging, commit, publikasi, cleanup dan gerbang persetujuan upstream. Rujukan internal upstream bukan dependensi runtime. Jangan mengganti isi upstream dengan ringkasan ketika memperbarui versi. Bandingkan perubahan sumber dengan adaptasi lokal dan uji kembali.

## Ritme diskusi dan batas keputusan

Default “mulai dari understanding”, “pahami dulu” dan “lanjut understanding” adalah diskusi bertahap di chat, termasuk saat folder card sudah berisi understanding.md. Jangan membuat, menimpa atau memperbarui Markdown selama eksplorasi. Permintaan eksplisit menulis dokumen langsung tetap diutamakan.

- Mulai dengan tujuan, satu contoh dan batas card. Lanjutkan per topik mengikuti kebutuhan pengguna, dari alur utama ke aturan, kasus batas dan dependensi. Pakai sumber lengkap untuk menyiapkan jawaban, tetapi tampilkan hanya bagian yang sedang dibahas.
- Untuk sesi interaktif, beri ruang merespons setelah satu topik. Bila membantu, tawarkan satu arah lanjutan atau contoh lain. Hindari meminta persetujuan rutin atau meminta pengguna memutuskan kebijakan yang belum dikonfirmasi tim.
- Saat pengguna mengatakan “lanjut”, teruskan topik berikutnya tanpa mengulang pembukaan atau menyimpulkan diskusi selesai. Bila diminta membahas semua sekaligus, jawab lengkap di chat. Permintaan hasil lengkap saja tidak otomatis berarti menulis file.

Pada tahap ini pakai sumber bisnis. Jangan membuka pedoman engineering untuk membahas solusi. Untuk blind test gunakan hanya paket yang diizinkan, tanpa contoh spesifik dari hasil lama.

Mulai dengan satu kalimat tentang siapa yang terbantu, apa yang kini bisa dilakukan, dan kenapa penting. Gunakan bahasa sehari-hari sesuai pilihan pengguna. Untuk “pahami dulu”, berhenti setelah kebutuhan jelas. Jangan memilih solusi, class, schema, batas PR, atau mulai coding.

Periksa PRD, Basecamp beserta diskusi, dan Figma relevan dalam batas akses atau paket blind test. Jawaban yang sudah tersedia langsung dijelaskan. Bedakan perilaku yang tampak dari dugaan mekanisme internal. Jika bukti belum cukup, sebutkan dampaknya. Klarifikasi hanya kekosongan atau konflik material yang menghalangi pemahaman. Jangan menawarkan pemeriksaan sumber sebagai pilihan pengguna bila bisa dikerjakan sendiri.

## Baca sumber mentah

- Cocokkan judul, ID, dan konteks card. Cari PRD, salinan card dan diskusi terkait dalam catatan proyek. Baca isi DOCX termasuk tabel. Gunakan sumber langsung bila tersedia. Bedakan salinan Vault dari komentar terbaru yang benar-benar berhasil dibaca.
- Hubungkan user story lintas card dengan expected conditions dan impact. Periksa juga revisi desain atau keputusan tim yang mengubah makna. Plan lama memberi petunjuk, bukan bukti kesepakatan. Kutip singkat dengan tautan, bagian atau nomor US dekat klaim.
- Bedakan permintaan eksplisit, hasil diskusi, kesimpulan sementara, dan hal yang belum diputuskan. Jika sumber bertentangan, perlihatkan kedua konsekuensi dengan contoh. Catat ketidakpastian produk beserta dampaknya. Jangan meminta pengguna menebak kebijakan tim. Lanjutkan bagian yang bisa dipastikan.

## Bantu pembaca membayangkan hasil

Di chat, gunakan bahasa percakapan. Di understanding.md, rangkum kebutuhan secara netral. Tunjukkan siapa yang mengalami kendala, tindakan yang dibutuhkan dan hasil yang diharapkan. Bedakan kebutuhan yang sudah dikonfirmasi dari hal yang masih terbuka.

Ikuti satu orang atau objek dari keadaan awal ke aksi dan hasil. Jelaskan istilah bisnis saat pertama muncul. Perlihatkan jalur gagal atau batas yang mengubah hasil. Pilih visual ringkas sesuai kebutuhan. Pisahkan apa yang dilihat admin dan pengunjung. Tandai data ilustrasi.

Petakan apa yang masuk card ini, pekerjaan pihak lain, dan hal di luar cakupan. Ubah aturan penting menjadi contoh penerimaan yang bisa dicek tanpa membaca kode. Untuk pertanyaan pendek, jawab titik yang ditanya saja.

Setelah pengguna menutup tahap understanding atau meminta rangkuman di Vault, atau jika diminta langsung menulis dokumen, simpan atau perbarui `understanding.md` di folder eksekusi card yang benar dan tautkan sumbernya. Gunakan bagian singkat di catatan yang ada untuk pekerjaan kecil. Untuk diskusi, “nanya aja”, atau analisis tanpa edit, jawab di chat. Jangan timpa catatan pribadi atau mengubah dokumen sumber.


## Pemeriksaan internal

Cek pengguna, tujuan, situasi saat ini, hasil yang diharapkan, batas dan contoh kegagalan. Jangan bacakan checklist sebagai kuesioner. Bila istilah ambigu, tunjukkan satu situasi dengan dua kemungkinan hasil. Bedakan sumber resmi dan ilustrasi. Ringkas hasil diskusi saja di dokumen akhir, sekitar 2–4 menit baca, tanpa transkrip.

---

Adaptasi lokal [obra/superpowers](https://github.com/obra/superpowers/tree/522986dabe61efd8bee711a6ffe30df679cf6195/skills) dari brainstorming (penggalian kebutuhan). Lihat [lisensi MIT](LICENSE.superpowers). Tidak perlu memasang plugin upstream.
