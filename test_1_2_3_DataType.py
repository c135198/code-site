""" 基础语法 - 数据类型 int / float / str / bool / None """

" Python 的基础数据类型都是对象，有丰富的内置方法；整数任意精度、字符串 Unicode 且不可变、布尔是整数的子类、None 是单例空值 "


""" 1、Int - 整数（任意精度）"""
# 与 C/C++ 的最大区别
# C/C++                                 Python
# int 通常 32 位（范围约 ±21 亿）        任意精度，想多大就多大，只受内存限制
# long long 64 位                       不需要区分 int / long，统一用 int
# 溢出会回绕或 UB                        永远不会溢出，自动扩容
a = 123456789012345678901234567890
print(a + 1)    # Python 可直接打印，C 不可能

# 进制表示
a = 10          # 十进制
b = 0b1010      # 二进制（0b 前缀）
c = 0o12        # 八进制（0o 前缀）
d = 0xA         # 十六进制（0x 前缀）
print(a, b, c, d)   # 10 10 10 10

# 常用操作
a, b = 10, 3
print(a + b)    # 13
print(a - b)    # 7
print(a * b)    # 30
print(a / b)    # 3.333     <- 注意：/ 永远返回 float
print(a // b)   # 3         <- 整除（向下取整）
print(a % b)    # 1         <- 取余
print(a ** b)   # 1000      <- 幂运算（a 的 b 次方）

# 位运算（和 C 一样）
print(a & b)    # 2     （按位与）
print(a | b)    # 11    （按位或）
print(a ^ b)    # 9     （按位异或）
print(~a)       # -11   （按位取反，注意 Pytho 的 ~ 对补码操作）
print(a << 2)   # 40    （左移）
print(a >> 2)   # 2     （右移）

# 类型转换
int(3.9)        # 3     （截断，不是四舍五入）
int("10")       # 10
int("0xFF", 16) # 255   （指定进制）
int(True)       # 1

# 常见坑
# 坑1：/ 永远返回 float
print(type(10 / 2))     # <class 'float'>，不是 int
# 坑2：// 是向下取整，不是截断
print(-5 // 2)          # -3（不是 -2！因为向下取整）
print(int(-5 / 2))      # -2（这才是截断）
# 坑3：大整数性能
# 整数越大，运算越慢，因为不是 CPU 原生字长


""" 2、float - 浮点数（IEEE 754 双精度）"""
# 与 C/C++ 对比
# C/C++                             Python
# float 通常单精度（32 位）          float 就是双精度（64 位），相当于 C 的 double
# double 双精度                     没有 double，float 就是双精度
# 没有内置的 decimal                 有 decimal 模块做精确小数
a = 3.14
b = 1e-10           # 科学计数法 0.0000000001
c = float('inf')    # 无穷大
d = float('nan')    # 非数字


# 精度问题（经典坑）
0.1 + 0.2 == 0.3     # False !
print(0.1 + 0.2)     # # 0.30000000000000004 有精度，正常问题

# 解决方案1：用 round 四舍五入
round(0.1 + 0.2, 10) == 0.3     # TRUE
# 解决方案2：用 devimal 模块（金融计算必备）
from decimal import Decimal
Decimal('0.1') + Decimal('0.2') == Decimal('0.3')   # TRUE
# 解决方案3：比较时允许误差
abs(0.1 + 0.2 - 0.3) < 1e-10    # TRUE


# 类型转换
float(10)       # 10.0
float("3.14")   # 3.14
int(3.9)        # 3（截断 == 向下取整）


""" 3、str - 字符串（Unicode，不可变）"""
# 与C字符串的本质区别
# C/C++                                 Python
# char[] / char* 以 \0 结尾             没有 \0 结尾的概念，长度信息单独存储
# 可修改 s[0] = 'H'                     不可变，不能修改单个字符
# ASCII 为主                            Unicode（默认 UTF-8），天然支持中文
# 手动管理内存                          自动管理
s = "你好，世界"
print(len(s))   # 5（不是字节数，是字符数）
print(s[0])     # '你'

# 字符串定义方式
s1 = 'hello'            # 单引号
s2 = "hello"            # 双引号（一样）
s3 = '''hello
world'''                # 三引号（多行字符串）
s4 = "I'm OK"           # 单引号内有双引号或反之，不用转义
s5 = r"C:\new\test"     # 原始字符串，不转义反斜杠

# 索引与切片（极其重要）
s = "abcdef"
s[0]        # 'a'（正向索引从 0 开始）
s[-1]       # 'f'（负索引从末尾开始）
s[1:4]      # 'bcd'（切片：从索引 1 到 4，不含 4）
s[:3]       # 'abc'（从头开始）
s[3:]       # 'def'（到末尾）
s[::2]      # 'ace'（步长 2）
s[::-1]     # 'fedcba'（反转字符串）










