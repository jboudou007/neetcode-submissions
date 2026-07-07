class TimeMap:

    def __init__(self):
        self.mapper = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.mapper[key].append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:
        values = self.mapper[key]
        left, right = 0, len(values) - 1
        result = ""

        while left <= right:
            mid = (left + right) // 2
            if values[mid][0] == timestamp:
                return values[mid][1]
            elif values[mid][0] < timestamp:
                result = values[mid][1]
                left = mid + 1
            else:
                right = mid - 1

        return result

        
