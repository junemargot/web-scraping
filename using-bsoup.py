import requests
from bs4 import BeautifulSoup

# 1. 정보를 가져올 주소 설정
url = "https://www.sac.or.kr/site/main/program/schedule"

# 2. 헤더 설정 (차단 방지)
headers = {
  "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}

# 3. 페이지 요청 및 HTML 파싱
response = requests.get(url, headers=headers)
response.raise_for_status()
soup = BeautifulSoup(response.text, 'html.parser')

performances = soup.select('.')

# 4. 
titles = soup.select('.title')

for title in titles:
  print(title.get_text(strip=True))