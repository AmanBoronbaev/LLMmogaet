use calamine::{DataType, Ods, Reader, open_workbook};

fn main() {
    let path = std::env::args().nth(1).expect("pass times.ods");
    let mut book: Ods<_> = open_workbook(path).unwrap();
    let range = book.worksheet_range("Schedule").unwrap();
    let row = range.rows().next().unwrap();
    for cell in &row[..2] {
        println!("{cell}: time={:?}, seconds={:?}",
                 cell.as_time(), cell.as_duration().map(|v| v.num_seconds()));
    }
    assert_eq!(row[0].as_duration(), row[1].as_duration());
    assert_eq!(row[0].as_time(), row[1].as_time()); // fails on both releases
}
