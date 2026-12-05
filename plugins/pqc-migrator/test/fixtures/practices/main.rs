// Synthetic scan fixture. Runtime correction example is tested separately.
use openssl::symm::Cipher;
use openssl::rsa::Rsa;
const AES_KEY: &[u8; 16] = b"SyntheticTestKey!";
const ZERO_IV: &[u8; 16] = &[0u8; 16];
fn main() {
    let _legacy = Cipher::des_ecb();
    let _ecb = Cipher::aes_128_ecb();
    let _rsa = Rsa::generate(1024);
}
