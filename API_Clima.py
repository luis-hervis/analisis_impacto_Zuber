import requests
from bs4 import BeautifulSoup
import pandas as pd

url='https://practicum-content.s3.us-west-1.amazonaws.com/data-analyst-eng/moved_chicago_weather_2017.html'

response =  requests.get(url)

soup = BeautifulSoup(response.text, 'html.parser')

table = soup.find('table', attrs={'id': 'weather_records'})

headers = []
for th in table.find_all('th'):
    headers.append(th.text.strip())

data = []
for row in table.find_all('tr')[1:]:
    row_data = []
    for td in row.find_all('td'):
        row_data.append(td.text.strip())
    data.append(row_data)

weather_records = pd.DataFrame(data, columns=headers)

print(weather_records)