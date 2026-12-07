# Design Twitter
# Medium
# Topics
# Company Tags
# Hints

# Implement a simplified version of Twitter which allows users to post tweets, follow/unfollow each other, and view the 10 most recent tweets within their own news feed.

# Users and tweets are uniquely identified by their IDs (integers).

# Implement the following methods:

# Twitter() Initializes the twitter object.
# void postTweet(int userId, int tweetId) Publish a new tweet with ID tweetId by the user userId. You may assume that each tweetId is unique.
# List<Integer> getNewsFeed(int userId) Fetches at most the 10 most recent tweet IDs in the user's news feed. Each item must be posted by users who the user is following or by the user themself. Tweets IDs should be ordered from most recent to least recent.
# void follow(int followerId, int followeeId) The user with ID followerId follows the user with ID followeeId.
# void unfollow(int followerId, int followeeId) The user with ID followerId unfollows the user with ID followeeId.

# Example 1:

# Input:
# ["Twitter", "postTweet", [1, 10], "postTweet", [2, 20], "getNewsFeed", [1], "getNewsFeed", [2], "follow", [1, 2], "getNewsFeed", [1], "getNewsFeed", [2], "unfollow", [1, 2], "getNewsFeed", [1]]

# Output:
# [null, null, null, [10], [20], null, [20, 10], [20], null, [10]]

# Explanation:
# Twitter twitter = new Twitter();
# twitter.postTweet(1, 10); // User 1 posts a new tweet with id = 10.
# twitter.postTweet(2, 20); // User 2 posts a new tweet with id = 20.
# twitter.getNewsFeed(1);   // User 1's news feed should only contain their own tweets -> [10].
# twitter.getNewsFeed(2);   // User 2's news feed should only contain their own tweets -> [20].
# twitter.follow(1, 2);     // User 1 follows user 2.
# twitter.getNewsFeed(1);   // User 1's news feed should contain both tweets from user 1 and user 2 -> [20, 10].
# twitter.getNewsFeed(2);   // User 2's news feed should still only contain their own tweets -> [20].
# twitter.unfollow(1, 2);   // User 1 unfollows user 2.
# twitter.getNewsFeed(1);   // User 1's news feed should only contain their own tweets -> [10].

# Constraints:

# 1 <= userId, followerId, followeeId <= 500
# 0 <= tweetId <= 10^4
# All the tweets have unique IDs.
# At most 3 * 10^4 calls will be made to postTweet, getNewsFeed, follow, and unfollow.
# A user cannot follow themself.



# Topics

# Hash Table Linked List Design Heap (Priority Queue)


# Recommended Time & Space Complexity

# You should aim for a solution with O(nlogn) time for each getNewsFeed() function call, O(1) time for the remaining methods, and O((N * m) + (N * M) + n) space, where n is the number of followeeIds associated with the userId, m is the maximum number of tweets by any user, N is the total number of userIds, and M is the maximum number of followees for any user.



# Hint 1

# Can you think of a data structure to store all the information, such as userIds and corresponding followeeIds, or userIds and their tweets? Maybe you should think of a hash data structure in terms of key-value pairs. Also, can you think of a way to determine that a tweet was posted before another tweet?



# Hint 2

# We use a hash map followMap to store userIds and their unique followeeIds as a hash set. Another hash map, tweetMap, stores userIds and their tweets as a list of (count, tweetId) pairs. A counter count, incremented with each tweet, tracks the order of tweets. The variable count is helpful in distinguishing the time of tweets from two users. This way of storing data makes the functions follow(), unfollow(), and postTweet() run in O(1). Can you think of a way to implement getNewsFeed()? Maybe consider a brute force approach and try to optimize it.



# Hint 3

# A naive solution would involve taking the tweets of the userId and its followeeIds into a list, sorting them in descending order based on their count values, and returning the top 10 tweets as the most recent ones. Can you think of a more efficient approach that avoids collecting all tweets and sorting? Perhaps consider a data structure and leverage the fact that each user's individual tweets list is already sorted.



# Hint 4

# We can use a Max-Heap to efficiently retrieve the top 10 most recent tweets. For each followee and the userId, we insert their most recent tweet from the tweetMap into the heap, along with the tweet's count and its index in the tweet list. This index is necessary because after processing a tweet, we can insert the next most recent tweet from the same user's list. By always pushing and popping tweets from the heap, we ensure that the 10 most recent tweets are retrieved without sorting all tweets.



