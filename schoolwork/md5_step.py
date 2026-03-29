def md5_step(A, B, C, D, M_i, K_i, s, func_type):
    # Các hàm phi tuyến tính
    def F(B, C, D): return (B & C) | (~B & D)
    def G(B, C, D): return (B & D) | (C & ~D)
    def H(B, C, D): return B ^ C ^ D
    def I(B, C, D): return C ^ (B | ~D)

    # Chọn hàm theo loại
    if func_type == 'F':
        f = F(B, C, D)
    elif func_type == 'G':
        f = G(B, C, D)
    elif func_type == 'H':
        f = H(B, C, D)
    elif func_type == 'I':
        f = I(B, C, D)
    else:
        raise ValueError("Loại hàm không hợp lệ")

    # Tính toán một bước MD5
    temp = (A + f + M_i + K_i) & 0xFFFFFFFF  # cộng modulo 32 bit
    temp = ((temp << s) | (temp >> (32 - s))) & 0xFFFFFFFF  # dịch trái s bit
    result = (B + temp) & 0xFFFFFFFF

    return result