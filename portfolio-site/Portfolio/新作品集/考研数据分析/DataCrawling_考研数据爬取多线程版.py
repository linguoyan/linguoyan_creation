import requests, json, pandas
from concurrent.futures import ThreadPoolExecutor

# 建立考研数据获取函数
def kaoyan():
    # 定义网址
    kaoyan_url = 'https://api.kaoyan.cn/pc/school/schoolList'

    # 伪装请求头
    headers = {
        'user-agent': '''Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/158.0.0.0 Safari/537.36 Edg/158.0.0.0''',
        'referer': 'https://www.kaoyan.cn/school-list/0-0-0'
    }

    # 创建一个列表用以接收数据
    all_data = []

    # 循环生成page参数1到56，page就是第几页考研学校数据的页码
    for j in range(1, 57):
        # 建立参数表单
        school_data = {
            "page": j,
            "size": 20,
            "province_id": "",
            "type": "",
            "feature": "",
            "school_name": ""
        }

        # 获取内容
        response = requests.post(url=kaoyan_url, headers=headers, data=school_data)
        # 将获取到的json文本转换成python对象
        result = response.json()

        # 循环历遍，获取学校id和学校名
        data_list = result['data']['data']
        for school_data in data_list:
            # print(school_data)
            school_name = school_data['school_name']  # 获取学校名，以便后续打印查看进度
            # type_name = school_data['type_name']  # 学校类型
            school_id = school_data['school_id']
            print(f'开始获取{school_name}的数据...')  # 打印，方便查看数据获取进度

            # 循环生成年份参数，并将学校id加入新的参数表单中，获取各个学校各专业的考研分数线
            for i in range(2023, 2027):
                fenshu_url = 'https://api.kaoyan.cn/pc/school/schoolScore'
                # 分数线参数
                fenshu_data = {
                    "school_id": school_id,
                    "year": i,
                    "degree_type": ""
                }

                # 获取分数线数据
                res = requests.post(url=fenshu_url, headers=headers, data=fenshu_data)
                # print(res.text)
                ret = res.json()  # 将json文本转换成python对象
                # 循环历遍各专业的考研分数线数据
                for fenshu_list in ret['data']:
                    fs_data = {
                        "学校": fenshu_list['school_name'],
                        "专业": fenshu_list['name'],
                        "代码": fenshu_list['code'],
                        "招生院系": fenshu_list['depart_name'],
                        "总分": fenshu_list['total'],
                        "政治": fenshu_list['politics'],
                        "外语": fenshu_list['english'],
                        "专业课一": fenshu_list['special_one'],
                        "专业课二": fenshu_list['special_two'],
                        "录取年份": fenshu_list['year'],
                    }

                    all_data.append(fs_data)  # 接收数据

    # 以CSV格式保存数据
    df = pandas.DataFrame(all_data)
    df.to_csv('各大院校历年考研分数线采集.csv', index=False)

# 开启多线程，调用考研数据获取函数，加速数据获取
with ThreadPoolExecutor(4) as P:
    P.submit(kaoyan())
