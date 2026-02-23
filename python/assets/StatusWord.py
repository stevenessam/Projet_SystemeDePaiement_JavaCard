SW_COMMAND_SUCCESS = 0x9000

class StatusWord:
    
    def __init__(self, sw1, sw2) -> None:
        self.status = (sw1 << 8) + sw2

    def success(self):
        return self.status == SW_COMMAND_SUCCESS
