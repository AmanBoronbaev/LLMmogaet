# C-017 — tabled Concat.default_cell is ignored for missing cells on appended table

**Status:** submitted within authorized scope. 2,373 stars. Released tabled 0.22.0 and fresh default checkout 9448fecf61739c1f8cf0e6b4be476e37af379721, actual cargo run on Rust 1.101/Linux both. [Complete runnable sample](../repros/tabled_concat_default_cell.rs) Cargo dependency tabled="=0.22.0". Public [description of padding](https://github.com/zhiburt/tabled/blob/9448fecf61739c1f8cf0e6b4be476e37af379721/tabled/src/settings/concat/mod.rs#L24-L27), [default_cell contract](https://github.com/zhiburt/tabled/blob/9448fecf61739c1f8cf0e6b4be476e37af379721/tabled/src/settings/concat/mod.rs#L114-L118): user can set cell content for differently-sized tables. Output on both versions: horizontal tall left => B|blank, tall right => N/A|B, vertical wide left => X|blank, wide right => X|N/A. Count 0,1,0,1; expected all 1. One issue for the same underlying missing-cell logic. [Implementation](https://github.com/zhiburt/tabled/blob/9448fecf61739c1f8cf0e6b4be476e37af379721/tabled/src/settings/concat/mod.rs#L125-L176). Searches all-state issues+PR by concat/default_cell, padding, different sizes, shorter, no exact duplicate. [#40](https://github.com/zhiburt/tabled/pull/40) original functionality, not duplicate. No explicit AI prohibition found in inspected current files, README, root/.github; AI-disclosed Claude Code [PR #602](https://github.com/zhiburt/tabled/pull/602) [maintainer thanked](https://github.com/zhiburt/tabled/pull/602#issuecomment-7632217591), no claim of merge or universal acceptance. Final posting-time check pinned policy and duplicates, disclosure required.

## Original reviewed draft

**Concat::default_cell is ignored for missing cells on the appended table**

When two unequal tables are concatenated, default_cell("N/A") fills missing cells only when the first table is smaller. With the smaller table appended, the new padding cell is empty. This happens for both horizontal and vertical concatenation and can make missing report values indistinguishable from blank data.

Reproduced with Rust 1.101, Linux, tabled 0.22.0 and default checkout 9448fecf61739c1f8cf0e6b4be476e37af379721.

```toml
tabled = "=0.22.0"
```

```rust
use tabled::{builder::Builder, settings::{Concat, Style}};
fn tab(rows: &[&[&str]]) -> tabled::Table {
    Builder::from_iter(rows.iter().map(|r| r.iter().copied())).build()
}
fn main() {
    let long: &[&[&str]] = &[&["A"], &["B"]];
    let short: &[&[&str]] = &[&["X"]];
    let wide: &[&[&str]] = &[&["A", "B"]];
    for (name, l, r, vert) in [
        ("horizontal/tall left", long, short, false),
        ("horizontal/tall right", short, long, false),
        ("vertical/wide left", wide, short, true),
        ("vertical/wide right", short, wide, true),
    ] {
        let mut t = tab(l);
        if vert {
            t.with(Concat::vertical(tab(r)).default_cell("N/A"));
        } else {
            t.with(Concat::horizontal(tab(r)).default_cell("N/A"));
        }
        println!("{name}:\n{}", t.with(Style::markdown()));
        println!("default_count={}", t.to_string().matches("N/A").count());
    }
}
```

Actual counts of N/A for horizontal/tall left, horizontal/tall right, vertical/wide left, vertical/wide right: 0, 1, 0, 1. In first and third cases missing cells render empty. Expected: 1, 1, 1, 1, as all four have exactly one missing cell and default_cell is [documented for tables of different sizes](https://github.com/zhiburt/tabled/blob/9448fecf61739c1f8cf0e6b4be476e37af379721/tabled/src/settings/concat/mod.rs#L114-L118).

Disclosure: OpenAI Astra 6.2 AI assistance ran the reproducer on the released crate and current default branch, searched for related reports, and drafted this example under the account owner's scoped authorization. The example is synthetic, not a claimed production incident or personal execution. [Evidence](https://github.com/AmanBoronbaev/LLMmogaet/blob/study/oss-issues/studies/oss-issues/cards/C-017-tabled-concat-default-cell.md).


**Verified submission:** [tabled #617](https://github.com/zhiburt/tabled/issues/617), 2026-12-29T21:31:44Z. Author AmanBoronbaev; explicit AI assistance, state open, 0 comments at registration. Not a maintainer confirmation or released fix.
