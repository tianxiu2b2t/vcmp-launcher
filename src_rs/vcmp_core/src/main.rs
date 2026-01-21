use std::path::PathBuf;



fn main() {
    let gta_dir = PathBuf::from("D:\\Files\\VC");
    let dll_dir = PathBuf::from("C:\\Users\\2b2ttianxiu\\AppData\\Local\\Vice City Multiplayer\\0.4.7.1");
    let res = vcmp_core::launch::windows::launcher_common_game(&gta_dir, &dll_dir, "-c -h 120.236.253.141 -c -p 8189 -n 2b2ttianxiu".to_string());

    if res.is_err() {
        println!("Error: {:?}", res.err());
    }
}