""" 基础语法 - 变量与动态类型 """

" 一句话核心 "
" Python 的变量不是装数据的盒子，而是 “贴在对象上的标签”。类型是对象本身的属性，不是变量的属性。"
" C/C++ 里，变量是一块固定类型的内存，赋值就是往盒子里放数据；Python 里，变量只是一个名字，它指向一个对象，随时可以撕下来贴到另一个对象上。"


""" 1、变量是 “引用”（类似指针，但没有指针运算）"""
# 定义
a = 10              # 创建一个 int 对象 10，把标签 a 贴上去
a = 20              # 创建一个 int 对象 20，把标签 a 撕下来贴到 20 上

# 赋值
x = 10
y = x               # y 和 x 指向同一个对象 10（不是拷贝）
print(id(x), id(y)) # 两个 id 相同


""" 2、变量没有类型，对象有类型 """
a = 10              # a 指向 int 对象
a = "Hello"         # a 指向 str 对象，完全合法
a = [1, 2, 3]       # a 指向 list 对象

# 类型信息存在对象中
type(10)            # <class 'int'>
type("hello")       # <class 'str'>

# 优点：灵活、写脚本快
# 缺点：运行时才可能发现类型错误（所以大型项目会用类型注解）


""" 3、类型注解（Type Hints）"""
name: str = "张三"
age: int = 25
scores: list[int] [90, 85, 88]

def add(a: int, b: int) -> int: # -> int 表示函数返回 int
    return a + b


""" 4、多重赋值与交换（Python特色）"""
# 交换两个变量
a, b = 1, 2
a, b = b, a         # 交换，不需要临时变量（原理：右边先打包成元组（b, a），再解包赋值给左边）

# 其他用法
# 同时给多个变量赋值
x, y, z = 1, 2, 3

# 解包列表
nums = [1, 2, 3]
a, b, c = nums

# 忽略某些值
a, _, c = [1, 2, 3] # _ 是惯例，表示不关心


""" 5、可变 vs 不可变（极其重要！）"""
# 这是 python 最容易踩坑的地方，直接影响函数传参、默认参数等
# 不可变（Immutable）                        可变（Mutable）
# int,float,str,bool,tuple,frozenset        list,dict,set
# 创建后不能修改内容                         创建后可用增删改
# a = a + 1 是创建对象                       list.append() 是修改原对象

# 不可变 -> 不能由标签改变对象的值
s = "hello"
s[0] = "H"      # 报错，str 不能修改
s = "Hello"     # 这是创建新字符串，s 指向新对象

# 可变 -> 可由标签改变对象的值
lst = [1, 2, 3]
lst[0] = 100    # 合法，修改原列表
lst.append(4)   # 合法，原列表变了

# 函数传参的陷阱
# 对象可变，函数内部的修改会影响外部
def modify_list(lst):
    lst.append(4) # 修改了原对象

my_list = [1, 2, 3]
modify_list(my_list)
print(my_list)  # [1, 2, 3, 3] <- 原列表被改了

# 对象不可变，函数内部的修改不会影响外部
def modify_int(x):
    x = x + 1   # x 指向新对象 11，不影响原对象。此时局部标签 x 会指向 11
    return x    # 函数结束后，局部标签 x 会消失，对象 11 若未被 return，也会消失，因此可将新对象 return 进行使用

a = 10
b = modify_int(a)
print(a)        # 10 <- 原对象没变，标签是 a
print(b)        # 11 <- 新对象，标签是 b


""" 6、默认参数不要用可变对象 """
# 使用可变对象[]（相当于 C++ 的 Static 变量，定义时创建，所有调用共享）
def add_item(item, lst = []):
    lst.append(item)
    return lst

print(add_item(1)) # 创建对象 []，输出 [1]（对象由 [] 变为 [1]）
print(add_item(2)) # 传入对象 [1]，输出 [1, 2]
print(add_item(3)) # 传入对象 [1, 2]，输出 [1, 2, 3]


# 使用不可变对象 None
def add_item(item, lst = None): # lst = None 此时还没创建列表
    if lst is None:
        lst = []    # 每次调用到这里才创建新列表
    lst.append(item)
    return lst

print(add_item(1)) # 创建对象 [1]，输出 [1]
print(add_item(2)) # 创建对象 [2]，输出 [2]
print(add_item(3)) # 创建对象 [3]，输出 [3]


# 其余可变对象的危险行为
def foo(d = {}):    # 危险
    d['key'] = 'value'
    return d
def foo(d = None):  # 安全
    if d is None:
        d = {}
    d['key'] = 'value'
    return d

def bar(s = set()): # 危险
    s.add(1)
    return s
def bar(s = None):  # 安全
    if s is None:
        s = set()
    s.add(1)
    return s

# 什么时候可以用可变默认参数？
# 只有当你明确想要在多次调用间保持状态时（如 static 静态变量）。


""" 7、垃圾回收：引用计数 + 分代回收 """
# Python 自动管理内存，不用 free() 或 delete，其中 del 用于删除“标签”。
# 每个对象都有“引用计数”，大小与贴在对象上的“标签数量”相等，当引用计数归零，则对象会被自动回收。

# 单个标签
a = [1, 2, 3]
del a   # 撕掉标签 a（标签被撕掉后自动删除，引用计数归零，变量[1, 2, 3]被回收）

# 多个标签
a = [1, 2, 3]
b = a       # 把 b 也贴在同一个列表上
del a
print(b)    # [1, 2, 3] <- b 还有标签贴着，对象没被删

