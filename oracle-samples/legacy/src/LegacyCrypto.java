// Synthetic custom application helper, not Oracle framework code.
import java.security.*;
import java.nio.charset.StandardCharsets;
public class LegacyCrypto {
  public static void main(String[] args) throws Exception {
    KeyPairGenerator gen = KeyPairGenerator.getInstance("RSA");
    gen.initialize(2048); KeyPair pair = gen.generateKeyPair();
    byte[] message = "ADF custom application fixture".getBytes(StandardCharsets.UTF_8);
    Signature engine = Signature.getInstance("SHA256withRSA");
    engine.initSign(pair.getPrivate()); engine.update(message); byte[] sig=engine.sign();
    engine.initVerify(pair.getPublic()); engine.update(message);
    if (!engine.verify(sig)) throw new AssertionError("verification failed");
    engine.initVerify(pair.getPublic()); engine.update(new byte[] {1,2,3});
    if (engine.verify(sig)) throw new AssertionError("tampering accepted");
    byte[] digest = MessageDigest.getInstance("MD5").digest("abc".getBytes(StandardCharsets.UTF_8));
    StringBuilder hex = new StringBuilder(); for(byte b: digest) hex.append(String.format("%02x",b & 255));
    if (!hex.toString().equals("900150983cd24fb0d6963f7d28e17f72")) throw new AssertionError("digest mismatch");
    System.out.println("Java 8 synthetic application helper passed; not an ADF deployment test");
  }
}