# Company Tags
# Seen this question in a real interview?
# Yes
# No
# Acceptance Rate
# 39.1%


from typing import List
import heapq
import traceback
from collections import defaultdict


class Twitter:

    def __init__(self):
        self.tweets = defaultdict(list)
        self.tweet_count = 0
        self.following = defaultdict(set)
        self.feed_count = 10

    def post_tweet(self, userId: int, tweetId: int) -> None:
        self.tweet_count += 1
        self.tweets[userId].append((self.tweet_count, tweetId))
        

    def get_news_feed(self, userId: int) -> List[int]:
        # filter by following and self
        # sort by most to least recent by taking the last of every user into a heap and counting backwards from each last tweet until we have self.feed_count amount of tweets
        heap = []
        userIds = list(self.following[userId])
        userIds.append(userId)

        # start with each user's newest tweet
        for uid in userIds:
            if self.tweets[uid]:                       # skip users with no tweets
                i = len(self.tweets[uid]) - 1          # position of their last tweet
                time, tweet = self.tweets[uid][i]
                heap.append((-time, tweet, uid, i))    # -time so the newest pops first
        heapq.heapify(heap)

        feed = []
        while heap and len(feed) < self.feed_count:
            _, tweet, uid, i = heapq.heappop(heap)     # newest tweet left
            feed.append(tweet)
            if i > 0:                                  # that user has an older tweet
                time, older = self.tweets[uid][i - 1]
                heapq.heappush(heap, (-time, older, uid, i - 1))
        return feed

    def follow(self, followerId: int, followeeId: int) -> None:
        self.following[followerId].add(followeeId)
        

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.following[followerId].discard(followeeId) # discard instead of remove avoids if not in checks
        


# run from the repo root: python3 -m priority_queue_or_heap.design_twitter
# each test is a list of calls; ("feed", user, expected) checks get_news_feed

def many_users():
    # 500 users each post 20 tweets, taking turns; user 1 follows everyone else
    ops, tid = [], 0
    for _ in range(20):
        for u in range(1, 501):
            ops.append(("post", u, tid))
            tid += 1
    for u in range(2, 501):
        ops.append(("follow", 1, u))
    ops.append(("feed", 1, list(range(tid - 1, tid - 11, -1))))       # the 10 newest overall
    ops.append(("feed", 2, list(range(tid - 499, -1, -500))[:10]))     # user 2 only sees their own
    return ops

def follow_then_unfollow_all():
    # user 1 posts 5 tweets, follows 499 users who each post once, then unfollows them all
    ops = [("post", 1, t) for t in range(5)]
    for u in range(2, 501):
        ops.append(("follow", 1, u))
        ops.append(("post", u, 1000 + u))
    ops.append(("feed", 1, [1500, 1499, 1498, 1497, 1496, 1495, 1494, 1493, 1492, 1491]))
    for u in range(2, 501):
        ops.append(("unfollow", 1, u))
    ops.append(("feed", 1, [4, 3, 2, 1, 0]))
    return ops

def one_user_many_tweets():
    # one user posts 10,000 tweets, then 10,000 feed calls; ids count down so newest has the smallest id
    ops = [("post", 1, 10000 - t) for t in range(10000)]
    ops += [("feed", 1, list(range(1, 11)))] * 10000
    return ops

def big_follow_list_feed_spam():
    # user 1 follows 499 users who never post, then calls the feed 20,000 times
    ops = [("post", 1, 7)] + [("follow", 1, u) for u in range(2, 501)]
    ops += [("feed", 1, [7])] * 20000
    return ops

