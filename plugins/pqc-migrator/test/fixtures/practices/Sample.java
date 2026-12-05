// Synthetic source patterns; not a complete deployable application.
import javax.crypto.Cipher;
import javax.crypto.spec.IvParameterSpec;
import javax.crypto.spec.SecretKeySpec;
import java.security.KeyPairGenerator;
public class Sample {
  static final byte[] AES_KEY = "SyntheticTestKey".getBytes();
  static void examples() throws Exception {
    Cipher ecb = Cipher.getInstance("AES/ECB/PKCS5Padding");
    Cipher rsa = Cipher.getInstance("RSA/ECB/PKCS1Padding");
    KeyPairGenerator gen = KeyPairGenerator.getInstance("RSA");
    gen.initialize(1024);
    byte[] iv = new byte[16];
    Cipher cbc = Cipher.getInstance("AES/CBC/PKCS5Padding");
    cbc.init(Cipher.ENCRYPT_MODE, new SecretKeySpec(AES_KEY,"AES"), new IvParameterSpec(iv));
  }
}
