package example;
import java.security.Signature;
class CryptoBridge {
    static Signature signingAlgorithm() throws Exception {
        return Signature.getInstance("SHA1withRSA");
    }
}