tests = [
    ("example 1", [("post", 1, 10), ("post", 2, 20), ("feed", 1, [10]), ("feed", 2, [20]),
                   ("follow", 1, 2), ("feed", 1, [20, 10]), ("feed", 2, [20]),
                   ("unfollow", 1, 2), ("feed", 1, [10])]),
    ("user with no tweets", [("feed", 1, [])]),
    ("follows someone with no tweets", [("follow", 1, 2), ("post", 1, 5), ("feed", 1, [5])]),
    ("only followee tweets", [("follow", 1, 2), ("post", 2, 3), ("post", 2, 4), ("feed", 1, [4, 3])]),
    ("fewer than 10 tweets", [("post", 1, 1), ("post", 1, 2), ("post", 1, 3), ("feed", 1, [3, 2, 1])]),
    ("exactly 10 tweets", [("post", 1, t) for t in range(10)] + [("feed", 1, list(range(9, -1, -1)))]),
    ("11 tweets: oldest drops off", [("post", 1, t) for t in range(11)] + [("feed", 1, list(range(10, 0, -1)))]),
    ("tweet id 0", [("post", 1, 0), ("feed", 1, [0])]),
    ("order is by time, not by id", [("post", 1, 9), ("post", 2, 1), ("post", 1, 5), ("follow", 1, 2),
                                     ("feed", 1, [5, 1, 9])]),
    ("follow after posting shows old tweets", [("post", 2, 1), ("post", 2, 2), ("post", 1, 3),
                                               ("follow", 1, 2), ("feed", 1, [3, 2, 1])]),
    ("unfollow hides old tweets too", [("follow", 1, 2), ("post", 2, 1), ("post", 1, 2),
                                       ("unfollow", 1, 2), ("feed", 1, [2])]),
    ("follow is one-way", [("follow", 1, 2), ("post", 1, 1), ("post", 2, 2),
                           ("feed", 1, [2, 1]), ("feed", 2, [2])]),
    ("not passed on (follow of a follow)", [("follow", 1, 2), ("follow", 2, 3), ("post", 3, 1),
                                            ("post", 2, 2), ("feed", 1, [2]), ("feed", 2, [2, 1])]),
    ("follow twice, unfollow once", [("follow", 1, 2), ("follow", 1, 2), ("post", 2, 1),
                                     ("unfollow", 1, 2), ("feed", 1, [])]),
    ("unfollow someone not followed", [("post", 1, 1), ("unfollow", 1, 2), ("unfollow", 3, 1),
                                       ("feed", 1, [1])]),
    ("refollow after unfollow", [("post", 2, 1), ("follow", 1, 2), ("unfollow", 1, 2),
                                 ("follow", 1, 2), ("feed", 1, [1])]),
    ("mixing 3 users, top 10 of 15", [("follow", 1, 2), ("follow", 1, 3)] +
        [("post", 1 + t % 3, t) for t in range(15)] +
        [("feed", 1, list(range(14, 4, -1))), ("feed", 2, [13, 10, 7, 4, 1]), ("feed", 3, [14, 11, 8, 5, 2])]),
    ("one user floods, other's old tweet drops off", [("follow", 1, 2), ("post", 2, 100)] +
        [("post", 1, t) for t in range(10)] + [("feed", 1, list(range(9, -1, -1)))]),
    ("old followee tweet still in top 10", [("follow", 1, 2)] + [("post", 1, t) for t in range(9)] +
        [("post", 2, 100), ("post", 1, 9)] + [("feed", 1, [9, 100, 8, 7, 6, 5, 4, 3, 2, 1])]),
    ("feed doesn't change anything", [("post", 1, 1), ("feed", 1, [1]), ("feed", 1, [1]),
                                      ("post", 1, 2), ("feed", 1, [2, 1])]),
    ("500 users x 20 tweets", many_users()),
    ("follow/unfollow 499 users", follow_then_unfollow_all()),
    ("10,000 tweets + 10,000 feeds", one_user_many_tweets()),
    ("499 silent followees, 20,000 feeds", big_follow_list_feed_spam()),
]

passed = 0
for name, ops in tests:
    why, feeds = "", 0
    try:
        twi = Twitter()
        for step, op in enumerate(ops):
            if op[0] == "post":
                twi.post_tweet(op[1], op[2])
            elif op[0] == "follow":
                twi.follow(op[1], op[2])
            elif op[0] == "unfollow":
                twi.unfollow(op[1], op[2])
            else:
                feeds += 1
                got = twi.get_news_feed(op[1])
                if got != op[2]:
                    why = f"  call #{step + 1} get_news_feed({op[1]}): got {got}, expected {op[2]}"
                    break
        ok = why == ""
        shown = f"{len(ops)} calls, {feeds} feeds checked"
    except Exception as e:
        where = traceback.extract_tb(e.__traceback__)[-1]     # the line that actually raised
        ok, shown = False, f'ERROR {type(e).__name__}: {e}  (line {where.lineno}: {where.line})'
    passed += ok
    print(f"{'PASS' if ok else 'FAIL'}  {name} -> {shown}{why}")

print(f"{passed}/{len(tests)} passed")
