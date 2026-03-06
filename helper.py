import pandas as pd
from urlextract import URLExtract
from wordcloud import WordCloud
import emoji

extract = URLExtract()

# ===============================
# 1. FETCH BASIC STATS
# ===============================
def fetch_stats(selected_user, df):

    if selected_user != 'Overall':
        df = df[df['user'] == selected_user]

    # number of messages
    num_messages = df.shape[0]

    # words
    words = []
    for message in df['message']:
        words.extend(message.split())

    # media messages
    num_media_messages = df[df['message'] == '<Media omitted>\n'].shape[0]

    # links shared
    links = []
    for message in df['message']:
        links.extend(extract.find_urls(message))

    return num_messages, len(words), num_media_messages, len(links)


# ===============================
# 2. MOST BUSY USERS
# ===============================
def most_busy_users(df):
    x = df['user'].value_counts().head()
    df_percent = round((df['user'].value_counts()/df.shape[0])*100,2).reset_index()
    return x, df_percent


# ===============================
# 3. WORDCLOUD
# ===============================
def create_wordcloud(selected_user, df):

    if selected_user != 'Overall':
        df = df[df['user'] == selected_user]

    wc = WordCloud(width=500, height=500, min_font_size=10, background_color='white')
    df_wc = wc.generate(df['message'].str.cat(sep=" "))
    return df_wc


# ===============================
# 4. MOST COMMON WORDS
# ===============================
def most_common_words(selected_user, df):

    if selected_user != 'Overall':
        df = df[df['user'] == selected_user]

    words = []
    for message in df['message']:
        words.extend(message.lower().split())

    common_df = pd.Series(words).value_counts().head(20).reset_index()
    common_df.columns = ['word', 'count']   # ⭐ IMPORTANT FIX

    return common_df

# ===============================
# 5. EMOJI ANALYSIS
# ===============================
def emoji_helper(selected_user, df):

    if selected_user != 'Overall':
        df = df[df['user'] == selected_user]

    emojis = []
    for message in df['message']:
        emojis.extend([c for c in message if c in emoji.EMOJI_DATA])

    emoji_df = pd.Series(emojis).value_counts().head().reset_index()
    emoji_df.columns = ['emoji', 'count']   # ⭐ FIX

    return emoji_df


def monthly_timeline(selected_user, df):

    if selected_user != 'Overall':
        df = df[df['user'] == selected_user]

    timeline = df.groupby(['Year', 'Month']).count()['message'].reset_index()

    time = []
    for i in range(timeline.shape[0]):
        time.append(timeline['Month'][i] + "-" + str(timeline['Year'][i]))

    timeline['time'] = time

    return timeline

def daily_timeline(selected_user, df):

    if selected_user != 'Overall':
        df = df[df['user'] == selected_user]

    daily_timeline = df.groupby('date').count()['message'].reset_index()
    daily_timeline.rename(columns={'date': 'only_date'}, inplace=True)

    return daily_timeline

def week_activity_map(selected_user, df):

    if selected_user != 'Overall':
        df = df[df['user'] == selected_user]

    return df['date'].dt.day_name().value_counts()

def month_activity_map(selected_user, df):

    if selected_user != 'Overall':
        df = df[df['user'] == selected_user]

    return df['Month'].value_counts()

def activity_heatmap(selected_user, df):

    if selected_user != 'Overall':
        df = df[df['user'] == selected_user]

    df['day_name'] = df['date'].dt.day_name()
    df['hour'] = df['date'].dt.hour

    user_heatmap = df.pivot_table(index='day_name',
                                   columns='hour',
                                   values='message',
                                   aggfunc='count').fillna(0)

    return user_heatmap

