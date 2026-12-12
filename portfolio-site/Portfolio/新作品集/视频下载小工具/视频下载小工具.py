
# 导入要用到的库
from DrissionPage import ChromiumPage
import time
import b站单视频下载

search = input('请输入要下载的视频的关键词：')

# 第一步，创建一个谷歌浏览器的对象
page = ChromiumPage()  # 现在page就是我新打开的浏览器

# 用浏览器打开网址
page.get("https://www.bilibili.com/")
time.sleep(1)
# 找到输入框，输入内容
page.ele('xpath://div[@class="nav-search-content"]').input(search)

# 点击搜索
page.ele('xpath://div[@class="nav-search-btn"]').click()

# 获取新打开的标签页，这一步是重点！！！
newPage = page.latest_tab
time.sleep(2)

# 点击最多播放，以便获取的视频是高质量的；注意，这里有两种写法，第一种是直接提取第二个元素，第二种是先提取出多个元素，
# 整合成列表，然后再通过索引去获取第二个元素；xpath的索引从1开始，python的列表索引从0开始
# newPage.ele('xpath://div[@class="search-condition-row"]/button[2]').click()
newPage.eles('xpath://div[@class="search-condition-row"]/button')[1].click()
time.sleep(2)

# 找到视频的链接
videoUrls = newPage.eles('xpath://div[@class="bili-video-card__wrap"]/a')
# print(videoUrls)

# 下载视频
for video in videoUrls[0:2]:
    # 提取纯粹的链接
    videoUrl = video.attr('href')  # 用attr获取纯粹链接，attr('要提取的属性')
    # 在新的标签页打开视频
    videoTab = page.new_tab(videoUrl)
    time.sleep(2)
    b站单视频下载.downloadVideo(videoTab.html)
    # 下载完睡一会
    videoTab.close()
