import pandas as pd
import datetime as dt

df = pd.read_csv(r'c:\Users\HP\Desktop\Data X labs internship\Titilayo(task 1)-data cleaning and preprocessing\netflix_titles.csv')
print(df.isnull().sum())
df.drop_duplicates()
print(df.dtypes)
print(df.dtypes)
df['date_added'] = pd.to_datetime(df['date_added'],errors ='coerce')
print(df['duration'].unique())
df['duration_minutes'] = df['duration'].str.extract(r'(\d+)\s*min')
df['duration_seasons'] = df['duration'].str.extract(r'(\d+)\s*Season')
df.fillna(
    {
        'director':'not specified',
        'cast':'not specified',
        'country' : 'not specified',
        'date_added' : 'not specified',
        'rating' : 'not specified',
        'duration' : 'not specified',
        'duration_minutes' : 'not specified',
        'duration_seasons' : 'not specified'
    },inplace=True
)
df.to_csv(r'c:\Users\HP\Desktop\Data X labs internship\Titilayo(task 1)-data cleaning and preprocessing\\cleaned_dataset.csv',index=False)