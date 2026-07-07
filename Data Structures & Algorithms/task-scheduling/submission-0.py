"""
U: We are given a list of CPU tasks. each labeled with a letter from A to Z and a number n(representing the cooldown period)
    the goal is to schedule taks such that no two same tasks are within the same n units of time
    each task takes 1 unit of time
    you can stay idle if needed

    Return the least number of total time units required to finish all tasks.

M: Input: tasks = ["A","A","A","B","B","B"], n = 2

    Output: 8

    Explanation: A possible sequence is: A -> B -> idle -> A -> B -> idle -> A -> B.

P: Use an empty hashmap
    Count the frequency of each tasks and map them in the hashmap
    create a maxheap out of the count of each frequency from the values in hashmap
    use a cooldown queue to track tasks that are cooling down and when they can be scheduled again
    at each time unit
    
    if the heap is not empty: pop the most frequent task, run it and decrement its count
        if more exexution are needed push it into the cooldown queue with a timestamp time + n
    if the cooldown queue has tasks whose cooldown expired(time == available_time), push them back to the heap

    make sure to increment the time at each step
    continue until both heap and cooldown queue are empty

I
R
E: Time O(n log k) where n is the number of tasks and k is the number of unique tasks and space O(k) for heap plus the cooldown queue
"""
class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        freq = Counter(tasks)
        max_heap = [-count for count in freq.values()]
        heapq.heapify(max_heap)

        cooldown = deque()
        time = 0

        while max_heap or cooldown:
            time += 1

            if max_heap:
                count = heapq.heappop(max_heap)
                if count + 1 < 0:
                    cooldown.append((time + n, count + 1))

            if cooldown and cooldown[0][0] == time:
                heapq.heappush(max_heap, cooldown.popleft()[1])

        return time                

        