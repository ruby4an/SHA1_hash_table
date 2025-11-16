import pickle
import struct
from constants import BLOCK_LEN, END_LEN
from math import ceil
from helper import Helper


class Padding:
    """
    Class to pad data into n 512-byte blocks. Only default immutable types are supported.
    """

    def __init__(self, data):
        self.data = data
        self.binary: str = self.__to_binary()
        self.length: int = self.__get_length()
        self.blocks: int = self.__calc_blocks()

    def __normalize_data(self):
        if isinstance(self.data, frozenset):
            return tuple(sorted(self.data))
        return self.data

    def __to_binary(self):
        """Universal function to convert data to binary string"""

        if isinstance(self.data, str):
            return "".join(format(byte, "08b") for byte in self.data.encode("utf-8"))

        elif isinstance(self.data, bytes):
            return "".join(format(byte, "08b") for byte in self.data)

        elif isinstance(self.data, bool):
            return "1" if self.data else "0"

        elif isinstance(self.data, int):
            if self.data >= 0:
                return bin(self.data)[2:]
            else:
                byte_len = 8
                bytes_data = self.data.to_bytes(byte_len, byteorder="big", signed=True)
                return "".join(format(byte, "08b") for byte in bytes_data)

        elif isinstance(self.data, float):
            bytes_data = struct.pack("d", self.data)
            return "".join(format(byte, "08b") for byte in bytes_data)

        elif isinstance(self.data, (tuple, frozenset)):
            data = self.__normalize_data()
            serialized = pickle.dumps(data)
            return "".join(format(byte, "08b") for byte in serialized)

        else:
            raise TypeError(f"Data type {type(self.data).__name__} not supported")

    def __get_length(self):
        """Calculates the length of the data"""
        if isinstance(self.data, str):
            return len(self.data.encode("utf-8")) * 8

        elif isinstance(self.data, bytes):
            return len(self.data) * 8

        elif isinstance(self.data, bool):
            return 1

        elif isinstance(self.data, int):
            if self.data < 0:
                return 64
            else:
                return self.data.bit_length()

        elif isinstance(self.data, float):
            return 64

        elif isinstance(self.data, (tuple, frozenset)):
            data = self.__normalize_data()
            serialized = pickle.dumps(data)
            return len(serialized) * 8
        else:
            raise TypeError(f"Data type {type(self.data).__name__} not supported")

    def __calc_blocks(self):
        """
        Calculates the number of 512-byte blocks
        :return:
        """
        return ceil((self.length + 1 + 64) / 512)

    def __zeroes(self):
        """Returns needed string of zeros"""
        return "0" * (self.blocks * BLOCK_LEN - END_LEN - 1 - len(self.binary))

    def pad(self):
        """
        Prepares data for hash calculation
        """
        return (
            self.binary + "1" + self.__zeroes() + Helper.get_big_endian64(self.length)
        )
