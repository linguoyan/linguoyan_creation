import pandas
from 数据分析服务 import ai_fenxi_and_report

# 读取文件数据
df = pandas.read_csv('各大院校历年考研分数线采集.csv')

# 对院校进行分组
school = df.groupby('学校')
# print(len(school))  # 打印院校数量

# 列出所有院校
for i in school:
    print(i[0])

# 输入选择的学校
school_name = input('请输入您想选择的学校：')
# school_name = '清华大学'

# 列出该学校的所有专业
zhuanye_list = school.get_group(school_name)['专业'].tolist()

for i in zhuanye_list:
    print(i)

# 输入专业名称
zhuanye_name = input('请输入该学校的专业名称：')
# zhuanye_name = '管理学'

# 计算目标学校的历年平均分：
school_data = school.get_group(school_name)
# 筛选专业的列值
zhuanye_data = school_data[school_data['专业'] == zhuanye_name]

# 取该专业的平均分
pinjunfen = zhuanye_data['总分'].mean()
print(f'{school_name}的{zhuanye_name}历年平均分数线:{pinjunfen:.1f}分')

fenshu = float(input('请输入您的预估分数：'))

#调用AI分析，控制台输出结果，生成HTML报告，自动打开浏览器
jieguo = ai_fenxi_and_report(school_name,zhuanye_name,fenshu)

