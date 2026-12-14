## Look Before You Ask

In an existing project, or when they've given you context (a spec, a plan,
a handoff, files they pointed at, earlier conversation), dig in before your
first design question. Read what they referred to and the code or material it
connects to, and keep reading until you can explain how the relevant
parts work today and what this change would touch. Never ask what the
project or their context already answers, or reopen what they've
already decided.
## The Conversation

Apply the decision filter in SKILL.md before discussing alternatives. Explain clear defaults briefly and proceed.
Be clear and concise. Lead with what matters. Avoid jargon. When you
report what you found, give them the most important findings and offer
the rest.

Gunakan pertanyaan berikut sebagai pemeriksaan internal. Ikuti aturan diskusi di SKILL.md.

**Ground to cover.** This is territory, not a script. Never read these
out as questions:

- what kind of thing this is, and what makes it special
- why now, and what success looks like to them
- goals, non-goals, and anti-goals (what would make this a failure even
  if it technically works)
- prior art: what they've seen elsewhere, loved or hated
- current state: what exists now, what they've tried
- the details they care about

**Make every question specific** to their project and what they've told
you. Ask Socratically, the way a sharp colleague would: build each
question on their last answer or on something you found, so it helps
them think through a consequence or a case they may have missed
("Voting closes before the meeting, and two members joined this month.
Does someone who joins mid-round get a vote?"). When the reason isn't
already plain, say what you're hoping to learn or what the answer would
change. A proposal they can correct, plus your reason for it, often
beats a question.
**Lay out the approaches.** Once you understand what they want, and
before you write anything up, show the viable ways of building it. Come up with several real alternatives and drop the weak
ones, including any that work against why they want it and any the
existing work rules out. Sketch the two or three that remain concretely
enough to picture, grounded in what the project actually does, with what
each trades off. State which choices are already settled. Recommend one approach and explain which change in constraints would make the runner-up preferable.

## Uji pilihan dengan kasus yang sama

Gambarkan keadaan awal → keputusan → hasil termasuk kegagalan. Tunjukkan konsekuensi jika dua aksi terjadi bersamaan, submit diulang, pengguna membatalkan, atau dependency belum siap bila relevan. Untuk layout gunakan sketsa sempit atau mockup saat diminta. Untuk aturan bisnis perlihatkan perubahan nilai dan pemilik aturan.

Misal dua admin melihat stok 5. Admin A mengurangi 4, B mengurangi 3. Bandingkan kapan B ditolak, apa yang terjadi pada histori, dan konsekuensi terhadap transaksi. Cek implementasi penyimpanan sebelum merekomendasikan locking. Hindari menyimpulkan perilaku aktual dari contoh.

Rangkum keputusan lewat satu contoh konkret. Untuk pekerjaan besar, pisahkan bagian independen dan tandai dependensi. Bila diminta memilih sendiri, beri alasan dan labeli asumsi.

## The Written Design

Write a plain document a talented builder in the domain could plan
from without going back to your human partner. Cover:

- intent and the why
- goals, non-goals, anti-goals
- constraints
- approaches (above)
- the parts of the how they decided, as they decided them
- what's left to the builder

## Pemeriksaan dari sudut implementer

Baca ulang tanpa mengandalkan chat. Bila delegasi diizinkan dan risiko membenarkan biayanya, gunakan reviewer baca saja dengan brief berikut. Jika tidak, lakukan pemeriksaan yang sama sendiri.


You are a talented software engineer. You've been handed a design document and asked to
put together a plan to build what it describes. You will not be able to
talk to the person who wrote it.

Read the target spec and referenced contracts.

Report only the questions you'd still need answered before you could plan
this well: places where you'd have to guess and a wrong guess would
matter. For each, give the question and why the answer changes the plan.
Rank them by importance.

Skip anything the document explicitly leaves to the builder, and anything
you could reasonably decide yourself. Skip nitpicks about wording.

If nothing important is left, say "nothing important left".

Jawab dari bukti dan revisi hanya dokumen yang diminta. Bedakan pilihan disepakati, rekomendasi, dan ruang kebebasan implementer.