# 函数中的局部变量
def foo():
    x = 10   # 局部标签 x，函数结束自动销毁，相当于 del x


""" 8、作用域：LEGB规则 """
# 指变量作用域，和 C++ 基本一致，但是有几个不同点
# 新增两个关键字：global/nonlocal

# Python 在加载函数（编译阶段）时，会扫描整个函数体，只要发现任何位置有 x = ... 这样的赋值语句，就会把 x 标记为这个函数的局部变量。
x = 10
def foo():
    print(x)    # 会报错，不会打印 10，Python 编译时看到函数内部有 x = ..，那么 x 在使用的时候就变成函数内部的局部变量，此时 x 作为局部变量还没贴在对象上，print会报错。
    x = 20

foo()

# 去掉 x = 20，可使用全局变量
x = 10
def foo():
    print(x)    # 输出 10

foo()

# 用关键字 global 声明（将局部变量声明成全局变量）
x = 10
def foo():
    global x    # 声明：我用的是全局 x
    print(x)    # 输出 10
    x = 20      # 修改全局 x

foo
print(x)        # 输出 20（全局 x 被修改）

# 关键字 nonlocal 使用（将局部变量声明成外层函数变量）
def outer():
    x = 10
    def inner():
        nonlocal x  # 声明：我要用的是外层函数的 x
        x = 20      # 修改外层 x
    inner()
    print(x)        # 输出 20（外层 x 被修改）

outer()


""" 9、常见坑与最佳实践 """
#   坑                  说明                                    建议
#   可变默认参数         函数多次调用共享同一个对象               用 None 代替 []/{}
#   is vs ==            is 比较对象 id，== 比较值                比较值用 ==，判断 None 用 is None
#   链式赋值             a = b = [] 两个变量指向同一个列表        注意是否想共享
#   循环变量泄漏         Python 的 for 循环变量会泄漏到外部       习惯就好，或用函数隔离


""" 10、常见面试题或坑题 """
# 循环变量外泄
for i in range(3):
    pass
print(i)    # 输出 2（循环变量 i 外泄到全局，C 中循环 for(int i = 0; ...) 局限于循环内，这是设计如此，习惯就好）

# 闭包延迟绑定
funcs = []
for i in range(3):
    funcs.append(lambda: print(i))

for f in funcs:
    f()     # 输出 2 2 2，不是 0 1 2

" 解释 闭包延迟绑定 "
# 第一步：理解 lambda 是什么
# lambda: print(i)：创建了一个匿名函数，这个函数没有参数，功能是打印 i
# 关键点：这个 lambda 里面使用的变量 i，但 i 不是它的局部变量，而是外层作用域的变量
# 根据 LEGB 规则，lambda 执行时会在 Enoclosing 层找 i

# 第二步：闭包（Closure）机制
# 当 lambda 引用了外层变量 i 时，Python 会创建一个闭包——lambda 函数会“记住”i 这个变量所在的作用域环境
# 但注意：它记住的是变量 i 本身（的引用），而不是 i 当时的值
# 比如循环时 i 依次贴在对象 0/1/2 上，lambda 保存的时对 i 的引用，而不是对 0/1/2 的引用，当 lambda 真正执行时，才去查看 i 当前贴在哪个对象上

# 第三步：循环结束时 i 的值
# for i in range(3): 循环结束后，i 的值是 2，而且 i 外泄到全局，期间 lambda 一直在保存引用 i

# 第四步：执行 lambda 时
# f() 调用 lambda，每个lambda 执行时，按 LEGB 找 i → 在 Enclosing 层找到 i → 此时 i 的值是 2 → 打印 2，三个 lambda 找的是同一个 i，所以全部打印 2

# 第五步：用时间线走一遍
# 循环开始：i = 0
#   创建 lambda①：引用 i（此时 i 指向 0，但 lambda 不保存值，只保存引用）
# 循环继续：i = 1
#   创建 lambda②：引用 i（同一个 i）
# 循环继续：i = 2
#   创建 lambda③：引用 i（同一个 i）
# 循环结束：i = 2
# 执行 lambda①：print(i) → i 现在是 2 → 打印 2
# 执行 lambda②：print(i) → i 现在是 2 → 打印 2
# 执行 lambda③：print(i) → i 现在是 2 → 打印 2


# 解决方案
# 1、用默认参数
funcs = []
for i in range(3):
    funcs.append(lambda i = i: print(i))    # i = i 把当前 i 的值绑定为默认参数

for f in funcs:
    f() # 输出 0 1 2

# lambda i=i: 创建了一个新的局部标签 i，这个标签在 lambda 定义时就贴在了当时的值上（0、1、2）
# lambda 执行时，按 LEGB 找 i，先在 Local 层找到了自己的参数 i（默认值），就用它了，不会再去找 Enclosing 层的 i


# 2、用另一个函数包裹（工厂函数）
def make_printer(x):
    return lambda: print(x)   # x 是 make_printer 的参数，每次调用都是不同的 x

funcs = []
for i in range(3):
    funcs.append(make_printer(i))

for f in funcs:
    f() # 输出 0 1 2

# 每次调用 make_printer(i)，传入的 i 值被绑定到参数 x 上，每个 lambda 捕获的是不同的 x


# 3、用 functools.partial
from functools import partial

funcs = []
for i in range(3):
    funcs.append(partial(print, i))

for f in funcs:
    f() # 输出 0 1 2

# 偏函数冻结了参数值