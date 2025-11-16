from helper import Helper
from constants import (
    BLOCK_DIV,
    BLOCK_DIV_BITS,
    W_FIRST_PART,
    W_LEN,
    FIRST_ROUND_END,
    SECOND_ROUND_END,
    THIRD_ROUND_END,
    h0,
    h1,
    h2,
    h3,
    h4,
    k1,
    k2,
    k3,
    k4,
)
from blocks import BlockList


class SHA1Main:
    """
    Main class to calculate SHA1 hash
    """

    def __init__(self, blocks: BlockList):
        self.__blocks: BlockList = blocks
        self.__W: list[int] = []
        self.__h0: int = h0
        self.__h1: int = h1
        self.__h2: int = h2
        self.__h3: int = h3
        self.__h4: int = h4

    def __first_part(self, block: str):
        """Clears W, then Divides padded blocks into 16 32-bit blocks"""
        self.__W = []
        for i in range(BLOCK_DIV_BITS):
            word = block[i * BLOCK_DIV : (i + 1) * BLOCK_DIV]
            self.__W.append(int(word, 2))

    def __second_part(self):
        """Calculates W(t) elements for t <= 16 <= 79"""
        for i in range(W_FIRST_PART, W_LEN):
            temp = (
                self.__W[i - 3] ^ self.__W[i - 8] ^ self.__W[i - 14] ^ self.__W[i - 16]
            )
            self.__W.append(Helper.rotate_left(temp, 1))

    def __main_part(self):
        """
        Performs SHA1 hash calculation
        """
        for block in self.__blocks:
            # --- Set of variables to store the information about the previous state and perform calcs ---
            a = self.__h0
            b = self.__h1
            c = self.__h2
            d = self.__h3
            e = self.__h4

            self.__first_part(block)
            self.__second_part()

            # Main cycle

            for i in range(W_LEN):
                if i <= FIRST_ROUND_END:
                    f = Helper.first_func(b, c, d)
                    k = k1
                elif i <= SECOND_ROUND_END:
                    f = Helper.second_and_fourth_func(b, c, d)
                    k = k2
                elif i <= THIRD_ROUND_END:
                    f = Helper.third_func(b, c, d)
                    k = k3
                else:
                    f = Helper.second_and_fourth_func(b, c, d)
                    k = k4

                tmp = (Helper.rotate_left(a, 5) + f + e + k + self.__W[i]) & 0xFFFFFFFF
                e = d
                d = c
                c = Helper.rotate_left(b, 30)
                b = a
                a = tmp

            self.__h0 = (self.__h0 + a) & 0xFFFFFFFF
            self.__h1 = (self.__h1 + b) & 0xFFFFFFFF
            self.__h2 = (self.__h2 + c) & 0xFFFFFFFF
            self.__h3 = (self.__h3 + d) & 0xFFFFFFFF
            self.__h4 = (self.__h4 + e) & 0xFFFFFFFF

    def get_hash(self) -> str:
        """
        Returns SHA1 hash
        """
        self.__main_part()
        return f"{self.__h0:08x}{self.__h1:08x}{self.__h2:08x}{self.__h3:08x}{self.__h4:08x}"
