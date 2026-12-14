Write implementation plans for an engineer who has not seen this codebase or this spec. Assume they write idiomatic code in the project's language once they know the exact interface and the exact test, and that they will make a reasonable choice wherever the plan leaves one open. What they cannot know is what you decided: which files, which names and signatures, which values from the spec, which tests prove each task. Document those. Give them the whole plan as bite-sized tasks. DRY. YAGNI. TDD. Propose reviewable commit boundaries only.
## File Structure

Before defining tasks, map out which files will be created or modified and what each one is responsible for. This is where decomposition decisions get locked in.

- Design units with clear boundaries and well-defined interfaces. Each file should have one clear responsibility.
- You reason best about code you can hold in context at once, and your edits are more reliable when files are focused. Prefer smaller, focused files over large ones that do too much.
- Files that change together should live together. Split by responsibility, not by technical layer.
- In existing codebases, follow established patterns. If the codebase uses large files, don't unilaterally restructure - but if a file you're modifying has grown unwieldy, including a split in the plan is reasonable.

This structure informs the task decomposition. Each task should produce self-contained changes that make sense independently.

## Task Right-Sizing

A task is the smallest unit that carries its own test cycle and is worth a
fresh reviewer's gate. When drawing task boundaries: fold setup,
configuration, scaffolding, and documentation steps into the task whose
deliverable needs them; split only where a reviewer could meaningfully
reject one task while approving its neighbor. Each task ends with an
independently testable deliverable.

## Step Granularity

**Each step is one action with a checkable result:**
- "Write the failing test" - step
- "Run it to make sure it fails" - step
- "Implement the minimal code to make the test pass" - step
- "Run the tests and make sure they pass" - step

- "Inspect the diff and propose a commit boundary" - step

## Isi awal plan PR

Tulis tujuan, batas, base dan revisi acuan, tautan spec, arsitektur singkat, stack dan prasyarat. Catat constraint global yang mengikat setiap task. Pertahankan nilai literal seperti tipe, batas angka, format, label UI, akses, transaksi dan versi kontrak. Tautkan sumber dan tandai asumsi.

## Analisis kompleksitas

Gunakan sebagai pertanyaan pemeriksaan internal sebelum menyusun peta file. Pilih yang relevan. Untuk perubahan lokal sederhana, satu contoh input dan hasil bisa cukup.

- **Alur dan tanggung jawab.** Telusuri satu nilai dari sumber ke hasil. Identifikasi kapan salinan sementara boleh berubah, kapan perubahan berlaku, dan siapa yang bisa membatalkannya. Pisahkan modul bila ada perilaku mandiri yang perlu dijaga.
- **Interaksi UI.** Periksa kondisi awal, edit, batal, konfirmasi, kegagalan dan pemulihan. Untuk interaksi yang bergantung pada posisi, tentukan identitas stabil, tujuan fokus, cara memakai keyboard dan letak pesan setelah tampilan berubah. Gunakan komponen repo yang sesuai.
- **Operasi tertunda.** Simulasikan dua aksi yang saling mendahului, respons terlambat dan percobaan ulang bila mungkin. Pilih pembatasan sederhana atau koordinasi paralel berdasarkan kebutuhan. Sebut tindakan yang masih aman selama menunggu.
- **Kontrak dan integrasi.** Cocokkan tipe dan nilai dari kedua sisi. Periksa akibat data kosong, perubahan sebagian, kegagalan di tengah proses atau pengiriman ulang. Jangan mengarang kemampuan backend. Tandai perubahan yang perlu diselesaikan di PR lain.
- **Ukuran review.** Kaitkan area sulit dengan file, skenario tes dan batas commit. Evaluasi apakah bagian independen bisa dikirim tanpa merusak alur. Jelaskan singkat keputusan pembagian. Hindari estimasi presisi tanpa dasar.

Sebelum menyerahkan, pilih satu skenario yang rentan luput. Pastikan plan menyebut hasil yang diharapkan, pemilik perilaku dan cara memeriksanya. Pada revisi skill, cek juga contoh berlawanan seperti halaman baca saja agar aturan tidak memaksakan form, proses async atau komponen tambahan.

## Pratinjau perubahan

