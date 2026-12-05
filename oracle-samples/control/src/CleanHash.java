import java.security.MessageDigest;
import java.nio.charset.StandardCharsets;
public class CleanHash {
  public static void main(String[] args) throws Exception {
    byte[] digest=MessageDigest.getInstance("SHA-256").digest("abc".getBytes(StandardCharsets.UTF_8));
    StringBuilder hex=new StringBuilder(); for(byte b:digest) hex.append(String.format("%02x",b & 255));
    if (!hex.toString().equals("ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad")) throw new AssertionError("digest mismatch");
    System.out.println("Java 8 known-answer control passed");
  }
}
