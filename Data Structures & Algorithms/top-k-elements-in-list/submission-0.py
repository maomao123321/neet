class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        heap = []

        for n in nums:
            count[n] = count.get(n,0)+1

        for n,c in count.items():
            heapq.heappush(heap,(c,n))
            # Heap 可以存储 tuple，并且优先比较 tuple 的第一个元素。所以我们把频率 c 放在前面，数字 n 放在后面。如果频率相同，再比较数字。

            if len(heap) > k:
                heapq.heappop(heap)

        return [n for c,n in heap]
