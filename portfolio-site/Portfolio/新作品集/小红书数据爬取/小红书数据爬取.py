# 小红书自动化爬取内容

# 小红书网址：https://www.xiaohongshu.com/explore

# 导入要用到的库
from DrissionPage import ChromiumPage
import os,time,csv

# 创建一个文件夹，用于保存爬取到的数据，若文件夹存在则不需要创建
filename = '小红书数据'
if os.path.exists(filename):  # 判断是否存在文件名为filename的文件
    pass                      # 若存在，跳过
else:                         # 若不存在，则创建filename这个文件
    os.makedirs(filename)     # 创建filename这个文件

# 输入内容
keyword = input('请输入您想要搜索的内容：')
num = int(input('请输入滑动次数（次数越多获得的数据将也会越多）：'))

# 创建浏览器对象
page = ChromiumPage()

# 开启浏览器的监听，监听网页的变化，listen（听）
page.listen.start("https://so.xiaohongshu.com/api/sns/web/v2/search/notes",method='POST')

# 访问小红书
# page.get('https://www.xiaohongshu.com/explore')
page.get(f'https://www.xiaohongshu.com/search_result?keyword={keyword}&source=web_explore_feed')
# https://www.xiaohongshu.com/search_result?keyword=%25E5%258A%25A8%25E6%25BC%25AB%25E7%25BE%258E%25E5%25A5%25B3&source=web_explore_feed
# https://www.xiaohongshu.com/search_result?keyword=%25E7%25BE%258E%25E5%25A5%25B3&source=web_explore_feed

# https://www.xiaohongshu.com/explore/6a37d62b00000000150240db?xsec_token=ABLgwDvjqK-cMS6kBRiPNukSt3YqTg1i-kvE8C9CYduZQ=&xsec_source=pc_search&source=web_explore_feed
# https://www.xiaohongshu.com/explore/6a86e8330000000023012ece?xsec_token=AB5GLZciABTAKOThx2fuw3rFMea7oX9khWX0xl7J02sok=&xsec_source=pc_search&source=web_explore_feed

# 先创建一个空的二维列表，用于后面内容的追加和保存
data = []

# 通过滑动网页获得更多内容
time.sleep(3)                # 睡一会，以便网页加载出来
for i in range(num):          # 通过循环来多次滑动网页
    print(f'第{i+1}次滑动')
    page.scroll.to_bottom()  #滑动网页，scroll（滚动，滑动）
    time.sleep(3)            # 睡一会，以便网页加载出来

    # 滑动网页后，网页发生了变化，将前面监听的内容现在返回，wait（等待）
    res = page.listen.wait()
    # 查看接收到的内容
    # print(res.response.body)
    # 接收到的内容是个字典
    result = res.response.body
    # 将内容字典转换成列表
    items = result['data']['items']
    # print(result)

    for item in items:  # 用循环历遍列表获取想要的数据
        # 用try，避免一些找不到的数据使后面的代码无法运行
        try:
            id = item['id']                                                         # id
            xsec_token = item['xsec_token']                                         # token
            title = item['note_card']['display_title']                              # 标题
            name = item['note_card']['user']['nickname']                            # 作者名
            avatarUrl = item['note_card']['user']['avatar']                         # 作者的头像（网址）
            liked_count = item['note_card']['interact_info']['liked_count']         #  点赞
            collected_count = item['note_card']['interact_info']['collected_count'] # 收藏
            comment_count = item['note_card']['interact_info']['comment_count']     # 评论
            shared_count = item['note_card']['interact_info']['shared_count']       # 分享

            # 帖子链接
            postUrl = f'https://www.xiaohongshu.com/explore/{id}?xsec_token={xsec_token}&xsec_source=pc_search&source=web_explore_feed'

            # 打印获取到的数据
            # print(f'id：{id},token：{xsec_token},标题：{title},作者名：{name},作者头像（网址）：{avatarUrl},点赞数：{liked_count},收藏数：{collected_count},评论数：{comment_count},分享数：{shared_count},帖子链接：{postUrl}')
            data.append([id,xsec_token,title,name,avatarUrl,liked_count,collected_count,comment_count,shared_count,postUrl])
        except Exception as e:
            print('程序报错了，报错原因是：',e)  # 输出报错原因

# print(data)

with open(f'小红书数据/{keyword}.csv','w',newline="",encoding='utf-8') as f:  # 创建一个csv对象文件
    cf = csv.writer(f)
    cf.writerow(['id','token','标题','作者','作者头像的网址','点赞数','收藏数','评论数','分享数','帖子链接'])
    cf.writerows(data)

print(data)