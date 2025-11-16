from typing import Union
from main_alg import SHA1Main
from blocks import BlockList
from padding import Padding


HashableData = Union[str, int, float, bool, tuple, frozenset, bytes]


def sha1(val: HashableData) -> str:
    """
    Wrapper for SHA1
    :param val: data to hash
    :return: hashed data
    """
    padding = Padding(val)
    blocks = BlockList(padding)
    sha1_main = SHA1Main(blocks)
    return sha1_main.get_hash()
