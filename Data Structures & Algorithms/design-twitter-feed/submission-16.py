class Twitter:
    # because we may follow/unfollow people frequently, we should
    # only construct the feed when it is queried, not whenever a
    # follow/unfollow update occurs
    # thus, during the follows, unfollows, and posts, we just need to
    # update in place.
    # maybe an optimization we can make is limiting the tweets
    # a person can have to 10 most recents
    # therefore we don't need to scan so many tweets when deciding
    # what to populate a news feed with
    
    # map of user -> [following]
    # map of user -> priority queue of tweets
    # it needs to be a minheap so we can pop the lowest timestamp
    # 
    def __init__(self):
        self.following = defaultdict(set)
        self.tweets = defaultdict(list)
        self.time = 0

    def postTweet(self, userId: int, tweetId: int) -> None:
        # insert the tweet
        heapq.heappush(self.tweets[userId], (self.time, tweetId))
        self.time+=1
        
        # check if exceeds size
        if len(self.tweets[userId]) > 10:
            heapq.heappop(self.tweets[userId])


    def getNewsFeed(self, userId: int) -> List[int]:
        # convert set to list
        users = [userId] + list(self.following[userId])
        #print(users)
        feed = []
        # get the top 10
        # but since they're minheaps, you have to dump everything
        # potential for optimization by having a minheap and maxheap?
        for user in users:
            for tweet in self.tweets[user]:
                heapq.heappush(feed, tweet)
                if len(feed) > 10:
                    heapq.heappop(feed)
        #print(feed)
        # order feed
        feed.sort(key=lambda x: x[0], reverse=True)
        #print(feed)
        if not feed:
            return []
        out = []
        for item in feed:
            out.append(item[1])
        
        return out


    def follow(self, followerId: int, followeeId: int) -> None:
        if followerId != followeeId:
            self.following[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followeeId in self.following[followerId]:
            self.following[followerId].remove(followeeId)