Tulis bagian awal sebagai ringkasan diff usulan. Prioritaskan tujuan, struktur file, bentuk objek atau skema, operasi dan hasil. Gunakan nama dan nilai contoh secara langsung. Hindari bab pengajaran dan pengulangan penjelasan di bawah visual. Pisahkan bukti kode existing dari kontrak usulan. Pindahkan rincian langkah dan tes ke callout terlipat.

Pilih tampilan yang menjawab pertanyaan pembaca. Tidak perlu satu visual per task atau per file.

| Pertanyaan | Bentuk yang membantu |
|---|---|
| Apa isi objek ini? | Pohon nilai bertingkat |
| Bagaimana input menjadi hasil? | Cuplikan pemanggil dan nilai kembali |
| Apa yang berubah saat disimpan? | Diff sebelum dan sesudah |
| Siapa yang menolak aksi? | Alur bercabang beserta akibatnya |
| Apa yang dilihat pengguna? | Wireframe atau perbandingan keadaan |

### Pilih detail sesuai perubahan

- **Domain.** Perlihatkan isi VO dengan nilai contoh, termasuk satu baris per jenis bila daftar campuran. Untuk enum baru, tunjukkan case dan nilai serialisasinya dalam cuplikan bahasa repo. Hubungkan satu nilai dengan validasi, hasil getter atau event yang memakainya.
- **Database.** Untuk tabel baru tampilkan seluruh kolom, tipe, nullable, default, PK, FK serta constraint yang relevan. Bedakan nilai contoh dari default skema. Untuk migrasi tabel lama sorot bagian yang berubah dan nasib data lama. Perlihatkan baris sebelum dan sesudah serta satu data yang harus tetap utuh.
- **Web.** Hubungkan payload dengan sumber identitas, pemanggil, keputusan, mapping ke penyimpanan dan respons. Tunjukkan batas transaksi atau efek samping bila ada. Pilih satu kegagalan yang mengubah hasil.
- **UI.** Perlihatkan susunan layar dan transisi state, misalnya saat memilih, membatalkan, menyimpan atau mengoreksi input. Bedakan nilai lokal dari hasil server.
- **Integrasi dan refactor.** Bandingkan kontrak lama dan baru, termasuk dampak bagi pemanggil. Perlihatkan perilaku yang harus tetap sama serta hasil saat dependensi gagal jika relevan.

Ambil data contoh dari sumber task aktif atau gunakan ilustrasi berlabel. Tunjukkan nilai input, bagian yang berubah dan keluaran yang dipakai langkah berikutnya. Rujuk contoh itu saat menulis assertion tanpa menyalin implementasi lengkap.

### Beralih ke eksekusi

Sediakan tautan ke judul langkah implementasi yang benar-benar ada. Letakkan risiko, dependensi dan keputusan terbuka di luar lipatan. Di bawah setiap hasil yang bisa diuji, gunakan callout Obsidian terlipat untuk detail kontrak, langkah TDD, assertion dan perintah. Pertahankan seluruh pemeriksaan Superpowers dan audit Dicoding.

## Review Focus

