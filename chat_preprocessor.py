import re
import pandas as pd

def preprocess(data):
    patterns = r'\d{1,2}/\d{1,2}/\d{2,4},\s\d{1,2}:\d{2}\s-\s'

    mes = re.split(patterns, data)[4:]
    dates = re.findall(patterns, data)[3:]

    df = pd.DataFrame({'user_message': mes, 'date': dates})
    df['date'] = pd.to_datetime(df['date'], format='%d/%m/%y, %H:%M - ')

    user = []
    messages = []

    for message in df['user_message']:
        entry = re.split(r'([\w\W]+?):\s', message)
        if entry[1:]:
            user.append(entry[1])
            messages.append(entry[2])
        else:
            user.append('group_notification')
            messages.append(entry[0])

    df['user'] = user
    df['message'] = messages
    df.drop(columns=['user_message'], inplace=True)

    df["Year"] = df['date'].dt.year
    df['Month'] = df['date'].dt.month_name()
    df['Day'] = df['date'].dt.day
    df['Hour'] = df['date'].dt.hour
    df['Minute'] = df['date'].dt.minute


    return df
