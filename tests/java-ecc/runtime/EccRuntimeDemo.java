import java.nio.charset.StandardCharsets;
import java.security.KeyPair;
import java.security.KeyPairGenerator;
import java.security.MessageDigest;
import java.security.Signature;
import java.security.spec.ECGenParameterSpec;
import javax.crypto.KeyAgreement;

/** Synthetic classical ECC test. Ephemeral keys only; no production use. */
public final class EccRuntimeDemo {
    private static void require(boolean condition, String message) {
        if (!condition) throw new AssertionError(message);
    }
    private static KeyPair generate(String curve) throws Exception {
        KeyPairGenerator generator = KeyPairGenerator.getInstance("EC");
        generator.initialize(new ECGenParameterSpec(curve));
        return generator.generateKeyPair();
    }
    private static byte[] agree(KeyPair own, KeyPair peer) throws Exception {
        KeyAgreement agreement = KeyAgreement.getInstance("ECDH");
        agreement.init(own.getPrivate());
        agreement.doPhase(peer.getPublic(), true);
        return agreement.generateSecret();
    }
    private static void exercise(String curve, String algorithm) throws Exception {
        KeyPair alice = generate(curve);
        KeyPair bob = generate(curve);
        byte[] message = "Disposable ECC scanner test".getBytes(StandardCharsets.UTF_8);
        Signature signer = Signature.getInstance(algorithm);
        signer.initSign(alice.getPrivate());
        signer.update(message);
        byte[] signature = signer.sign();
        Signature verifier = Signature.getInstance(algorithm);
        verifier.initVerify(alice.getPublic());
        verifier.update(message);
        require(verifier.verify(signature), "valid signature rejected");
        byte[] changed = message.clone();
        changed[0] ^= 1;
        verifier.initVerify(alice.getPublic());
        verifier.update(changed);
        require(!verifier.verify(signature), "tampered message accepted");
        verifier.initVerify(bob.getPublic());
        verifier.update(message);
        require(!verifier.verify(signature), "wrong key accepted");
        require(MessageDigest.isEqual(agree(alice, bob), agree(bob, alice)), "ECDH mismatch");
        System.out.println("PASS " + curve + ": signature, tamper rejection, wrong-key rejection, ECDH agreement");
    }
    public static void main(String[] args) throws Exception {
        exercise("secp256r1", "SHA256withECDSA");
        exercise("secp384r1", "SHA384withECDSA");
        exercise("secp521r1", "SHA512withECDSA");
        System.out.println("PASS 12 assertions; classical ECC functionality, not PQ safety or CA trust");
    }
}
