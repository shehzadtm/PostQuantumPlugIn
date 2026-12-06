import java.nio.charset.StandardCharsets;
import java.security.KeyPair;
import java.security.KeyPairGenerator;
import java.security.MessageDigest;
import java.security.Signature;
import javax.crypto.KeyAgreement;

/** Java 17 test; not suitable for the user's JDK 8 WebLogic deployment. */
public final class ModernEccRuntimeDemo {
    private static void require(boolean ok) { if (!ok) throw new AssertionError(); }
    private static void signature(String name) throws Exception {
        KeyPairGenerator generator = KeyPairGenerator.getInstance(name);
        KeyPair own = generator.generateKeyPair(), other = generator.generateKeyPair();
        byte[] message = "Disposable signature test".getBytes(StandardCharsets.UTF_8);
        Signature instance = Signature.getInstance(name);
        instance.initSign(own.getPrivate()); instance.update(message);
        byte[] sig = instance.sign();
        instance.initVerify(own.getPublic()); instance.update(message); require(instance.verify(sig));
        instance.initVerify(other.getPublic()); instance.update(message); require(!instance.verify(sig));
        message[0] ^= 1;
        instance.initVerify(own.getPublic()); instance.update(message); require(!instance.verify(sig));
        System.out.println("PASS " + name + ": valid, wrong-key and tampered-message checks");
    }
    private static void agreement(String name) throws Exception {
        KeyPairGenerator generator = KeyPairGenerator.getInstance(name);
        KeyPair a = generator.generateKeyPair(), b = generator.generateKeyPair();
        KeyAgreement left = KeyAgreement.getInstance(name), right = KeyAgreement.getInstance(name);
        left.init(a.getPrivate()); left.doPhase(b.getPublic(), true);
        right.init(b.getPrivate()); right.doPhase(a.getPublic(), true);
        require(MessageDigest.isEqual(left.generateSecret(), right.generateSecret()));
        System.out.println("PASS " + name + ": agreement equality");
    }
    public static void main(String[] args) throws Exception {
        signature("Ed25519"); signature("Ed448");
        agreement("X25519"); agreement("X448");
        System.out.println("PASS 8 assertions; no production keys or network activity");
    }
}
