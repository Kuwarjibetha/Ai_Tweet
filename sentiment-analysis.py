import json
import time

from run_prompt import execute_gemini

with open("extracted_tweets.json","r",encoding="utf-8") as extracted_tweets_file:
    extracted_tweets = json.load(extracted_tweets_file)

    analyzed_tweets = []

    for i, tweet in enumerate(extracted_tweets,start=1):
        time.sleep(5)
        sentiment_analysis_prompt = f"""
            Tweet: {tweet["text"]}
            like_count: {tweet["public_metrics"]["like_count"]}
            retweet_count: {tweet["public_metrics"]["retweet_count"]}
            reply_count: {tweet["public_metrics"]["reply_count"]}
            impression_count: {tweet["public_metrics"]["impression_count"]}
            Read the tweet with regard to its public reception and provide keywords and sentiment analysis score
        """.strip()
        out = execute_gemini(sentiment_analysis_prompt)
        try:
          out_dict = json.loads(out)
        except json.JSONDecodeError:
             print("Warning:Gemini output is not valid JSON:",out)
             continue
        out_dict["tweet"] = tweet["text"]
        analyzed_tweets.append(out_dict)

        print(f"✅ Processed tweet {i}/{len(extracted_tweets)}")

    with open("analyzed_tweets.json", "w",encoding="utf-8") as analyzed_tweets_file:
        json.dump(analyzed_tweets, analyzed_tweets_file,indent=4,ensure_ascii=False)
    print("Analyzed tweets saved to analyzed_tweets.json")
