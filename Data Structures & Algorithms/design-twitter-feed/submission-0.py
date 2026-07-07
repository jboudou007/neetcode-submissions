"""
U: We are building a simplified version of Twitter where users can post tweets, follow/unfollow and are able to see
the 10 most recent tweets in the user's news feed.

M: Input
    ["Twitter", "postTweet", "getNewsFeed", "follow", "postTweet", "getNewsFeed", "unfollow", "getNewsFeed"]
    [[], [1, 5], [1], [1, 2], [2, 6], [1], [1, 2], [1]]
    Output
    [null, null, [5], null, null, [6, 5], null, [5]]
P: The data structures used will be hashmaps and heaps
    We will need a global time counter to timestamp tweets
    A hashmap that will store the tweets where each user id will be mapped to their (time of tweet, tweed id)
    A hahsmap that will store the follows where each user id will be mapped to their followeeIds

    We post a tweet by appending the time of tweet and twitter id(time of tweet, tweed id) to the corresponding user id key 


    When calling getNewsFeed(user):
        We get the latest tweets from the user + followees
        we use a max heap to grab the top 10 most recent

        we create a heap
        get all the people

        for each unique id in people
        grab the time, tid in tweets (the first 10)
            push them into the heap

        return heappop the n smalest     
I
R
E
"""
class Twitter:

    def __init__(self):
        self.time = 0
        self.tweets = defaultdict(list)
        self.follows = defaultdict(set)
        

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweets[userId].append((self.time, tweetId))
        self.time -= 1   #we want to decrement the time so the next tweet will be recent

        

    def getNewsFeed(self, userId: int) -> List[int]:
        heap = []
        people = self.follows[userId] | {userId} #including it self

        for uid in people:
            for time, tid in self.tweets[uid][-10:]: #we want the last 10
                heapq.heappush(heap, (time, tid))

        return [tid for time, tid in heapq.nsmallest(10, heap)]        



        

    def follow(self, followerId: int, followeeId: int) -> None:
        if followerId != followeeId:
            self.follows[followerId].add(followeeId)
        

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followerId != followeeId:
            self.follows[followerId].discard(followeeId)
        


# Your Twitter object will be instantiated and called as such:
# obj = Twitter()
# obj.postTweet(userId,tweetId)
# param_2 = obj.getNewsFeed(userId)
# obj.follow(followerId,followeeId)
# obj.unfollow(followerId,followeeId)