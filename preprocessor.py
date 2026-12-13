import pandas as pd
import re

def preprocess(data):
    message_pattern = r'\[\d{1,2}/\d{1,2}/\d{2,4},\s\d{1,2}:\d{2}:\d{2}\s(?:AM|PM)\]\s'

    messages = re.split(message_pattern, data)[1:]

    date_pattern = r'\d{1,2}/\d{1,2}/\d{2,4},\s\d{1,2}:\d{2}:\d{2}\s(?:AM|PM)'

    dates = re.findall(date_pattern, data)

    dates = [date + ' ' for date in dates]

    df = pd.DataFrame({'user_messages': messages, 'message_dates': dates})

    df['message_dates'] = pd.to_datetime(
        df['message_dates'].str.strip(),
        format='%m/%d/%y, %I:%M:%S %p'
    )

    df.rename(columns={'message_dates': 'dates'}, inplace=True)

    users = []
    messages = []

    for message in df['user_messages']:
        entry = re.split(r'([\w\W]+?):\s', message)
        if entry[1:]:
            users.append(entry[1])
            messages.append(entry[2])
        else:
            users.append('group_notification')
            messages.append(entry[0])

    df['user'] = users
    df['message'] = messages

    df.drop(columns=['user_messages'], inplace=True)

    df['user'] = df['user'].replace('You', 'Manish')

    df['year'] = df['dates'].dt.year
    df['month'] = df['dates'].dt.month_name()
    df['day_name'] = df['dates'].dt.day_name()
    df['month_num'] = df['dates'].dt.month
    df['day'] = df['dates'].dt.day
    df['hour'] = df['dates'].dt.hour
    df['minutes'] = df['dates'].dt.minute

    period = []
    for hour in df[['day_name', 'hour']]['hour']:
        if hour == 23:
            period.append(str(hour) + '-' + str('00'))
        elif hour == 0:
            period.append(str('00') + '-' + str(hour+1))
        else:
            period.append(str(hour) + '-' + str(hour+1))

    df['period'] = period

    return df