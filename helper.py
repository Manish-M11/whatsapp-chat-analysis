import wordcloud as word_cloud
import pandas as pd
from collections import Counter
import emoji

def fetch_stats(selected_user, df):

    if selected_user != 'Overall':
        df = df[df['user'] == selected_user]

    # fetch number of messages
    num_messages = df.shape[0]

    # fetch total numbers of words
    words = []
    for message in df['message']:
        words.extend(message.split())

    # fetch total number of media <album message>
    media_messages = df['message'].isin([ '<image omitted>\n','<album message>\n', '<video omitted>\n'])
    num_media_message = df[media_messages].shape[0]

    # deleted messages
    num_deleted_message = df[df['message'] == 'This message was deleted\n'].shape[0]

    return num_messages, len(words), num_media_message, num_deleted_message

def most_busy_users(df):
    x = df['user'].value_counts().head(4)
    percent_df = round((df['user'].value_counts()/df.shape[0])*100, 1)
    return x, percent_df


def df_word_cloud(selected_user, df):
    if selected_user != 'Overall':
        df = df[df['user'] == selected_user]

    temp = df[df['user'] != 'group_notification']

    f = open('stop_hinglish.txt', 'r')
    stop_words = f.read()

    def remove_stop_word(message):
        y = []
        for word in message.lower().split():
            if word not in stop_words:
                y.append(word)
        return " ".join(y)

    temp['message'] = temp['message'].apply(remove_stop_word)

    wc = word_cloud.WordCloud(width=500, height=500, min_font_size=10, background_color='white')
    df_wc = wc.generate(temp['message'].str.cat(sep=' '))

    return df_wc

def most_common_words(selected_user, df):
    if selected_user != 'Overall':
        df = df[df['user'] == selected_user]

    temp = df[df['user'] != 'group_notification']

    f = open('stop_hinglish.txt', 'r')
    stop_words = f.read()

    words = []

    for message in temp['message']:
        for word in message.lower().split():
            if word not in stop_words:
                words.append(word)


    return pd.DataFrame(Counter(words).most_common(30))

def monthly_timeline(selected_user, df):
    if selected_user != 'Overall':
        df = df[df['user'] == selected_user]

    timelines = df.groupby(['month', 'year']).count()['message'].reset_index()

    time = []
    for i in range(timelines.shape[0]):
        time.append(timelines['month'][i] + '-' + str(timelines['year'][i]))

    timelines['time'] = time

    return timelines

def emoji_helper(selected_user, df):
    if selected_user != 'Overall':
        df = df[df['user'] == selected_user]

    emojis = []

    for message in df['message']:
        for item in emoji.emoji_list(message):
            if item['emoji']:
                emojis.append(item['emoji'])

    emoji_df = pd.DataFrame(Counter(emojis).most_common(), columns=['emoji', 'count'])

    return emoji_df


def most_active_weekday(selected_user, df):
    if selected_user !=  'Overall':
        df = df[df['user'] == selected_user]

    return df['day_name'].value_counts()

def most_active_month(selected_user, df):
    if selected_user !=  'Overall':
        df = df[df['user'] == selected_user]

    return df['month'].value_counts()

def most_active_time(selected_user, df):
    if selected_user != 'Overall':
        df = df[df['user'] == selected_user]

    active_time = df.pivot_table(index='day_name', columns='period', values='message', aggfunc='count').fillna(0)

    return active_time



