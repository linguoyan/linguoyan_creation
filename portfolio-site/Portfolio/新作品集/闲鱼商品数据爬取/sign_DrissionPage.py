
from DrissionPage import ChromiumPage
import json,jsonpath,csv

search = input('请输入你想要搜索的内容：')
# search = '相机'

page = ChromiumPage()

page.listen.start('https://h5api.m.goofish.com/h5/mtop.taobao.idlemtopsearch.pc.search/1.0/',method="POST")

page.get(f'https://www.goofish.com/search?spm=a21ybx.search.searchHistory.1.6b895c85M0R4kQ&q={search}')

res = page.listen.wait()

resdata = res.response.body


# 一个参数填数据（数据格式为json格式），一个参数填寻找规则
result = jsonpath.jsonpath(resdata,'$..exContent')

all_data = []
for item in result:
    # 提取数据
    try:
        area = item['area'] # 地区
    except:
        area = "【该内容不存在】"

    try:
        price = item['detailParams']['soldPrice']
    except:
        price = "【该内容不存在】"

    try:
        title = item['detailParams']['title'][:20]
    except:
        title = "【该内容不存在】"

    # 添加数据
    all_data.append([area,price,title])

# 保存数据
with open(f'闲鱼{search}数据.csv','w',newline='',encoding='utf-8') as f:
    cf = csv.writer(f)
    cf.writerow(['地区','价格','标题'])
    cf.writerows(all_data)