[Up to five input classes or failure modes the spec implies but no task's
tests exercise that are most likely to bite a person using this software
— one line each, naming the input or condition and the behavior a
reasonable person would expect, most likely first. The spec is a vision
document: it says what the software must do, not everything it will
meet, and its silence on an input is not permission for that input to
break the program. Write the list here, once, with the spec in front of
you. Then, for each line, add the test that pins it to the task that
owns the code, in that task's own step style.]
## Task Structure

````markdown
### Task N — [Testable outcome]

**Files:**
- Create: `exact/path/to/file.py`
- Modify: `exact/path/to/existing.py`
- Test: `tests/exact/path/to/test.py`

**Interfaces:**
- Consumes: [what this task uses from earlier tasks — exact signatures]
- Produces: [what later tasks rely on — exact function names, parameter
  and return types. A task's implementer sees only their own task; this
  block is how they learn the names and types neighboring tasks use.]

- [ ] **Step 1: Write the failing test**

```python
def test_specific_behavior():
    result = function(input)
    assert result == expected
```

- [ ] **Step 2: Run test to verify it fails**

Run: `pytest tests/path/test.py::test_name -v`
Expected: FAIL with "function not defined"

- [ ] **Step 3: Implement `function(input: InputType) -> ResultType` in `exact/path/to/file.py`**

One line on the approach when the signature and the test leave a choice
(which library call, which data structure); a code block only for an
algorithm they do not determine.

- [ ] **Step 4: Run test to verify it passes**

Run: `pytest tests/path/test.py::test_name -v`
Expected: PASS


- [ ] **Step 5 — Check the diff and propose the files for this commit. Leave Git untouched.**
````

Terjemahkan template ke Indonesia, ganti seluruh contoh Python dengan stack dan command sebenarnya dari repo. Untuk refactor gunakan baseline hijau dan buktikan perilaku tetap sama. Untuk perubahan tanpa test otomatis pilih bukti manual yang bisa diulang. Jangan menandai checkbox dari rencana saja.

## What a Step Contains

A step is done when the implementer can write exactly one reasonable thing
from it. That is the whole requirement: unambiguous, not complete. Each kind
of step carries what makes it unambiguous and nothing more:

- **A test step:** the test's name and its assertions, as code, with the
  spec's exact values in them.
- **A code step:** the exact signature (name, parameters, return type), the
  file it lives in, and the specific values the spec pins. The implementer
  writes the body. A body appears only for an algorithm the signature and
  tests do not determine, or for exact copy the spec fixes.
- **A verification step:** the command to run and the output that means it
  passed.
- **A reference to another task:** that task's Interfaces block says what
  to use; the plan does not repeat that task's code.

A plan is the set of decisions the implementer cannot make alone. A plan
longer than the code it describes has written the code instead. Lines that
decide nothing ("TBD", "handle edge cases", "add appropriate validation",
"write tests for the above", a type or function no task defines) are the
opposite failure, and the self-review catches both.

## Self-Review

After writing the complete plan, look at the spec with fresh eyes and check the plan against it. This is a checklist you run yourself — not a subagent dispatch.

**1. Spec coverage:** Skim each section/requirement in the spec. Can you point to a task that implements it? List any gaps.

**2. Step scan:** Every step must let the implementer write exactly one reasonable thing, and no step may carry more than that: a line that decides nothing is a gap, a function body the signature and tests already determine is a transcript. Fix both.

**3. Type consistency:** Do the types, method signatures, and property names you used in later tasks match what you defined in earlier tasks? A function called `clearLayers()` in Task 3 but `clearFullLayers()` in Task 7 is a bug.

**4. Review Focus:** For each input class or failure mode the spec implies, is there a task whose tests exercise it? Up to five uncovered ones most likely to bite a person go in the Review Focus section, and each line there gets its test added to the owning task. An empty section means you checked and found none, not that you skipped the check.

**5. Proportion:** Compare the plan's length to the spec's. A plan several times longer than the spec it implements is a transcript of the program, not a plan. If code blocks are most of the document, replace bodies with signatures, test names and assertions, and check that each step is still unambiguous.

If you find issues, fix them inline. No need to re-review — just fix and move on. If you find a spec requirement with no task, add the task.

**6. Cek ulang batas PR.** Baca peta file, kontrak dan test bersama pertanyaan utama reviewer. Apakah ada alur independen yang layak dipisah, atau PR yang belum bisa dibuktikan sendiri? Pastikan setiap base tetap berfungsi dan tidak bergantung pada perubahan di PR berikutnya. Jika pembagian berubah, perbarui urutan, base, dependensi dan bukti di dokumen yang diminta. Bila roadmap di luar cakupan, cukup laporkan rekomendasinya.

**7. Audit Dicoding.** Jalankan [audit di skill utama](../SKILL.md#Audit%20Dicoding%20sebelum%20menyerahkan%20roadmap%20atau%20plan). Cocokkan setiap kasus Review Focus dengan pemilik test dan periksa agar handoff tidak mengulang skenario yang sudah dibuktikan PR ini.

## Handoff ke eksekusi

Tautkan plan dan spec yang dibutuhkan. Sebut task pertama yang siap, kontrak penghambat, dan apakah lebih baik dikerjakan berurutan atau dengan investigasi independen. Hanya rencanakan jika diminta plan. Bila pengguna juga meminta eksekusi, lanjutkan bagian yang sudah jelas sesuai otorisasi. Jangan mengubah index saat merencanakan.
