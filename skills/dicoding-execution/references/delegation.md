## When to Use

```dot
digraph when_to_use {
    "Multiple failures?" [shape=diamond];
    "Are they independent?" [shape=diamond];
    "Single agent investigates all" [shape=box];
    "One agent per problem domain" [shape=box];
    "Can they work in parallel?" [shape=diamond];
    "Sequential agents" [shape=box];
    "Parallel dispatch" [shape=box];

    "Multiple failures?" -> "Are they independent?" [label="yes"];
    "Are they independent?" -> "Single agent investigates all" [label="no - related"];
    "Are they independent?" -> "Can they work in parallel?" [label="yes"];
    "Can they work in parallel?" -> "Parallel dispatch" [label="yes"];
    "Can they work in parallel?" -> "Sequential agents" [label="no - shared state"];
}
```

**Use when:**
- 3+ test files failing with different root causes
- Multiple subsystems broken independently
- Each problem can be understood without context from others
- No shared state between investigations

**Don't use when:**
- Failures are related (fix one might fix others)
- Need to understand full system state
- Agents would interfere with each other

## When NOT to Use

**Related failures:** Fixing one might fix others - investigate together first
**Need full context:** Understanding requires seeing entire system
**Exploratory debugging:** You don't know what's broken yet
**Shared state:** Agents would interfere (editing same files, using same resources)


Terapkan hanya dengan izin delegasi yang berlaku. Tetapkan satu pertanyaan, batas file, sumber dan format bukti per agen. Untuk eksplorasi gunakan baca saja. Jika dua temuan bergantung pada kontrak yang sama, tetapkan kontraknya dulu. Periksa silang hasil, laporkan konflik sumber dan tangani integrasi secara terpusat. Jangan menjalankan proses yang berebut database, worktree atau bundle.

## Handoff implementasi

Gunakan satu implementer untuk perubahan terkait. Bila delegasi diizinkan dan bermanfaat, berikan konteks, spec, task lengkap, constraint, baseline, kepemilikan file, dan bukti yang diharapkan. Jangan delegasikan stage, commit, publish atau cleanup. Gunakan proses repo untuk preflight.

### 2. Handle the report

Implementer subagents report one of four statuses. Handle each appropriately:

- DONE — periksa diff dan uji bukti.
- DONE_WITH_CONCERNS — selidiki dampak kekhawatiran pada integrasi.
- NEEDS_CONTEXT — berikan kontrak yang hilang sebelum melanjutkan.
- BLOCKED — periksa dependensi, ambil alih jika bisa. Jangan ulangi penugasan tanpa informasi baru.

Untuk reviewer independen berikan batas diff dan spec. Minta temuan dengan lokasi dan dampak. Cek kesesuaian spec kemudian kualitas. Verifikasi temuan sebelum revisi. Tinjau integrasi akhir tanpa menduplikasi preflight.
