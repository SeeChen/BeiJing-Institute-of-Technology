def make(seq_num, crc_num,data = b''):

    seq_bytes = seq_num.to_bytes(4, byteorder = 'little', signed = True)

    crc_bytes = crc_num.to_bytes(4, byteorder = 'little', signed = True)

    return seq_bytes + crc_bytes + data

def make_empty():

    return b''

def extract(packet):

    seq_num = int.from_bytes(packet[0:4], byteorder = 'little', signed = True)
    crc_num = int.from_bytes(packet[4:8], byteorder = 'little', signed = True)

    return seq_num, crc_num,packet[8:]
