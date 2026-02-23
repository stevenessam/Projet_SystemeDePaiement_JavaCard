package smartcard;

import javacard.framework.APDU;
import javacard.framework.ISO7816;
import javacard.framework.Util;
import javacard.security.KeyPair;
import javacard.security.RSAPrivateKey;
import javacard.security.RSAPublicKey;

import javacardx.crypto.Cipher;

public class Security {

    private KeyPair rsaKeyPair;
    private RSAPublicKey publicKey;
    private RSAPrivateKey privateKey;
    private Cipher cipher;

    private static final byte[] ASN1_SHA256 = {
            (byte) 0x30, (byte) 0x31, (byte) 0x30, (byte) 0x0d, (byte) 0x06, (byte) 0x09, (byte) 0x60,
            (byte) 0x86, (byte) 0x48, (byte) 0x01, (byte) 0x65, (byte) 0x03, (byte) 0x04, (byte) 0x02,
            (byte) 0x01, (byte) 0x05, (byte) 0x00, (byte) 0x04, (byte) 0x20
    };

    public Security() {
        rsaKeyPair = new KeyPair(KeyPair.ALG_RSA, (short) 512);
        rsaKeyPair.genKeyPair();

        publicKey = (RSAPublicKey) rsaKeyPair.getPublic();
        privateKey = (RSAPrivateKey) rsaKeyPair.getPrivate();

        cipher = Cipher.getInstance(Cipher.ALG_RSA_PKCS1, false);
        cipher.init(privateKey, Cipher.MODE_ENCRYPT);
    }

    public void getPublicKey(APDU apdu, byte[] buffer) {
        short offset = ISO7816.OFFSET_CDATA;

        short expLen = publicKey.getExponent(buffer, (short) (offset + 2));
        Util.setShort(buffer, offset, expLen);

        short modLen = publicKey.getModulus(buffer, (short) (offset + 4 + expLen));
        Util.setShort(buffer, (short) (offset + 2 + expLen), modLen);

        apdu.setOutgoingAndSend(offset, (short) (4 + expLen + modLen));
    }

    public void getServerIpAddr(APDU apdu, byte[] buffer) {
        Util.arrayCopy(Config.SERVER_IP_ADDR, (short) 0, buffer, ISO7816.OFFSET_CDATA, (short) Config.SERVER_IP_ADDR.length);
        apdu.setOutgoingAndSend(ISO7816.OFFSET_CDATA, (short) Config.SERVER_IP_ADDR.length);
    }


    public void signData(APDU apdu, byte[] buffer) {
        byte length = buffer[ISO7816.OFFSET_LC];

        byte[] markedData = new byte[(short)(length + ASN1_SHA256.length)];
        Util.arrayCopy(ASN1_SHA256, (short) 0, markedData, (short) 0, (short) ASN1_SHA256.length);
        Util.arrayCopy(buffer, ISO7816.OFFSET_CDATA, markedData, (short) ASN1_SHA256.length, length);

        short outLength = cipher.doFinal(markedData, (short) 0, (short) markedData.length, buffer, ISO7816.OFFSET_CDATA);
        apdu.setOutgoingAndSend(ISO7816.OFFSET_CDATA, outLength);
    }

}
