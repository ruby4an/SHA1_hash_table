from constants import BLOCK_DIV


class Helper:
    """
    A helper class for mathematical operations and data formatting
    """

    @staticmethod
    def rotate_left(value: int, n: int, bits: int = BLOCK_DIV) -> int:
        mask = (1 << bits) - 1
        return ((value << n) | (value >> (bits - n))) & mask

    @staticmethod
    def get_big_endian64(obj) -> str:
        return format(obj, "064b")

    @staticmethod
    def first_func(b: int, c: int, d: int) -> int:
        return (b & c) | ((~b & 0xFFFFFFFF) & d)

    @staticmethod
    def second_and_fourth_func(a: int, b: int, c: int) -> int:
        """XOR of 3 integers"""
        return a ^ b ^ c

    @staticmethod
    def third_func(b: int, c: int, d: int) -> int:
        """Maj(b,c,d)"""
        return (b & c) | (b & d) | (c & d)
