import java.security.MessageDigest;
import java.nio.charset.StandardCharsets;
import java.util.HexFormat;
public class CleanHash {
  public static void main(String[] args) throws Exception {
    String actual = HexFormat.of().formatHex(MessageDigest.getInstance("SHA-256").digest("abc".getBytes(StandardCharsets.UTF_8)));
    if (!actual.equals("ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad")) throw new AssertionError(actual);
    System.out.println("Java SHA-256 control passed");
  }
}
