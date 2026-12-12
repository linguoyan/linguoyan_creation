# https://movie.douban.com/top250?start=25&filter=
# https://movie.douban.com/top250

import csv
from concurrent.futures import ThreadPoolExecutor

# 定义数据爬取函数
def caiji(url,page_idx,show_num):

    import requests
    from lxml import etree

    # 伪装请求头
    headers = {
        "user-agent": '''Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/158.0.0.0 Safari/537.36 Edg/158.0.0.0'''
    }
    response = requests.get(url, headers=headers)
    # 将html转换成python对象
    tree = etree.HTML(response.text)
    # 找内容
    infos = tree.xpath('//div[@class="info"]')

    # 循环取出电影的数据和生成序号
    for j,info in enumerate(infos, start=1):
        global_no = (page_idx - 1) * 25 + j

        try:  # 电影名
            title = info.xpath('./div[@class="hd"]/a/span[1]/text()')[0]
        except Exception as e:
            title = '【该内容不存在】'

        try:  # 导演
            daoyan = info.xpath('./div[@class="bd"]/p[1]/text()')[0].split('主演')[0].replace('\n', '  ').strip()
        except Exception as e:
            daoyan = '【该内容不存在】'

        try:  # 评分
            pinfen = info.xpath('./div[@class="bd"]/div/span[2]/text()')[0]
        except Exception as e:
            pinfen = '【该内容不存在】'

        try:  # 名句
            mingju = info.xpath('./div[@class="bd"]/p[2]/span/text()')[0]
        except Exception as e:
            mingju = '【该内容不存在】'

        if show_num:
            print(f'第{global_no}条数据 | 《{title}》 , {daoyan} , 评分：{pinfen} , 名句：{mingju}')
        else:
            print(f'《{title}》 , {daoyan} , 评分：{pinfen} , 名句：{mingju}')

        all_data.append([title,daoyan,pinfen,mingju])

# 开多线程爬取
with ThreadPoolExecutor(4) as P:

    all_data = []  # 创建空列表，用以接收数据
    # 循环访问获取全部数据
    for idx,i in enumerate(range(0,226,25),start=1):

        url = f'https://movie.douban.com/top250?start={i}&filter='

        P.submit(caiji,url=url,page_idx=idx,show_num=True)

# 保存数据
with open('豆瓣电影Top250.csv','w',newline='',encoding='utf-8') as f:
    cf = csv.writer(f)
    cf.writerow(['电影名','导演','评分','名句'])
    cf.writerows(all_data)
