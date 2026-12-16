""" 本章节细讲 f-string 格式化 """

" 一句话理解 f-string "
" f_string 就是在字符串前面加个 f, 然后在字符串里用 { } 直接嵌入变量或表达式, Python 会自动把 { } 里的内容替换成它的值。 "
" 和 C 的区别：C用格式符（%d,%s,%f）做占位符，变量放在后面；Python f-string 用{ }做占位符，变量或表达式直接写在里面。"


# 1、最基础的用法
myname = "张三"
age = 25
print(f"我叫{myname}，今年{age}岁") # 我叫张三，今年25岁


# 2、{ } 里面可放什么
# 变量
x = 10
print(f"x = {x}") # x = 10

# 表达式（直接计算）
a, b = 5, 3
print(f"{a} + {b} = {a + b}") # 5 + 3 = 8
print(f"2 * {a} = {2 * a}") # 2 * 5 = 10

# 函数调用
name = 'chen'
print(f"大写：{name.upper()}") # 大写：CHEN

import math
print(f"π ≈ {math.pi:.2f}") # π ≈ 3.14

# 字典取值
user = {"name" : "Bob", "age" : 30}
print(f"{user['name']} 今年 {user['age']} 岁") # Bob 今年 30 岁

# 对象取值
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
p = Person("Tom", 20)
print(f"{p.name} 今年 {p.age} 岁") # Tom 今年 20 岁


# 3、格式控制（对齐、小数、补零）
# 这是 f-string 的精华，和 printf 的 %10.2f 类似，但写法更统一。
# 需求                 printf       f-string
# 保留2位小数           %.2f        f"{value:.2f}"
# 宽度10，右对齐        %10d        f"{value:.10df}"
# 宽度10，左对齐        %-10s       f"{value:.<10}"
# 补零                  %05d        f"{value:.05d}"
# 百分比                %.1f        f"{value:.1%}"

pi = 3.1415926
print(f"π = {pi:.2f}") # 3.14
print(f"π = {pi:10.2f}") # π =       3.14 （宽度10，右对齐）
print(f"|{pi:<10.2f}|") # |3.14      | （左对齐）

score = 85
print(f"分数：{score:05d}") # 分数：00085

rate = 0.1567
print(f"增长率：{rate:.1%}") # 增长率：15.7%


# 4、为什么叫格式化
" 格式化 就是把数据按照某种样式转换成字符串，f-string 在写字符串的同时就完成了格式化，不用像 C 那样把格式和变量分开写 "


# 5、总结
" f" "：告诉 Python 这个格式化字符串 "
" {变量}：把变量的值嵌入字符串 "
" {表达式}：直接计算表达式的结果 "
" {变量:格式}：控制对齐、小数、补零等 "


