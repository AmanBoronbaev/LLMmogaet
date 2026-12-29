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
