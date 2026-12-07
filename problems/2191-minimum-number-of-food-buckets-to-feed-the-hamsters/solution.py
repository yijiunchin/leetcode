class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        if (
            hamsters == 'H'
            or hamsters.startswith('HH')
            or hamsters.endswith('HH')
            or 'HHH' in hamsters
        ):
            return -1
        return hamsters.count('H') - hamsters.count('H.H')
