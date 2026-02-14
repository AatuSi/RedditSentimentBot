import praw
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
import time

# 1. Configuration - Plug in your credentials here
CLIENT_ID = 'YOUR_CLIENT_ID'
CLIENT_SECRET = 'YOUR_CLIENT_SECRET'
USER_AGENT = 'SentimentBot/1.0 by u/YOUR_USERNAME'
USERNAME = 'YOUR_BOT_USERNAME'
PASSWORD = 'YOUR_BOT_PASSWORD'

# 2. Initialize Reddit and Sentiment Analyzer
reddit = praw.Reddit(
    client_id=CLIENT_ID,
    client_secret=CLIENT_SECRET,
    user_agent=USER_AGENT,
    username=USERNAME,
    password=PASSWORD
)

analyzer = SentimentIntensityAnalyzer()
TARGET_USER = "Fresh_Perspective161"


def monitor_user():
    print(f"Monitoring comments from u/{TARGET_USER}...")

    try:
        # 2. Focus the stream on a specific Redditor
        redditor = reddit.redditor(TARGET_USER)

        for comment in redditor.stream.comments(skip_existing=True):
            # Analyze sentiment
            score = analyzer.polarity_scores(comment.body)['compound']

            print(f"New comment: '{comment.body[:40]}...' | Sentiment: {score}")

            # 3. Trigger based on sentiment
            if score <= -0.7:
                print("Extreme negative sentiment detected. Sending alert...")
                # Construct the full URL
                full_link = f"https://www.reddit.com{comment.permalink}"

                # Draft the message body with Markdown formatting
                message_text = (
                    f"Teit kommentin joka oli turhan negatiivinen.\n\n"
                    f"Ihmisille suuttuminen internetissä ei ole sen arvoista. Se ei saa sua näyttämään älykkäämmältä, se ei muuta heidän mieltään ja tulet vain häpeämään sitä myöhemmin.\n\n"
                    f"Puhu aina ystävällisesti kaikille. Ei siinä etteikö internetistä löytyisi sellaisia ihmisiä, joille ei huvittaisi puhua nätisti. Järkevämpi on olla sanomatta sellaisille ihmisille mitään. Näin voit olla tyytyväinen siitä jalanjäljestä, jonka jätät internettiin.\n\n"
                    f"Ellei tämä ole virhe. \n\n"
                    f"**Konteksti:** [View your comment here]({full_link})"
                )

                # Send the message
                reddit.redditor(TARGET_USER).message(
                    subject="Huomio kommentistasi",
                    message=message_text
                )
                print(f"Alert sent for comment: {full_link}")

    except Exception as e:
        print(f"Error: {e}")
        time.sleep(30)
        monitor_user()


if __name__ == "__main__":
    monitor_user()


# A bot for analyzing the sentiment of comments made by me, the developer, on Reddit. Messages me if a comment I made is too negative. Will not be used to monitor or message other users
# SentimentAnalysisBot