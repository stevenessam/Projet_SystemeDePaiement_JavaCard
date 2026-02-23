package smartcard;

public class Inst {

    public static final byte LOGIN = 0x01;
    public static final byte EDIT_PIN = 0x02;
    public static final byte LOGOUT = 0x03;
    public static final byte GET_PIN = 0x04;
    public static final byte GET_NB_TRY = 0x05;
    public static final byte SIGN_DATA = 0x06;
    public static final byte GET_PUBLIC_KEY = 0x07;
    public static final byte GET_SERVER_IP_ADDR = 0x08;
}
