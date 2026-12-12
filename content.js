// 只需修改这里，网站会自动更新。文字请保留引号和逗号。
const portfolio = {
  name: "林国研",
  shortName: "LGY",
  initials: "LGY",
  title: "Python 开发与数据采集",
  summary: "用代码把开放数据变成可理解的信息。我专注网页采集、数据清洗与自动化流程。",
  status: "持续充电中",
  location: "中国 · 徐闻",
  email: "2972981691@qq.com",
  github: "https://github.com/linguoyan",
  csdn: "https://blog.csdn.net/linguoyan4408",
  gitee: "https://gitee.com/linguoyan4408/",
  resumeUrl: "",
  studyHours: "180+",
  skillCount: "06",
  about: "我正在系统学习 Python 数据采集与自动化。每个项目都从一个具体问题出发，完成从抓取、清洗到可视化展示的完整流程。",
  skills: ["Python", "Requests", "Beautiful Soup", "Selenium", "Pandas", "SQL"],
  projects: [
    { category: "crawler", number: "01", title: "图片下载小工具", description: "输入关键词后自动打开百度图片搜索，模拟下滑加载更多结果，并把页面上的图片批量保存到本地文件夹。", tags: ["DrissionPage", "图片采集", "自动化保存"], link: "Portfolio/code.html?f=新作品集/图片下载小工具/图片下载小工具.py", accent: "blue", bgImage: "Portfolio/bgimgs/cover-01.jpg" },
    { category: "crawler", number: "02", title: "小红书数据爬取", description: "监听小红书搜索接口，按关键词与滑动次数批量采集笔记标题、作者、点赞、收藏、评论、分享数据，并导出为 CSV 文件。", tags: ["DrissionPage", "接口监听", "csv"], link: "Portfolio/code.html?f=新作品集/小红书数据爬取/小红书数据爬取.py", accent: "cyan", bgImage: "Portfolio/bgimgs/cover-02.jpg" },
    { category: "crawler", number: "03", title: "猪八戒兼职数据爬取", description: "自动化完成猪八戒网的搜索与点击操作，翻页采集任务标题、报价、类型、任务描述与状态，整理成 CSV 数据表。", tags: ["DrissionPage", "翻页采集", "csv"], link: "Portfolio/code.html?f=新作品集/猪八戒兼职数据爬取/猪八戒兼职数据爬取.py", accent: "coral", bgImage: "Portfolio/bgimgs/cover-03.jpg" },
    { category: "automation", number: "04", title: "知乎自动化登录小工具", description: "模拟真人登录知乎，调用超级鹰识别滑块缺口坐标，按页面缩放比例计算距离并拟人化拖动，完成验证码校验。", tags: ["DrissionPage", "滑块验证", "打码平台"], link: "Portfolio/code.html?f=新作品集/知乎自动化登录小工具/知乎自动化登录小工具.py", accent: "yellow", bgImage: "Portfolio/bgimgs/cover-04.jpg" },
    { category: "analysis", number: "05", title: "考研数据采集与智能分析", description: "多线程采集各大院校历年考研分数线，按学校与专业筛选计算平均分，再结合大模型生成「冲稳保」择校分析报告网页。", tags: ["多线程", "Pandas", "AI 分析"], link: "Portfolio/code.html?f=新作品集/考研数据分析/DataCrawling_考研数据爬取多线程版.py&list=DataCrawling_考研数据爬取.py,DataCrawling_考研数据爬取多线程版.py,DataCrawling_考研数据分析.py,数据分析服务.py&r=考研数据分析报告.html", reportLink: "Portfolio/新作品集/考研数据分析/考研数据分析报告.html", reportLabel: "查看报告", accent: "mint", bgImage: "Portfolio/bgimgs/cover-05.jpg" },
    { category: "automation", number: "06", title: "B 站视频下载小工具", description: "输入关键词搜索 B 站视频，按播放量排序筛选高质量结果，自动解析视频地址并逐个下载保存到本地。", tags: ["DrissionPage", "视频下载", "自动化"], link: "Portfolio/code.html?f=新作品集/视频下载小工具/视频下载小工具.py", accent: "pink", bgImage: "Portfolio/bgimgs/cover-06.jpg" },
    { category: "crawler", number: "07", title: "豆瓣电影 Top250 数据爬取", description: "使用 requests 配合 lxml 解析，多线程抓取豆瓣 Top250 的电影名、导演、评分与经典名句，输出结构化 CSV。", tags: ["requests", "lxml", "多线程"], link: "Portfolio/code.html?f=新作品集/豆瓣电影Top250数据爬取/豆瓣电影Top250数据爬取.py", accent: "blue", bgImage: "Portfolio/bgimgs/cover-07.jpg" },
    { category: "crawler", number: "08", title: "闲鱼商品数据爬取", description: "监听闲鱼搜索接口返回的 JSON 数据，用 jsonpath 提取商品地区、价格与标题，按关键词导出 CSV 便于比价分析。", tags: ["DrissionPage", "jsonpath", "接口监听"], link: "Portfolio/code.html?f=新作品集/闲鱼商品数据爬取/sign_DrissionPage.py", accent: "cyan", bgImage: "Portfolio/bgimgs/cover-08.jpg" },
    { category: "creative", number: "09", title: "我喜欢你", description: "我心中最完美的女神", tags: ["beautiful", "lovely", "pretty"], link: "Portfolio/love-confession.html", accent: "coral", bgImage: "Portfolio/bgimgs/xBrhui.jpg" },
    { category: "crawler", number: "10", title: "抖音短视频爬取小工具", description: "无需登录，复制抖音视频详情页的地址，即可获取视频。", tags: ["requests", "DrissionPage", "视频下载"], link: "Portfolio/code.html?f=新作品集/抖音视频下载/抖音单视频下载小工具.py", accent: "purple", bgImage: "Portfolio/bgimgs/cover-10.jpg" }
  ]
};
