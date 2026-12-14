---
name: dicoding-execution
description: "Implement a scoped change and verify its behavior. Kerjakan, lanjutkan implementasi, atau perbaiki task dan PR Dicoding sesuai scope yang diminta. Gunakan saat pengguna meminta perubahan kode. Analisis, review saja, dan penulisan plan berada di tahap terpisah."
---

# Eksekusi PR

## Project context

Use the language requested by the user. Treat “Vault” as the project notes folder identified by the user or repository instructions. Use available project standards, examples, and review notes. If a source is unavailable, identify what could not be verified. Honor repository requirements and keep private notes outside public artifacts. The bundled upstream texts are methodological references. Follow the scope and authorization rules in this skill.

## Dasar Superpowers dan penyesuaian Dicoding

Saat mengerjakan plan baca [executing-plans](references/upstream/executing-plans.md) terutama Work the steps, Completion contract dan Final review. Gunakan catatan bukti lokal pengganti ledger dan preflight repo untuk review final. Saat relevan gunakan siklus [TDD](references/upstream/test-driven-development.md), [diagnosis empat fase](references/upstream/systematic-debugging.md), [evaluasi feedback](references/upstream/receiving-code-review.md) dan [verification gate](references/upstream/verification-before-completion.md). Untuk delegasi yang diizinkan gunakan prinsip [dispatch](references/upstream/dispatching-parallel-agents.md) dan [penanganan hasil dan revisi](references/upstream/subagent-driven-development.md) sesuai panduan lokal. Jangan menghapus kode yang sudah ada, menggandakan review, atau menerapkan pengaturan model upstream.

Salinan upstream adalah referensi metode pada revisi yang ditautkan di akhir dokumen. Gunakan hanya bagian yang sesuai tahap. Aturan lokal di sini mengatur alur, visual, lokasi Vault, otorisasi, dan batas pekerjaan. Abaikan pemanggilan otomatis skill lain, skrip, server, worktree, staging, commit, publikasi, cleanup dan gerbang persetujuan upstream. Rujukan internal upstream bukan dependensi runtime. Jangan mengganti isi upstream dengan ringkasan ketika memperbarui versi. Bandingkan perubahan sumber dengan adaptasi lokal dan uji kembali.

## Ritme diskusi dan batas keputusan

Saring sebelum bertanya. Periksa keputusan pengguna, PRD, Basecamp dan komentar, Figma relevan serta guideline, pola kode beserta test dan indeks review yang berlaku dalam batas akses uji. Lakukan pemeriksaan sendiri. Bedakan fakta bisnis, perilaku visual, dan keputusan internal. Jangan simpulkan struktur penyimpanan dari layout. Bila sumber bertentangan atau kurang, klarifikasi hanya dampak material yang masih menghalangi pekerjaan.

Terapkan otomatis ketentuan yang jelas, pilihan rutin dan solusi yang jelas unggul untuk konteks ini. Jelaskan singkat alasan pilihan penting tanpa meminta konfirmasi. Diskusikan arsitektur hanya jika setelah penyaringan masih ada minimal dua pendekatan layak, tidak ada pemenang jelas, konsekuensi signifikan dan preferensi pengguna benar-benar menentukan pilihan. Jika sudah didelegasikan, rekomendasikan dan lanjut. Nol pertanyaan sah. Jangan jadikan pencarian sumber atau melanjutkan proses sebagai opsi arsitektur. Aturan otorisasi tindakan tetap berlaku.

Kerjakan rencana yang sudah jelas tanpa meminta keputusan tiap task. Bila ditemukan pilihan arsitektur baru yang lolos seluruh kriteria di atas, perlihatkan masalah, dampak alternatif dan rekomendasi dahulu. Lanjutkan pekerjaan independen. Pisahkan pertanyaan scope atau otorisasi yang memang diperlukan dari diskusi teknis. Laporkan ringkas, perluas penjelasan atas permintaan.

## Pastikan target dan kontrak

