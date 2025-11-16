from constants import BLOCK_LEN
from padding import Padding


class BlockList:
    """
    An iterable class to hold blocked data
    """

    def __init__(self, padded: Padding):
        self.num_blocks: int = padded.blocks
        self.padded: str = padded.pad()

    def __iter__(self):
        """Making iterator for BlockList"""
        for block_idx in range(self.num_blocks):
            start = block_idx * BLOCK_LEN
            end = BLOCK_LEN * (block_idx + 1)
            yield self.padded[start:end]

    def __len__(self):
        return self.num_blocks
