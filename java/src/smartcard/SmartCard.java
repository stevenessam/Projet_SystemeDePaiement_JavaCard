package smartcard;

import javacard.framework.*;

public class SmartCard extends Applet {

    private Code code;
    private Security security;

    public SmartCard() {
        register();
        code = new Code();
        reset();
        security = new Security();
    }

    public static void install(byte[] buffer, short offset, byte length) {
        // GP-compliant JavaCard applet registration
        new SmartCard();
    }


    public void process(APDU apdu) throws ISOException {
        if (selectingApplet())
            return;

        byte[] buffer = apdu.getBuffer();

        if (buffer[ISO7816.OFFSET_CLA] == 0 && buffer[ISO7816.OFFSET_INS] == (byte) 0xA4)
            // return if this is a SELECT FILE command
            return;


        if (buffer[ISO7816.OFFSET_CLA] != 0x42)
            // throw exception if the CLA byte is not ours
            ISOException.throwIt(ISO7816.SW_CLA_NOT_SUPPORTED);

        short bytesLeft = Util.makeShort((byte) 0x00, buffer[ISO7816.OFFSET_LC]);
        if (bytesLeft != apdu.setIncomingAndReceive())
            ISOException.throwIt(ISO7816.SW_WRONG_LENGTH);


        /* instructions */
        switch (buffer[ISO7816.OFFSET_INS]) {
            case Inst.LOGIN:
                code.login(buffer);
                break;

            case Inst.EDIT_PIN:
                code.setValue(buffer);
                break;

            case Inst.LOGOUT:
                code.logout();
                break;

            case  Inst.GET_PIN:
                code.getPin(apdu, buffer);
                break;

            case  Inst.GET_NB_TRY:
                code.getNbTry(apdu, buffer);
                break;

            case  Inst.SIGN_DATA:
                code.checkLogin();
                security.signData(apdu, buffer);
                break;

            case  Inst.GET_PUBLIC_KEY:
                code.checkLogin();
                security.getPublicKey(apdu, buffer);
                break;

            case  Inst.GET_SERVER_IP_ADDR:
                code.checkLogin();
                security.getServerIpAddr(apdu, buffer);
                break;

            default:
                ISOException.throwIt(ISO7816.SW_INS_NOT_SUPPORTED);
                break;
        }
    }

    public void reset() {
        code.reset();
    }

}
