class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        count = Counter(tasks)
        heap = [(cnt, task) for task, cnt in count.items()]
        heapq.heapify_max(heap)

        time = 0
        q = deque() # 


        while heap or q:
            time += 1
            if heap:
                count, task = heapq.heappop_max(heap)
                count -= 1
                if count > 0:
                    q.append((time + n, (count, task)))
            else:
                if q:
                    time = q[0][0]
            if q and time == q[0][0]:
                heapq.heappush_max(heap, q.popleft()[1])
        return time



