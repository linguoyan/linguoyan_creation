
# 导入要用到的库
from DrissionPage import ChromiumPage
import os,time,csv

# 创建一个文件夹，用于保存数据
filename = '程序员兼职'
if os.path.exists(filename):
    pass
else:
    os.makedirs(filename)

# 创建一个列表，用于后面数据的保存
data = []

# 输入你要搜索的内容和循环次数
# keyword = '爬虫'
keyword = input('请输入您要搜索的内容：')
num = int(input('请输入循环次数：'))

# 创建浏览器和访问网站
page = ChromiumPage()
page.get("https://www.zbj.com/")
time.sleep(1)

# 寻找输入框，输入内容并点击搜索
# 两种寻找方式，有class的可以直接.加class的属性值，如：.j-header-kw ；有id标签的便用#加属性值
# page.ele('xpath://input[@class="j-header-kw"]').input(keyword)
page.ele('.j-header-kw').input(keyword)
page.ele('.btn-search').click()
time.sleep(3)

# 如果需要，可以在新标签里打开
new_page = page.latest_tab

# 点击任务
# 两种点击方式
# new_page.ele('xpath://div[@class="tabs"]/a[3]').click()  # 找到div[@class="tabs"]中第三个a标签，然后点击
new_page.eles('xpath://div[@class="tabs"]//a')[2].click()  # 找到div[@class="tabs"]中所有的a标签，然后点击第三个

# 用循环爬取多页内容
# https://www.zbj.com/xq/?k=%E7%88%AC%E8%99%AB&p=2
# https://www.zbj.com/xq/?k=%E7%88%AC%E8%99%AB&p=3
for i in range(num):
    # 等待10秒钟，让数据加载完毕,等价于time.sleep(10)
    new_page.wait(5)
    # 爬数据
    items = new_page.eles('.card-item-single')
    # 接着在循环，找出items列表中的每个数据
    for item in items:
        title = item.ele('.task-names').text              # 标题
        money = item.ele('.total-money').text             # 价格
        classify = item.ele('.depict-refer').text         # 类型
        content = item.ele('.contents-text').text         # 任务描述
        try:
            status = item.ele('.status-box').text         # 任务状态
        except:
            status = item.ele('.status-box orange').text  # 任务状态
        url = item.ele('xpath:./a/@href')                 # 找链接

        # print(title,money,classify,content,status,url)

        # 存数据
        data.append([title,money,classify,content,status,url])

    new_page.ele('.el-icon-arrow-right').click()

# print(data)
page.quit()

with open(f'{filename}/{keyword}.csv', 'w',newline="", encoding='utf-8') as f:
    cf=csv.writer(f)
    cf.writerow(['标题','价格','类型','任务描述','任务状态','链接'])
    cf.writerows(data)








