from re import search

# 导入要用到的库
from DrissionPage import ChromiumPage
import time

search = input('请输入要下载的图片的关键词：')

# 第一步，创建一个谷歌浏览器的对象
page = ChromiumPage()  # 现在page就是我新打开的浏览器

# 用浏览器打开网址
page.get("https://www.baidu.com")

# 接下来要用代码输入刘亦菲
# 这里也是找元素，但跟xpath有区别
textarea = page.ele("#chat-textarea")  # 找id通过#id名，找class也是一样，通过#class

# 找到了输入框，便输入内容
textarea.input(search)

# 点击百度的搜索键
button = page.ele("#chat-submit-button")
button.click()
time.sleep(3)  # 睡一下，避免网卡导致运行报错

# 找到图片键，并点击
page.ele('xpath://div[@id="s_tab_inner"]/a[2]').click()
time.sleep(3)  # 睡一下，避免网卡导致运行报错

# 用for循环模拟多次滑动，以便获得更多的图片
for i in range(5):
    page.scroll.to_bottom()
    time.sleep(2)

# 获取图片链接（是个列表），用eles
imgs = page.eles('xpath://div[@class="image-m9T9I img-hFPj_"]//img')
# print(imgs)

# 用for循环下载图片
for img in imgs:
    img.save(f'{search}图片')









