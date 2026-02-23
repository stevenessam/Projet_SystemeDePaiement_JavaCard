package smartcard;

import javacard.framework.*;

public class Code {

    public static final short SW_PIN_FAILED_MORE = (short) 0x9704;
    public static final short SW_PIN_FAILED_1 = (short) 0x9904;
    public static final short SW_PIN_FAILED_2 = (short) 0x9A04;
    public static final short SW_BLOCKED = (short) 0x6983;

    private byte[] value; // Tableau de byte[] pour stocker le PIN
    private byte nbMaxTry = 3;
    private byte nbTryRemaining = 0;

    private byte maxLength = 10;

    private final OwnerPIN pin;

    public Code() {
        value = Config.DEFAULT_PIN; // Convertir le PIN short en byte[]
        pin = new OwnerPIN(getNbMaxTry(), maxLength);
        nbTryRemaining = nbMaxTry;
        update(); // Mettre à jour le pin initial avec la valeur du PIN
    }


    public byte getLength() {
        return (byte) value.length;
    }

    public byte getNbMaxTry() {
        return nbMaxTry;
    }


    public byte[] getValue() {
        byte length = getLength();
        byte[] res = new byte[length];


        for (byte i = 0; i < length; i++) {
            res[i] = value[i];
        }

        return res;
    }

    public void setValue(byte[] buffer) {
        checkLogin();

        byte length = buffer[ISO7816.OFFSET_LC];

        if(length > maxLength)
            ISOException.throwIt((short)(0x67 << 8));

        value = new byte[length];

        for (byte i = 0; i < length; i++)
            value[i] = buffer[ISO7816.OFFSET_CDATA + i];

        update();
    }

    public void checkLogin() {
        if (!pin.isValidated())
            ISOException.throwIt(ISO7816.SW_SECURITY_STATUS_NOT_SATISFIED);
    }

    private void canLogin() {
        if (pin.isValidated()) {
            ISOException.throwIt(ISO7816.SW_CONDITIONS_NOT_SATISFIED);
        }

        if (pin.getTriesRemaining() == 0) {
            ISOException.throwIt(ISO7816.SW_SECURITY_STATUS_NOT_SATISFIED);
        }
    }

    public void login(byte[] buffer) {
        canLogin();

        if (buffer[ISO7816.OFFSET_LC] != getLength()) {
            ISOException.throwIt(ISO7816.SW_WRONG_LENGTH);
        }

        //ISOException.throwIt((short)((short)39168 + (short)buffer[ISO7816.OFFSET_CDATA]));

        boolean success = pin.check(buffer, ISO7816.OFFSET_CDATA, getLength());

        if (!success) {
            short errCode;

            byte remaining = pin.getTriesRemaining();

            if (remaining == 0) {
                errCode = SW_BLOCKED;
            } else if (remaining == 1) {
                errCode = SW_PIN_FAILED_1;
            } else if (remaining == 2) {
                errCode = SW_PIN_FAILED_2;
            } else {
                errCode = SW_PIN_FAILED_MORE;
            }

            nbTryRemaining = remaining;
            ISOException.throwIt(errCode);
        }
    }

    public void getPin(APDU apdu, byte[] buffer) {
        checkLogin();

        Util.arrayCopy(value, (short) 0, buffer, ISO7816.OFFSET_CDATA, (short) value.length);
        apdu.setOutgoingAndSend(ISO7816.OFFSET_CDATA, (short) value.length);
    }

    public void getNbTry(APDU apdu, byte[] buffer) {
        if (pin.isValidated())
            ISOException.throwIt(ISO7816.SW_CONDITIONS_NOT_SATISFIED);

        Util.setShort(buffer, ISO7816.OFFSET_CDATA, nbTryRemaining);
        apdu.setOutgoingAndSend(ISO7816.OFFSET_CDATA, (short)2);
    }

    public void logout() {
        checkLogin();
        pin.reset();
    }

    public void reset() {
        value = Config.DEFAULT_PIN; // Réinitialiser à la valeur de Config.PIN
        update(); // Mettre à jour le PIN avec la valeur réinitialisée
    }

    public void update() {
        pin.update(value, (short) 0, getLength());
    }
}
