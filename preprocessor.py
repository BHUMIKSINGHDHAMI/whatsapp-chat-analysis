
import re
import pandas as pd


def preprocess(data):

    # Match WhatsApp timestamps:
    # [1/14/26, 11:27:25 AM]
    pattern = (
        r'\[\d{1,2}/\d{1,2}/\d{2,4},\s'
        r'\d{1,2}:\d{2}:\d{2}\s[AP]M\]\s'
    )

    # Split messages using timestamps
    messages = re.split(pattern, data)[1:]
    dates = re.findall(pattern, data)

    if not messages:
        raise ValueError(
            "No messages found. Please check the WhatsApp chat format."
        )

    # Remove brackets and trailing spaces from timestamps
    dates = [date.strip()[1:-1] for date in dates]

    df = pd.DataFrame({
        'user_message': messages,
        'message_date': dates
    })

    # Convert timestamps into datetime objects
    df['message_date'] = pd.to_datetime(
        df['message_date'],
        format='mixed'
    )

    df.rename(columns={'message_date': 'date'}, inplace=True)

    # Extract users and messages
    users = []
    message_texts = []

    for message in df['user_message']:

        entry = re.match(r'^(.*?):\s(.*)', message, flags=re.DOTALL)

        if entry:
            users.append(entry.group(1))
            message_texts.append(entry.group(2))
        else:
            users.append('group_notification')
            message_texts.append(message)

    df['user'] = users
    df['message'] = message_texts

    df.drop(columns=['user_message'], inplace=True)

    # Extract date information
    df['only_date'] = df['date'].dt.date
    df['year'] = df['date'].dt.year
    df['month_num'] = df['date'].dt.month
    df['month'] = df['date'].dt.month_name()
    df['day'] = df['date'].dt.day
    df['day_name'] = df['date'].dt.day_name()
    df['hour'] = df['date'].dt.hour
    df['minute'] = df['date'].dt.minute

    # Create hourly periods
    period = []

    for hour in df['hour']:

        if hour == 23:
            period.append('23-00')

        elif hour == 0:
            period.append('00-1')

        else:
            period.append(str(hour) + '-' + str(hour + 1))

    df['period'] = period

    return df
