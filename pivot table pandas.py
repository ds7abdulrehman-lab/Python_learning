import pandas as pd

data = {
    'Name': ['Ali', 'Sara', 'John', 'Zain', 'Emma', 'Hina', 'Omar', 'Usman'],
    'Age': [23, 25, 22, 24, 21, 26, 28, 23],
    'Marks': [85, 90, 78, 88, 95, 67, 72, 81],
    'City': ['Lahore', 'Karachi', 'Islamabad', 'Lahore', 'Karachi', 'Islamabad', 'Lahore', 'Karachi'],
    'Gender': ['M', 'F', 'M', 'M', 'F', 'F', 'M', 'M']
}

df = pd.DataFrame(data)
print(df)


pivot_1 = df.pivot_table(values='Marks', index='City', aggfunc='mean')
print(pivot_1)

pivot_2 = df.pivot_table(values='Marks', index=['City', 'Gender'], aggfunc='mean')
print(pivot_2)

pivot_3 = df.pivot_table(values='Name', index= 'City', aggfunc='count')
print(pivot_3)

pivot_4 = df.pivot_table(values=['Marks', 'Age'], index=['City','Gender'], aggfunc=['mean','max'])
print(pivot_4)
df['Result'] = df['Marks'].apply(lambda x: 'Pass' if x >= 80 else 'Fail')

pivot_5 = df.pivot_table(values='Name', index='City', columns='Result', aggfunc='count', fill_value=0)
print(pivot_5)
