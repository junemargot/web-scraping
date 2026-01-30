import re
x = 'My 2 favorite numbers are 19 and 42'
y = re.findall('[0-9]+', x)
print(y)
y = re.findall('[AEIOU]+', x)
print(y)

# 탐욕적 방식의 패턴 찾기
text = 'From: Using the : character'
result = re.findall('^F.+:', text)
print(result)

# 비탐욕적 방식의 패턴 찾기
text2 = 'From: Useing the : character'
result2 = re.findall('^F.+?:', text2)
print(result2)

# 원하는 부분만 추출하기
text3 = 'From stephen.marquard@uct.ac.za Sat Jan 5 09:14:16 2008'
result3 = re.findall('\S+@\S+', text3)
print(result3)

text4 = 'From stephen.marquard@uct.ac.za Sat Jan 5 09:14:16 2008'
result4 = re.findall('^From (\S+@\S+)', text4)
print(result4)

# 이메일 호스트를 추출하는 다양한 방법
data = 'From stephen.marquard@uct.ac.za Sat Jan  5 09:14:16 2008'
atpos = data.find('@')
print(atpos)
# 21

sppos = data.find(' ',atpos)
print(sppos)
# 31

host = data[atpos+1 : sppos]
print(host)
# uct.ac.za

# 패턴 추출 및 최대값 찾기
# 파일 열기
hand = open('mbox-short.txt')
numlist = list()

for line in hand:    
    line = line.rstrip()    
    # 정규식으로 숫자 부분 추출
    stuff = re.findall('^X-DSPAM-Confidence: ([0-9.]+)', line)    
    
    # 리스트에 결과가 없으면(0개면) 다음 줄로 이동
    if len(stuff) != 1:  
        continue    
    
    num = float(stuff[0])    
    numlist.append(num)

# 전체 루프가 끝난 뒤 출력
if numlist:
    print('Maximum:', max(numlist))
# Maximum: 0.9907