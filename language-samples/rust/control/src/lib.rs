// Executable classical AEAD correction control; no PQ key establishment claim.
#[cfg(test)]
mod tests {
    use openssl::rand::rand_bytes;
    use openssl::symm::{Cipher, encrypt_aead, decrypt_aead};
    #[test]
    fn round_trip_and_reject_tampering() {
        let mut key = [0u8; 32];
        let mut nonce = [0u8; 12];
        rand_bytes(&mut key).unwrap();
        rand_bytes(&mut nonce).unwrap();
        let aad = b"tenant-a";
        for plaintext in [&b""[..], &b"binary\x00payload"[..]] {
            let mut tag = [0u8; 16];
            let ciphertext = encrypt_aead(Cipher::aes_256_gcm(), &key, Some(&nonce), aad, plaintext, &mut tag).unwrap();
            assert_eq!(decrypt_aead(Cipher::aes_256_gcm(), &key, Some(&nonce), aad, &ciphertext, &tag).unwrap(), plaintext);
            tag[0] ^= 1;
            assert!(decrypt_aead(Cipher::aes_256_gcm(), &key, Some(&nonce), aad, &ciphertext, &tag).is_err());
            // A new nonce is generated before the next encryption under this key.
            rand_bytes(&mut nonce).unwrap();
        }
    }
}
