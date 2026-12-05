// Requires OpenSSL development headers and libcrypto. Local test only.
#include <openssl/evp.h>
#include <stdio.h>
int main(void) {
  unsigned char out[EVP_MAX_MD_SIZE]; unsigned int length = 0;
  EVP_MD_CTX *ctx = EVP_MD_CTX_new();
  if (!ctx) return 1;
  int ok = EVP_DigestInit_ex(ctx, EVP_md5(), NULL) == 1
    && EVP_DigestUpdate(ctx, "abc", 3) == 1
    && EVP_DigestFinal_ex(ctx, out, &length) == 1;
  EVP_MD_CTX_free(ctx);
  if (!ok || length != 16) return 2;
  const unsigned char expected[] = {0x90,0x01,0x50,0x98,0x3c,0xd2,0x4f,0xb0,0xd6,0x96,0x3f,0x7d,0x28,0xe1,0x7f,0x72};
  for (unsigned int i=0; i<length; i++) if(out[i]!=expected[i]) return 3;
  puts("Digest known-answer test passed"); return 0;
}
