
from urlextract import URLExtract
from wordcloud import WordCloud
import pandas as pd
from collections import Counter
import emoji
import re

extract = URLExtract()


# Check whether a message contains a media placeholder
def is_media_message(message):
    return bool(re.search(
        r'<(?:image|document|video|audio|sticker|media) omitted>',
        str(message),
        flags=re.IGNORECASE
    ))


# Load Hinglish stop words
def get_stop_words():
    with open('stop_hinglish.txt', 'r', encoding='utf-8') as f:
        return set(f.read().lower().split())


def fetch_stats(selected_user, df):

    if selected_user != 'Overall':
        df = df[df['user'] == selected_user]

    num_messages = df.shape[0]

    words = []
    for message in df['message']:
        words.extend(str(message).split())

    # Count all types of omitted media
    num_media_messages = df['message'].apply(
        is_media_message
    ).sum()

    links = []
    for message in df['message']:
        links.extend(extract.find_urls(str(message)))

    return num_messages, len(words), num_media_messages, len(links)


def most_busy_users(df):

    x = df['user'].value_counts().head()

    new_df = round(
        (df['user'].value_counts() / df.shape[0]) * 100, 2
    ).reset_index().rename(
        columns={'index': 'name', 'user': 'percent'}
    )

    return x, new_df


def create_wordcloud(selected_user, df):

    stop_words = get_stop_words()

    if selected_user != 'Overall':
        df = df[df['user'] == selected_user]

    temp = df[df['user'] != 'group_notification'].copy()

    # Remove media messages
    temp = temp[
        ~temp['message'].apply(is_media_message)
    ]

    def remove_stop_words(message):

        words = []

        for word in str(message).lower().split():

            word = re.sub(r'[^\w]', '', word)

            if word and word not in stop_words:
                words.append(word)

        return " ".join(words)

    temp['message'] = temp['message'].apply(remove_stop_words)

    text = temp['message'].str.cat(sep=" ")

    if not text.strip():
        text = "No meaningful words found"

    wc = WordCloud(
        width=500,
        height=500,
        min_font_size=10,
        background_color='white'
    )

    return wc.generate(text)


def most_common_words(selected_user, df):

    stop_words = get_stop_words()

    if selected_user != 'Overall':
        df = df[df['user'] == selected_user]

    temp = df[df['user'] != 'group_notification'].copy()

    # Remove media messages
    temp = temp[
        ~temp['message'].apply(is_media_message)
    ]

    words = []

    for message in temp['message']:

        for word in str(message).lower().split():

            word = re.sub(r'[^\w]', '', word)

            if (
                word
                and word not in stop_words
                and not word.isdigit()
            ):
                words.append(word)

    most_common_df = pd.DataFrame(
        Counter(words).most_common(20)
    )

    return most_common_df


def emoji_helper(selected_user, df):

    if selected_user != 'Overall':
        df = df[df['user'] == selected_user]

    emojis = []

    for message in df['message']:

        emojis.extend([
            item['emoji']
            for item in emoji.emoji_list(str(message))
        ])

    emoji_df = pd.DataFrame(
        Counter(emojis).most_common(),
        columns=[0, 1]
    )

    return emoji_df


def monthly_timeline(selected_user, df):

    if selected_user != 'Overall':
        df = df[df['user'] == selected_user]

    timeline = df.groupby(
        ['year', 'month_num', 'month']
    ).count()['message'].reset_index()

    time = []

    for i in range(timeline.shape[0]):

        time.append(
            timeline['month'].iloc[i] + "-" +
            str(timeline['year'].iloc[i])
        )

    timeline['time'] = time

    return timeline


def daily_timeline(selected_user, df):

    if selected_user != 'Overall':
        df = df[df['user'] == selected_user]

    daily_timeline = df.groupby(
        'only_date'
    ).count()['message'].reset_index()

    return daily_timeline


def week_activity_map(selected_user, df):

    if selected_user != 'Overall':
        df = df[df['user'] == selected_user]

    return df['day_name'].value_counts()


def month_activity_map(selected_user, df):

    if selected_user != 'Overall':
        df = df[df['user'] == selected_user]

    return df['month'].value_counts()


def activity_heatmap(selected_user, df):

    if selected_user != 'Overall':
        df = df[df['user'] == selected_user]

    user_heatmap = df.pivot_table(
        index='day_name',
        columns='period',
        values='message',
        aggfunc='count'
    ).fillna(0)

    return user_heatmap
