import tweepy

import json
API_KEY = "n7uu8IpLR5Jx5T5D6Lb8B7Ad9"
API_SECRET_KEY = "9y0TVMqjw6ZO6l2occx5dNxxv5gPA1nhYXSS0fJ7FYdvwafSMk"
BEARER_TOKEN = "AAAAAAAAAAAAAAAAAAAAAOXA3gEAAAAAypzTju7ex9Sf2nGL2ZsSOSRoGAo%3DDXXUbX5vlkeiOZWdjhAcG4kVLxLOsDUwVh64U34Wu4KnodEOof"
ACCESS_TOKEN = "1732405069037891585-iVAlhQA9YFC1YoDG9QMIMHQTirSyXl"
ACCESS_TOKEN_SECRET = "kMHn1s8tiBXUh46QtROIm92B3K6PANEF5CyWe2kt6pTmi"


if __name__ == "__main__":
    try:
        twitter_client = tweepy.Client(
            bearer_token=BEARER_TOKEN,
            access_token_secret=ACCESS_TOKEN_SECRET,
            consumer_key=API_KEY,
            consumer_secret=API_SECRET_KEY,
            access_token=ACCESS_TOKEN,
            wait_on_rate_limit=True,
        )

        user = twitter_client.get_user(username="sundarpichai")

        user_id = user.data.id

        # get tweets
        tweets  = twitter_client.get_users_tweets(
            id = user_id,
            max_results=50, # for people who got the output -> 50
            tweet_fields=['created_at', 'public_metrics', 'text']
        )

        # save the tweets to json file
        with open("extracted_tweets.json", "w", encoding="utf-8") as json_file:
            # [].map(e=>e.toString())
            json.dump([tweet.data for tweet in tweets.data], json_file, indent=4)
    except Exception as e:
        print(f"An unexpected error occurred: {e}")


