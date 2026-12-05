// Requires OpenSSL development headers and libcrypto. Local test only.
#include <openssl/evp.h>
#include <stdio.h>
int main(void) {
  unsigned char out[EVP_MAX_MD_SIZE]; unsigned int length = 0;
  EVP_MD_CTX *ctx = EVP_MD_CTX_new();
  if (!ctx) return 1;
  int ok = EVP_DigestInit_ex(ctx, EVP_sha256(), NULL) == 1
    && EVP_DigestUpdate(ctx, "abc", 3) == 1
    && EVP_DigestFinal_ex(ctx, out, &length) == 1;
  EVP_MD_CTX_free(ctx);
  if (!ok || length != 32) return 2;
  const unsigned char expected[] = {0xba,0x78,0x16,0xbf,0x8f,0x01,0xcf,0xea,0x41,0x41,0x40,0xde,0x5d,0xae,0x22,0x23,0xb0,0x03,0x61,0xa3,0x96,0x17,0x7a,0x9c,0xb4,0x10,0xff,0x61,0xf2,0x00,0x15,0xad};
  for (unsigned int i=0; i<length; i++) if(out[i]!=expected[i]) return 3;
  puts("Digest known-answer test passed"); return 0;
}