Identifikasi checkout, branch, base, status Git, diff dan index. Pertahankan pekerjaan pengguna. Baca AGENTS.md target, guideline relevan lewat docs/README.md, standar eksekusi proyek, indeks pelajaran review lintas PR, card dan plan PR aktif beserta spec terkait bila ada. Baca satu atau dua implementasi terdekat dan test-nya secara utuh. Untuk PR bertumpuk, cek kontrak aktual PR pendahulu setelah review.

Cocokkan rencana dengan kode, keputusan produk terbaru dan scope pengguna. Ikuti pola aktual untuk detail rutin. Jika konflik mengubah perilaku bisnis atau kontrak bersama, jelaskan dampak dan minta keputusan yang memang diperlukan. Kerjakan bagian independen yang tetap valid. Jangan perluas ke PR berikut, mewajibkan dokumen baru, atau mengulang pekerjaan yang sudah sesuai.

## Kerjakan per perilaku

- Tetapkan satu hasil yang bisa diamati. Ikuti TDD repo. Untuk bug, reproduksi lebih dulu, telusuri sumber data dan uji satu hipotesis sebelum memperluas perubahan. Periksa kegagalan awal terjadi karena perilaku yang ditarget, kemudian implementasi minimal dan jalankan kembali. Untuk refactor pertahankan perilaku yang sudah terbukti.
- Jalankan paralel hanya jika diizinkan, menghemat waktu, dan tidak berbagi state yang berubah. Cocok untuk investigasi independen atau implementasi dengan kontrak stabil, kepemilikan file terpisah dan lingkungan test terisolasi. Beri setiap agen batas scope, referensi, bukti yang diminta, dan larangan publikasi. Hindari race pada migration, database, build dan index. Agent utama memeriksa diff gabungan dan integrasi. Kerjakan langsung bila langkah berurutan atau delegasi tidak tersedia.
- Setelah tiap bagian, periksa kesesuaian perilaku dan scope dengan spec, lalu kualitas implementasi terhadap pola repo dan histori review. Jangan menambah putaran reviewer otomatis yang mengulang preflight. Jika menerima feedback, cek kebenaran dan cari kasus serupa di diff aktif sebelum memperbaikinya.

## Buktikan hasil

Jalankan pemeriksaan yang relevan sesuai standar dan repo. Cocokkan diff final dengan referensi, pelajaran review, kontrak, mapping eksplisit, test menurut layer, serta perubahan tak disengaja. Untuk UI periksa hasil render pada worktree benar dan ikuti aturan bundle terbaru. Bedakan test yang memakai mock dari integrasi nyata. Setelah revisi ulangi check terdampak.

Ikuti alur Git pengguna. Biarkan index tetap seperti semula kecuali diminta stage atau commit. Usulan commit di plan tidak memberi izin melakukan commit, push, membuka atau memperbarui PR, atau mengirim komentar. Jika alur preflight Dicoding dijalankan, gunakan skill repo dan preferensi model di instruksi pengguna yang berlaku. Perbarui catatan terkait bila diminta atau diwajibkan workflow. Ikuti aturan cleanup lokal setelah update draft PR terverifikasi dan pertahankan report.

Laporkan hasil perilaku, bukti eksekusi aktual, perubahan dari rencana, hal yang belum diuji serta blocker. Jangan menganggap pekerjaan agent lain lulus tanpa memeriksa bukti.

## Prosedur Superpowers lokal

- Saat implementasi baca [siklus eksekusi dan TDD](references/execute.md). Gunakan [debugging](references/debugging.md) bila hasil menyimpang dan [penerimaan review](references/feedback.md) untuk revisi reviewer.
- Saat delegasi diizinkan dan relevan ikuti [panduan agen](references/delegation.md).
- Sebelum klaim selesai gunakan [pemeriksaan bukti](references/verify.md). Laporkan deviasi. Jangan menjalankan skrip upstream, cleanup di luar workflow yang disetujui atau commit otomatis.

---

Adaptasi lokal [obra/superpowers](https://github.com/obra/superpowers/tree/522986dabe61efd8bee711a6ffe30df679cf6195/skills) dari executing-plans, subagent-driven-development, dispatching-parallel-agents, test-driven-development, systematic-debugging, receiving-code-review dan verification-before-completion. Lihat [lisensi MIT](LICENSE.superpowers). Tidak perlu memasang plugin upstream.
