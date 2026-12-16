""" 基础语法 - 缩进规则 """

" 一句话核心 "
" Python 用缩进来表示代码块的层级关系，而不是用 {}。缩进是语法的一部分，缩进错误会直接导致程序无法运行 "


""" 1、缩进代替大括号（最直观的区别）"""
# C/C++ 方式
if (a > 0) {
    a = a + 1;
}

# Python 方式
if a > 0:
    print("positive")
    a = a - 1


""" 2、缩进的空格数（约定成俗：4个空格） """
# 每一级缩进使用 4 个空格
# 注意：不同编辑器对 Tab 的显示宽度不同（有的 4，有的 8，可在 VS Code 下方点击“空格”设置）
def foo():
    if True:
        print("hello")      # 8 个空格（两级缩进）
        x = 1
        if x > 0:
            print("nested") # 12 个空格（三级缩进）


""" 3、冒号：是缩进块的“开关” """
# 以下语句必须加冒号，并且下一行要缩进
# 语句                              示例
# if / elif / else                  if x > 0:
# for / while                       for i in range(5):
# def（函数定义）                    def foo():
# class（类定义）                    class MyClass:
# try / except / finally            try:
# with（上下文管理）                 with open('a.txt') as f:
def process(data):
    if len(date) > 0:
        for item in data:
            print(item)
    else
        print("empty")


""" 4、同一代码块必须缩进一致 """
if True:
    print("a")
    print("b")


""" 5、缩进结束 = 代码块结束 """
x = 10
if x > 0:
    print("positive")
    x = x - 1
print("done")   # <- 回到和 if 同一列，属于 if 外面的代码


""" 6、多行语句的缩进（括号 vs 反斜杠）"""
# 用括号 () [] {}
total = (a + b +    # 圆括号
         c + d)

my_list = [         # 方括号
    1, 2, 3,
    4, 5
]

my_dict = {
    'a': 1,         # 花括号
    'b': 2
}

# 用反斜杠（不推荐，容易出错）
# 反斜杠后不能有任何字符（包括空格），否则报错
total = a + b + \
        c + d


""" 7、空代码块怎么写？用 pass """
# C/C++ 里可以写 {} 表示空代码块， Python 不能写空的缩进块，必须用 pass:
if x > 0:
    pass    # pass 是一个占位符，表示“这里什么也不做”
else:
    print("not positive")


""" 8、常见错误与坑 """
# 混用空格和 Tab
def foo():
    print("a")  # 用 Tab
    print("b")  # 用 4 个空格
# 报错：TabError: inconsistent use of tabs and spaces in indentation
# 解决：在 VS Code 里 Ctrl+Shift+P → "Convert Indentation" → "To Spaces"

# 不必要的缩进
def foo():
    x = 10
    y = 20
     print(x + y)   # ❌ 多缩进了

# 缩进不够（忘记缩进）
if True:
print("hello")      # ❌ IndentationError: expected an indented block

# 冒号忘了写
if x > 0            # ❌ SyntaxError: invalid syntax（少了冒号）
    print(x)

# 注释的缩进也要符合代码块的层级，否则会影响可读性，甚至在某些编辑器里误导
if True:
    # 这是 if 内部的注释
    print("a")
# 这是 if 外部的注释




