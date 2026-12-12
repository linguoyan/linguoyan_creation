
import time,random
from DrissionPage import ChromiumPage
from chaojiying import Chaojiying_Client
from DrissionPage.common import Actions
from PIL import Image

# 滑块移动函数
def drag_slider(drag_ele,bg_w,blank_distance):
    # drag_ele传入滑块的参数 bg_w传入网页原背景图参数 blank_distance传入缺口坐标的参数

    bjt_w = Image.open('bjt.png').size[0]  # 拿到本地保存背景图的宽
    bjt_ele = bg_w.rect.size[0]            # 获得网页上背景图的宽
    ratio = bjt_ele / bjt_w                # 得到距离计算比例
    print(f'计算比例：{ratio}')

    num = 10                               # 微调对齐补偿值，用以调节滑动误差，视情况而定的一个值
    axis_x = blank_distance*ratio-num      # 计算滑动距离
    print(f'\n实际滑动距离: {axis_x}')

    # 模拟鼠标拖动滑块完成验证
    page.wait(2)  # 等待验证码加载完成
    ac = Actions(page)
    drag_ele.hover()  # 鼠标悬停在滑块上
    ac.hold(drag_ele)  # 按下鼠标
    ac.move(axis_x, 0)  # 水平移动计算出的距离(只需要横向移动)
    ac.release(drag_ele)  # 松开鼠标

try:
    page = ChromiumPage()

    page.get('https://www.zhihu.com/')
    page.wait(random.randint(1,3))

    page.ele('.SignFlow-tab').click()
    page.wait(random.randint(1,3))
    page.ele('xpath://input[@name="username"]').input('你的手机号（账号）或邮箱')
    page.wait(random.randint(1,3))
    page.ele('xpath://input[@name="password"]').input('密码')
    page.wait(random.randint(1,3))

    page.ele('xpath://button[@type="submit"]').click()
    time.sleep(random.randint(1,3))

    for i in range(10):

        # 获取验证背景图
        bjt = page.ele('.yidun_bg-img')
        bjt.save(name='bjt.png',rename=False)

        # 获取滑块
        huakuai = page.ele('.yidun_jigsaw')

        # 初始化超级鹰
        chaojiying = Chaojiying_Client('超级鹰用户名','超级鹰用户名的密码', '96001')

        # 读取图片，获得缺口坐标
        with open('bjt.png', 'rb') as f:
            result = chaojiying.PostPic(f.read(),9901)
            blank_x  = int(result['pic_str'].split(',')[0])
            print(f'\n缺口的X坐标: {blank_x}')


        # 调用函数，移动滑块完成验证
        drag_slider(huakuai,bjt,blank_x)
        time.sleep(3)

        yidun_modal__title = page.ele('.yidun_modal__title',timeout=2)
        if yidun_modal__title:
            print('\n验证失败，请重新验证')
        else:
            print('\n验证成功，进行登录中…')
            time.sleep(random.randint(1,3))
            print('\n登录成功！')
            break
except Exception as e:
    print(f'报错了，{e}')




