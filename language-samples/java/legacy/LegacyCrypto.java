import java.security.*;
import java.nio.charset.StandardCharsets;
public class LegacyCrypto {
  public static void main(String[] args) throws Exception {
    KeyPairGenerator generator = KeyPairGenerator.getInstance("RSA");
    generator.initialize(2048);
    KeyPair pair = generator.generateKeyPair();
    byte[] message = "demo".getBytes(StandardCharsets.UTF_8);
    Signature signer = Signature.getInstance("SHA256withRSA");
    signer.initSign(pair.getPrivate()); signer.update(message);
    byte[] signature = signer.sign();
    signer.initVerify(pair.getPublic()); signer.update(message);
    if (!signer.verify(signature)) throw new AssertionError("signature");
    signer.initVerify(pair.getPublic()); signer.update("changed".getBytes(StandardCharsets.UTF_8));
    if (signer.verify(signature)) throw new AssertionError("tampering accepted");
    if (MessageDigest.getInstance("MD5").digest(message).length != 16) throw new AssertionError("digest");
    System.out.println("Java legacy demo passed");
  }
}
