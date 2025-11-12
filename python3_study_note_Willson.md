# Python笔记(My first markdown notebook)

## python语法

Python是一种跨平台、可移植、可扩展、交互式、解释型、面向对象的动态语言。

Python语言由C语言编写而成。Python提供了非常完善的基础库，覆盖了系统、网络、文件、GUI、数据库、文本处理等方面，Python解释器被默认安装的，各平台通用。python有大量第三方库，覆盖网络爬虫、数据分析、可视化、人工智能等多个领域。

目前的互联网时代，靠卖软件授权的商业模式越来越少了，靠网站服务和移动应用卖服务的模式越来越多了。在Python的世界，开源是王道，不要纠结你的代码被抄袭模仿，而是尽量提高自己的水平和能力，这才是立身之本。坚持动手实践，多写代码！ 只有亲手编写，才能积累真正的经验。

* 输入python回车出现解释器提示符 ""等待你输入Python 命令
* Python 2.7 为最后一个 Python 2.x 版本。建议直接使用python3.
* 程序的主文件开头添加 #!/usr/bin/env python3 (以支持 virtualenv)
* 使用`“if __name__ == '__main__'”` 来判断当前文件是否是入口文件，在多个.py文件组成的应用中，或者编写给第三方调用的模块的时候，判断应用程序入口是十分必要的，不然很多代码会被引用一次就执行一次

在 Python 中，内存管理是由 Python 解释器负责的，开发人员无需关心内存事务。

简单易学：Python的学习成本和难度曲线低，自底向上的技术攀爬路线。明确优雅：Python的语法非常简洁，代码量少，非常容易编写，代码的测试、重构、维护等都非常容易！开发速度快：Python 的核心竞争力在于大幅提升开发效率。

Python 全局解释器锁(Global Interpreter Lock, 简称 GIL) 是一个互斥锁（或锁），只允许一个线程保持 Python 解释器的控制权。通过脚本参数调用解释器开始执行脚本，直到脚本执行完毕。当脚本执行完成后，解释器不再有效。

python最具特色的就是用缩进来写模块。代码块中必须使用相同数目的行首缩进空格数。建议每个缩进层次四个空格 , 切记不能混用空格和TAB。

Python 语句中有一些基本规则和特殊字符：

1. 井号(#)表示之后的字符为 Python 注释
2. 换行 (\n) 是标准的行分隔符（通常一个语句一行）
3. 反斜线 ( \ ) 继续上一行
4. 在同一行中使用多条语句，语句之间使用分号(;)分割
5. 冒号 ( : ) 将代码块的头和体分开
6. 语句（代码块）用缩进块的方式体现
7. 不同的缩进深度分隔不同的代码块
8. Python 文件以模块的形式组织
9. 使用引号( ' )、双引号( " )、三引号( ''' 或 """ ) 来表示字符串
10. python 中多行注释使用三个单引号 ''' 或三个双引号 """。
11. 空行的作用在于分隔两段不同功能或含义的代码，便于日后代码的维护或重构。

在Python中，首字母大写的名称指的是类。类名应采用驼峰命名法，即将类名中的每个单词的首字母都大写，而不使用下划线。实例名和模块名都采用小写格式，并在单词之间加上下划线。

### 缩进

![](./image/png/rules.png)

### 命名规范：

bool类型变量

* `is_superuser`：『是否超级用户』，
* `has_error`：『有没有错误』，
* `allow_vip`：『是否允许 VIP』，
* `use_msgpack`：『是否使用 msgpack』，
* `debug`：『是否开启调试模式』，被当做 bool 主要是因为约定俗成
* 释义为数字的所有单词，比如：`port（端口号）`、`age（年龄）`、`radius（半径）` 等等
* 使用 _id 结尾的单词，比如：`user_id`、`host_id`
* 使用 length/count 开头或者结尾的单词，比如： `length_of_username`、`max_length`、`users_count`
* 同一段代码内不要使用过于相似的变量名，比如同时出现 `users`、`users1`、 `user3` 这种序列
* 不要使用带否定含义的变量名，用 `is_special` 代替 `is_not_normal`

*  遵循 PEP8 规范：PEP8 是 Python 社区的代码风格指南，包括缩进、命名、代码结构、注释等。编写符合 PEP8 规范的代码可以提高代码的可读性和可维护性。

*  使用 Python 内置函数和数据结构：Python 提供了许多内置函数和数据结构，如列表、字典、集合、生成器、装饰器、lambda 表达式等。使用这些功能可以使代码更加简洁、高效和易于理解。

*  使用异常处理机制：Python 的异常处理机制可以使代码更加健壮和容错。在编写代码时应该预见到可能的异常情况，并使用 try/except 块来处理这些异常情况。

*  避免使用全局变量：全局变量可以使代码更加难以理解和维护，因为它们可能会被其他代码意外修改。应该尽量避免使用全局变量，而是使用函数或类来封装状态和行为。

*  使用函数式编程风格：函数式编程风格强调函数的不可变性和无状态性，使得代码更加简洁、高效和易于测试。应该尽可能使用纯函数，避免使用副作用和可变状态。

*  使用面向对象编程风格：面向对象编程风格可以使代码更加模块化和易于扩展。使用类和对象可以封装状态和行为，使代码更加结构化和易于维护。

*  编写文档和测试：编写文档和测试可以使代码更加易读、易于理解和易于维护。

使用 enum 枚举类型改善代码,减少数字字面量

`from enum import IntEnum`

`class TripSource(IntEnum):`

`FROM_WEBSITE = 11`

`FROM_IOS_CLIENT = 12`

码中需要出现复杂计算的字面量时，请保留整个算式吧。它对性能没有任何影响，而且会增加代码的可读性。

 `10_000_000.0 	# 以“千”为单位划分数字`

 `0xCAFE_F00D 	# 16进制数字同样有效，4个一组更易读`

 `0b_0011_1111_0100_1110 	# 二进制也有效`

 `int('0b_1111_0000', 2) 	# 处理字符串的时候也会正确处理下划线`

### python内存特性：

1. 变量无须事先声明；
2. 变量无须指定类型；
3. 程序员不用关心内存管理，Python 替你管理内存，因此没有必要访问指针；
4. 变量名会被“回收”；
5. del 语句能够直接释放资源；
6. 变量只有被创建和赋值后才能被使用，即定义必同时赋值。变量和对象的类型及内存占用都是运行时确定的。

线程安全：在多线程环境中，使用引用拷贝需要注意线程安全问题。如果多个线程同时访问和修改同一个对象，可能会导致数据的不一致性。可以使用同步机制来确保线程安全。

### 关键字

| 关键字 | 只包含小写字母。 |
| :-: | :-: |
| print | exec |
| assert | with |
| pass | for，while，break，continue |
| class | import，from |
| is，not | global |
| def | if，elif，else |
| del | and，or |
| in | lambda |
| return | yield |
| try，except，finally | raise |

pass 不做任何事情，一般用做占位语句。

### Python逻辑运算符

“多元”赋值:将多个变量同时赋值的方法我们称为多元赋值（multuple)。建议总是加上圆括号以使得你的代码有更高的可读性

`(x, y, z) = (1, 2, 'a string')`

Python语言支持逻辑运算符，以下假设变量 a 为 10, b为 20:

|  |  |  |  |
| --- | --- | --- | --- |
| 运算符 | 逻辑表达式 | 描述 | 实例 |
| and | x and y | 如果 x 为 False，x and y 返回 False，否则它返回 y 的计算值。 | (a and b) 返回 20。 |
| or | x or y | 如果 x 是非 0，它返回 x 的计算值，否则它返回 y 的计算值。 | (a or b) 返回 10。 |
| not | not x | 如果 x 为 True，返回 False 。如果 x 为 False，它返回 True。 | not(a and b) 返回 False |

Python还支持成员运算符，测试实例中包含了一系列的成员，包括字符串，列表或组。

|  |  |  |
| --- | --- | --- |
| 运算符 | 描述 | 实例 |
| in | 如果在指定的序列中找到值返回 True，否则返回 False。 | x 在 y 序列中 , 如果 x 在 y 序列中返回 True。 |
| not in | 如果在指定的序列中没有找到值返回 True，否则返回 False。 | x 不在 y 序列中 , 如果 x 不在 y 序列中返回 True。 |

身份运算符用于比较两个对象的存储单元

|  |  | 'is' is for testing if references point to the same thing in memory |
| --- | --- | --- |
| 运算符 | 描述 | 实例 |
| is | 判断两个标识符是不是引用自一个对象 | x is y, 类似 id(x) == id(y) , 如果引用的是同一个对象则返回 True，否则返回 False |
| is not | 判断两个标识符是不是引用自不同对象 | x is not y ， 类似 id(a) != id(b)。如果引用的不是同一个对象则返回结果 True，否则返回 False。 |

删除一个数值对象的引用， 使用 del 语句。 删除对象的引用之后不能再使用这个引用(变量名)，如果试图使用一个已经被删除的对象引用， 会引发 NameError 异常。

id()函数来显示出来返回一个对象的身份,这个概念有点类似于"内存地址"。

缩进相同的一组语句构成一个代码块，我们称之代码组。

#### **Python数学函数**

Python使用 L 来显示长整型。

当计算机表述一个64位的浮点数时，一般是用10位来表达指数，用54位来表达精度。所以，当一个小数的位数超过54的时候，计算机就无法精准的表达，而只能取其近似值。

答案是：取近似值。

`eps= 0.00001`

`if abs(a - b) < eps:`

`print("a == b")`

Python 中数学运算 cmath模块运算的是复数，math 模块运算的是数学运算。

|  |  |  |
| --- | --- | --- |
| 常量 | 描述 | |
| math.pi | 数学常量 pi（圆周率，一般以π来表示） | |
| math.e | 数学常量 e，e即自然常数（自然常数）。 | |
| **函数** | **返回值 ( 描述 )** | |
| [abs(x)] | 绝对值，如abs(-10) 返回 10 | |
| [fabs(x)] | 以浮点数形式返回绝对值，如math.fabs(-10) 返回10.0 | |
| [cmp(x, y)] | 如果 x < y 返回 -1, 如果 x == y 返回 0, 如果 x > y 返回 1 | |
| [exp(x)] | e的x次幂(ex),如math.exp(1) 返回2.718281828459045 | |
| [floor(x)] | 数字的下舍整数，如math.floor(4.9)返回 4 | |
| [ceil(x)] | 数字的上入整数，如math.ceil(4.1) 返回 5 | |
| [log(x)] | 如math.log(math.e)返回1.0,math.log(100,10)返回2.0 | |
| [log10(x)] | 返回以10为基数的x的对数，如math.log10(100)返回 2.0 | |
| [max(x1, x2,...)] | 返回给定参数的最大值，参数可以为序列。 | |
| [min(x1, x2,...)] | 返回给定参数的最小值，参数可以为序列。 | |
| [modf(x)] | x的小数与整数部分，两部分带数值符号并以浮点型表示。 | |
| [pow(x, y)] | x\*\*y 运算后的值。 | |
| [round(x [,n])] | 浮点数x的四舍五入值，如给出n值，则代表舍入到小数点后的位数。 | 

所有比较运算符返回1表示真，返回0表示假。 与特殊的变量 True 和 False 等价。

|  |  |  |
| --- | --- | --- |
| 运算符 | 描述 | 实例 |
| == | 等于 | (a == b) 返回 False。 |
| != | 不等于 | (a != b) 返回 True。 |
| > | 大于 | (a > b) 返回 False。 |
| < | 小于 | (a < b) 返回 True。 |
| >= | 大于等于 | (a >= b) 返回 False。 |
| <= | 小于等于 | (a <= b) 返回 True。 |

#### **time 和 calendar**

time 和 calendar用于格式化日期和时间。

``localtime = time.localtime(time.time())`

`print("本地时间为 :", time.asctime(localtime))`

`格式化成2016-03-20 11:45:39形式`

`print ( time.strftime("%Y-%m-%d %H:%M:%S", time.localtime()) )`

每个时间戳都以自从1970年1月1日午夜（历元）经过了多长时间来表示

### 序列类型

有五个标准的数据类型：Numbers（数字）、String（字符串）、List（列表）、Tuple（元组）、Dictionary（字典）：

![](./image/png/datatype.png)

#### **字符串string**

input()函数总是返回str

Python 的三引号允许一个字符串跨多行，字符串中可以包含换行符、制表符以及其他特殊字符。

字符串从左到右索引默认0开始的，最大范围是字符串长度减1；从右到左索引默认-1开始的，最大范围是字符串开头

索引：![IMG_256](image/png/string.png)

``alphabet = "abcdefghijklmnopqrstuvwxyz"`

`for i in range(len(alphabet)):`

`print("The next letter is:", alphabet[i])`

`print("{0}{1}{0}".format("abra", "cad"))`

`print("{first}{second}{first}".format(first="abra", second="cad"))`

*translate()方法的基本用法

translate()方法用于对字符串进行字符替换或删除操作，它基于一个字符映射表（通常是一个字典或字符串），将字符串中的字符映射为新的字符或删除它们。下面是translate()方法的基本语法：

new_string = original_string.translate(translation_table)

其中，original_string是要进行字符替换或删除操作的原始字符串，translation_table是字符映射表，它定义了如何进行替换或删除操作。translate()方法返回一个新的字符串，不会修改原始字符串。

要使用translate()方法，首先需要创建一个字符映射表。字符映射表是一个字典，其中键是要被替换的字符，值是替换后的字符或None表示删除该字符。

下面是一个示例：

1.   创建字符映射表

`mapp_trans = {ord(c):None for c in (string.punctuation + string.whitespace)}`

`letters = text.translate(mapp_trans)`

`print(letters)`

在这个示例中，并删除字符串中空格和标点符号，只留下英文字母。

Python内置的startswith()字符串处理数可以帮助我们判断一个字符串中是否以某一特定的前缀字符串开始，并返回逻辑值：True或False。

同时，该函数提供了可选的两个参数，分别用于指定在字符串中搜索的起始位置和停止位置。

startswith()函数的语法格式如下：

`string_object.startswith(prefix,start,end)`

Python join() 方法用于将序列中的元素以指定的字符连接生成一个新的字符串。

`s1 = "-"`
	`s2 = ""`
	`seq = ("r", "u", "n", "o", "o", "b") # 字符串序列`
**print** (s1.join( seq ))
**print** (s2.join( seq ))`

以上实例输出结果如下：

r-u-n-o-o-b

runoob

#### **f-string**

f-string，亦称为格式化字符串常量（formatted string literals），是Python3.6新引入的字符串格式化方法:

f-string在形式上是以 f 或 F 修饰符的字符串（f'xxx' 或 F'xxx'），以大括号 {} 标明被替换的字段:

`address="10 Downing St, London, SW1A, UK"`

`person="prime minister"`

`print(f"I went to {address} to see the {person}")`

`print(F"I went to {address} to see the {person}")`

`print(f'I went to {address} to see the {person}')`

`print(F"""I went to {address} to see the {person}""")`

`print(f"This is math: { 5 \* 5 }, and this is string multiplication: { 'hello' \* 2 }")`

python 字符串格式化符号:

|  |  |
| --- | --- |
| 符   号 | 描述 |
| %c | 格式化字符及其ASCII码 |
| %s | 格式化字符串 |
| %d | 格式化整数 |
| %u | 格式化无符号整型 |
| %o | 格式化无符号八进制数 |
| %x | 格式化无符号十六进制数 |
| %X | 格式化无符号十六进制数（大写） |
| %f | 格式化浮点数字，可指定小数点后的精度 |
| %e | 用科学计数法格式化浮点数 |
| %p | 用十六进制数格式化变量的地址 |

Python 的字符串内建函数

|  |  |
| --- | --- |
| 方法 | 描述 |
| [capitalize()] | 第一个字符大写 |
| [center(width)] | 原字符串居中,并使用空格填充至长度 width 的新字符串 |
| [count(str, beg=0, end=len(string))] | str 在 string 里面出现的次数，返回指定范围内 str 出现的次数 |
| [decode(encoding='UTF-8',errors='strict')] | 以 encoding 指定的编码格式解码 string，如果出错默认报一个 ValueError 的 异 常 ， 除非 errors 指 定 的 是 'ignore' 或 者'replace' |
| [encode(encoding='UTF-8',errors='strict')] | 以 encoding 指定的编码格式编码 string，如果出错默认报一个ValueError 的异常，除非 errors 指定的是'ignore'或者'replace' |
| [endswith(obj, beg=0, end=len(string))] | 检查字符串是否以 obj 结束，如果beg 或者 end 指定则检查指定的范围内是否以 obj 结束，如果是，返回 True,否则返回 False. |
| [expandtabs(tabsize=8)] | 把字符串 string 中的 tab 符号转为空格，tab 符号默认的空格数是 8。 |
| [find(str, beg=0, end=len(string))] | 检测 str 是否包含在 string 中，如果 beg 和 end 指定范围，则检查是否包含在指定范围内，如果是返回开始的索引值，否则返回-1 |
| [format()] | 格式化字符串 |
| [index(str, beg=0, end=len(string))] | 跟find()方法一样，只不过如果str不在 string中会报一个异常. |
| [isalnum()] | 如果 string 至少有一个字符并且所有字符都是字母或数字则返回 True,否则返回 False |
| [isalpha()] | 如果 string 至少有一个字符并且所有字符都是字母则返回 True,否则返回 False |
| [isdecimal()] | 如果 string 只包含十进制数字则返回 True 否则返回 False. |
| [isdigit()] | 如果 string 只包含数字则返回 True 否则返回 False. |
| [islower()] | 如果 string 中包含至少一个区分大小写的字符，并且所有这些(区分大小写的)字符都是小写，则返回 True，否则返回 False |
| [isnumeric()] | 如果 string 中只包含数字字符，则返回 True，否则返回 False |
| [isspace()] | 如果 string 中只包含空格，则返回 True，否则返回 False. |
| [istitle()] | 如果 string 是标题化的(见 title())则返回 True，否则返回 False |
| [isupper()] | 如果 string 中包含至少一个区分大小写的字符，并且所有这些(区分大小写的)字符都是大写，则返回 True，否则返回 False |
| [join(seq)] | 以 string 作为分隔符，将 seq 中所有的元素(的字符串表示)合并为一个新的字符串 |
| [ljust(width)] | 返回一个原字符串左对齐,并使用空格填充至长度 width 的新字符串 |
| [lower()] | 转换 string 中所有大写字符为小写. |
| [lstrip()] | 截掉 string 左边的空格 |
| [maketrans(intab, outtab)] | maketrans() 方法用于创建字符映射的转换表，对于接受两个参数的最简单的调用方式，第一个参数是字符串，表示需要转换的字符，第二个参数也是字符串表示转换的目标。 |
| [max(str)] | 返回字符串 str 中最大的字母。 |
| [min(str)] | 返回字符串 str 中最小的字母。 |
| [partition(str)] | 有点像 find()和 split()的结合体,从 str 出现的第一个位置起,把 字 符 串 string 分 成 一 个 3 元 素 的 元 组 (string_pre_str,str,string_post_str),如果 string 中不包含str 则 string_pre_str == string. |
| [replace(str1,str2,num=count(str1))] | 把 string 中的 str1 替换成 str2,如果 num 指定，则替换不超过 num 次. |
| [rfind(str, beg=0,end=len(string) )] | 类似于 find() 函数，返回字符串最后一次出现的位置，如果没有匹配项则返回 -1。 |
| [rindex( str, beg=0,end=len(string))] | 类似于 index()，不过是返回最后一个匹配到的子字符串的索引号。 |
| [rjust(width)] | 返回一个原字符串右对齐,并使用空格填充至长度 width 的新字符串 |
| [rpartition(str)] | 类似于 partition()函数,不过是从右边开始查找 |
| [rstrip()] | 删除 string 字符串末尾的空格. |
| [split(str="", num=count(str))] | 以 str 为分隔符切片 string，如果 num 有指定值，则仅分隔 num+1 个子字符串 |
| [splitlines([keepends])] | 按照行('\r', '\r\n', '\n')分隔，返回一个包含各行作为元素的列表，如果参数 keepends 为 False，不包含换行符，如果为 True，则保留换行符。 |
| [startswith(obj, beg=0,end=len(string))] | 检查字符串是否是以 obj 开头，是则返回 True，否则返回 False。如果beg 和 end 指定值，则在指定范围内检查. |
| [strip([obj])] | 在 string 上执行 lstrip()和 rstrip() |
| [swapcase()] | 翻转 string 中的大小写 |
| [title()] | 返回"标题化"的 string,就是说所有单词都是以大写开始，其余字母均为小写(见 istitle()) |
| [translate(str, del="")] | 根据 str 给出的表(包含 256 个字符)转换 string 的字符,  要过滤掉的字符放到 del 参数中 |
| [upper()] | 转换 string 中的小写字母为大写 |
| [zfill(width)] | 返回长度为 width 的字符串，原字符串 string 右对齐，前面填充0 |

#### **列表list[]**

tuple (元组) 使用小括号，list [列表] 使用方括号,元组和列表是有序集合。可以将列表和元组当成普通的“数组”。

它支持字符，数字，字符串甚至可以包含列表（即嵌套）。

[头下标:尾下标] 获取的子字符串包含头下标的字符，但不包含尾下标的字符。

list(tuple) 将元组转换为列表

`x` = [1, 2, 3, 4, 5, 6, 7]

插入【8,9,10】到第三个和第四元素之间：得到[ 1, 2, 3, 8, 9, 10, 4, 5, 6, 7 ]

方法： x[3:4] = [8,9,10,4]

展开嵌套的list

`def flatten_list(nested_list):`

​	`for item in nested_list:`

​		`if isinstance(item, list):`

​			`yield from flatten_list(item)`

​		`else:`

​			`yield item`

切片（Slice）操作符

数组切片操作（ list[start:stop:step] ）

L[0:3]表示，从索引0开始取，直到索引3为止，但不包括索引3。

L[-1]取倒数第一个元素

所有数，每5个取一个： L[::5]

给定一个list或tuple，我们可以通过for循环来遍历这个list或tuple，这种遍历我们称为迭代（Iteration）。

``` [x \* x for x in range(1, 11)]`

列表生成式时，把要生成的元素x \* x放到前面，后面跟for循环，就可以把list创建出来

`[ EXPRESSION1 for x in ITERABLE ]`

#等同于：

`l = []`

`for x in ITERABLE:`

​	`l.append(EXPRESSION1)`

`[ EXPRESSION1 for x in ITERABLE (optionally) if EXPRESSION2 ]`

it is equivalent to writing:

`l = []`

`for x in ITERABLE:`

​	`if EXPRESSION2:`

​		`l.append(EXPRESSION1)`

`def flat_list_elements2(x):`

`""" Returns the flatted version of one level nested list. """`

`new_list = []`

`[new_list.extend(i) if type(i) == list else new_list.append(i) for i in x] `

`# In this case the list created``is a side effect and not used`

`return new_list`

`print(flat_list_elements2([[1], [2, 3], 4, [5, 6, 7]]))`

Python 列表截取可以接收第三个参数，参数作用是截取的步长，以下实例在索引 1 到索引 4 的位置并设置为步长为 2（间隔一个位置）来截取字符串

|  |  |
| --- | --- |
| 序号 | 方法 |
| 1 | [list.append(obj)] 在列表末尾添加新的对象 |
| 2 | [list.count(obj)] 统计某个元素在列表中出现的次数 |
| 3 | [list.extend(seq)] 在列表末尾一次性追加另一个序列中的多个值（扩展原来的列表） |
| 4 | [list.index(obj)] 从列表中找出某个值第一个匹配项的索引位置 |
| 5 | [list.insert(index, obj)] 将对象插入列表 |
| 6 | [list.pop([index=-1])] 移除列表中的最后一个元素，并且返回该元素的值 |
| 7 | [list.remove(obj)] 移除列表中某个值的第一个匹配项 |
| 8 | [list.reverse()] 反向列表中元素 |
| 9 | [list.sort(cmp=None, key=None, reverse=False)] 对原列表进行排序 |

#### **元组()**

元组用 () 小括号标识。内部元素用逗号隔开。元组的元素不能修改，相当于只读列表。

需要存储的一组值在程序的整个生命周期内都不变。元组运算符

|  |  |  |
| --- | --- | --- |
| Python 表达式 | 结果 | 描述 |
| len((1, 2, 3)) | 3 | 计算元素个数 |
| (1, 2, 3) + (4, 5, 6) | (1, 2, 3, 4, 5, 6) | 连接 |
| ('Hi!',) \* 4 | ('Hi!', 'Hi!', 'Hi!', 'Hi!') | 复制 |
| 3 in (1, 2, 3) | True | 元素是否存在 |
| for x in (1, 2, 3): print x, | 1 2 3 | 迭代 |

### 映射类型dict{}

dict (字典) 保存的是 key-value 键值对值。dict字典中的键是唯一的，不允许重复，字典用"{ }"标识。字典由索引(key)和它对应的值value组成。

dict 使用哈希表数据结构：哈希表中存储的每一条数据，叫做一个值(value)，是根据与它相关的一个被称作为键(key)的数据项进行存储的。键和值合在一起被称为“键-值 对”(key-value pairs)。 任何一个值存储的地址皆取决于它的键。哈希表中的值是没有顺序的。你拥有的是一个无序的数据集。

字典与集合都是基于哈希表（Hash Table）数据结构,字典和集合的结构特点保证了它们的成员不会重复，所以它们经常被用来去重。但是，使用它们俩去重后的结果会丢失原有列表的顺序。

字典的每个键值 key:value 对用冒号 : 分割，每个键值对之间用逗号 , 分割，整个字典包括在花括号 {} 中。

`print dict.keys() # 输出所有键key`

`print dict.values() # 输出所有值value`

创建字典dict

`{ KEY:VALUE for x in ITERABLE (optionally) if EXPRESSION2 }`

`it is equivalent to writing:`

`d = {}`

`for x in ITERABLE:`

`if EXPRESSION2:`

`d[KEY] = VALUE`

举例：

`dict['one'] = "This is one"`

`dict[2] = "This is two"`

`tinydict = {'name': 'runoob','code':6734, 'dept': 'sales'}`

`print dict['one'] # 输出键为'one' 的值`

`print dict[2] # 输出键为 2 的值`

`print tinydict # 输出完整的字典`

Python字典包含了以下内置方法：

|  |  |
| --- | --- |
| **序号** | **函数及描述** |
| 1 | [dict.clear()] 删除字典内所有元素 |
| 2 | [dict.copy()] 返回一个字典的浅复制 |
| 3 | [dict.fromkeys()] 创建一个新字典，以序列seq中元素做字典的键，val为字典所有键对应的初始值 |
| 4 | [dict.get(key, default=None)] 返回指定键的值，如果键不在字典中返回 default 设置的默认值 |
| 5 | [key in dict] 如果键在字典dict里返回true，否则返回false |
| 6 | [dict.items()] 以列表返回一个视图对象 |
| 7 | [dict.keys()] 返回一个视图对象 |
| 8 | [dict.setdefault(key, default=None)] 和get()类似, 但如果键不存在于字典中，将会添加键并将值设为default |
| 9 | [dict.update(dict2)] 把字典dict2的键/值对更新到dict里 |
| 10 | [dict.values()] 返回一个视图对象 |
| 11 | [dict.pop(key[,default])] 删除字典 key（键）所对应的值，返回被删除的值。 |
| 12 | [dict.popitem()] 返回并删除字典中的最后一对键和值。 |

`for key in dict2:`

`print 'key=%s, value=%s' % (key, dict2[key])`

`fruit_costs = {"apples": 430, "bananas": 312, "oranges": 525, "pears": 217}`

`for i in fruit_costs: # A for loop over the keys in the dictionary`

`print(i, fruit_costs[i])`

`Test for key membership using "in" and "not in"`

`"apples" in fruit_costs`

`True`

### 集合类型set

set 可以理解为只保存 key 值, set 是一个无序不重复元素集。

The basic structure is:

`{ EXPRESSION1 for x in ITERABLE (optionally) if EXPRESSION2 }`

`it is equivalent to writing:`

`l = set()`

`for x in ITERABLE:`

`if EXPRESSION2:`

`l.add(EXPRESSION1)`

可变集合(set) 和 不可变集合(frozenset)。。不可变集合(frozenset)则正好相反，即，他们有哈希值，能被用做字典的键或是作为集合中的一个成员。

迭代是 Python 最强大的功能之一，迭代也是一种集合类型。set没有特别的语法格式。使用集合的工厂方法 set()和 frozenset()创建集合

`x = { 1, 2, 3, 4 }`

`y = { 3, 4, 5, 6 }`

`print(x.union(y)) # Set union`

`print(x.intersection(y)) # Set intersection`

`print(x.difference(y)) # This is x - y`

并集：s.union(t) 或者 s | t

交集：s.intersection(t) 或者 s & t

差集：s.difference(t) 或者 s - t

集合内置方法完整列表

|  |  |
| --- | --- |
| **方法** | **描述** |
| [add()] | 为集合添加元素 |
| [clear()] | 移除集合中的所有元素 |
| [copy()] | 拷贝一个集合 |
| [difference()] | 返回多个集合的差集 |
| [difference_update()] | 移除集合中的元素，该元素在指定的集合也存在。 |
| [discard()] | 删除集合中指定的元素 |
| [intersection()] | 返回集合的交集 |
| [intersection_update()] | 返回集合的交集。 |
| [isdisjoint()] | 判断两个集合是否包含相同的元素，如果没有返回 True，否则返回 False。 |
| [issubset()] | 判断指定集合是否为该方法参数集合的子集。 |
| [issuperset()] | 判断该方法的参数集合是否为指定集合的子集 |
| [pop()] | 随机移除元素 |
| [remove()] | 移除指定元素 |
| [symmetric_difference()] | 返回两个集合中不重复的元素集合。 |
| [symmetric_difference_update()] | 移除当前集合中在另外一个指定集合相同的元素，并将另外一个指定集合中不同的元素插入到当前集合中。 |
| [union()] | 返回两个集合的并集 |
| [update()] | 给集合添加元素 |
| [len()] | 计算集合元素个数 |

枚举集合的所有排列

### sort排序

sort()原地排序，排序后替换原来的数据;sorted()属于复制排序。它默认是按字母升序排序的

`data2 = sorted(data)`

sorted() 函数以特定的顺序对给定的 iterable 对象进行排序，这个顺序是升序或降序。 sorted(iterable, key=None) 方法接受一个可选的键，指定如何排序。要在对 列表 进行排序时不考虑大写字母，请将key设置为str。

sorted(data, key=str.lower)

### 条件分支循环

#### **if_elif_else:**

python 多个条件判断，只能用 elif 来实现，如果判断需要多个条件需同时判断时，可以使用 or表示两个条件有一个成立时判断条件成功；使用 and （与）时表示只有两个条件同时成立的情况下，判断条件才成功。

`num = 8`

`#判断值是否在0~5或者10~15之间`

`if (num >= 0 and num <= 5) or (num >= 10 and num <= 15):`

`print 'hello'`

`else:`

`print 'undefine'`

#### **while**

while 判断条件(condition)：

执行语句(statements)……

在 python 中，while … else 在循环条件为 false 时执行 else 语句块：

#### Iterator迭代

区分 可迭代属性 vs 迭代器

集合数据类型如list、dict、str等是Iterable，但不是Iterator，通过iter()函数转化乘一个Iterator迭代器对象。

迭代是访问集合元素的一种方式,迭代器有两个基本的方法：iter() 和 next(),且字符串，列表或元组对象都可用于创建迭代器，迭代器对象可以使用常规 for 语句进行遍历，也可以使用 next() 函数来遍历。

`for iterating_var in sequence:`

`statements(s)`

`for letter in 'Python test string':`

`print("当前字母: %s" % letter)`

`for i in range(10):`

`print(f"i is: {i}")`

`for i in range(9, -1, -1):`

`print(f"i is: {i}")`

通过序列索引迭代

`fruits = ['banana', 'apple', 'mango']`

`for index in range(len(fruits)):`

print ('当前水果 : %s' % fruits[index])

xrange() 类似 range() , 不过当你有一个很大的范围列表时,性能远高出 range() xrange() 不会在内存里创建列表的完整拷贝. 它只被用在 for 循环中, 在 for 循环外使用它没有意义。

对一个对象调用 iter() 就可以得到它的迭代器， for 循环会自动调用迭代器的 next() 方法，list 列表解析+生成式语法：

`e = enumerate(['foo', 'bar'])`

`print(e)`

`print(next(e))`

`<enumerate object at 0x7c37d4020d10>`

`(0, 'foo')`

* 第一种语法：[expr for iter_var in iterable]

首先迭代 iterable 里所有内容，每一次迭代，都把 iterable 里相应内容放到iter_var 中，再在表达式中应用该 iter_var 的内容，最后用表达式的计算值生成一个列表。

* 第二种语法：[expr for iter_var in iterable if cond_expr]

加入了判断语句，只有满足条件的内容才把 iterable 里相应内容放到 iter_var 中，再在表达式中应用该 iter_var 的内容，最后用表达式的计算值生成一个列表。

for 循环for <item> in <iterable> 这一种结构，可迭代对象通过以 enumerate() 函数为代表的 “修饰函数”，来优化循环。

`for i, name in enumerate(names):`

`print(i, name)`

`enumerate() 同时给出偏移量和元素`

可以将一个可迭代对象转换为一个由索引和元素组成的枚举对象。

建议1：使用函数修饰被迭代对象来优化循环

2.   使用 reversed() 函数进行反向迭代

`for item in reversed(my_list):`

`print(item)`

for 循环是一种迭代结构，用于遍历 (iterate) 可迭代对象 (iterator)，如列表、元组、字符串等，中的元素，执行特定的操作。

需要嵌套遍历多个对象的多层循环代码，我们可以使用 [product()] 函数来优化它。product() 可以接收多个可迭代对象，然后根据它们的笛卡尔积不断生成结果。

`from itertools import product`

`​​def find_twelve_v2(num_list1, num_list2, num_list3):`

`   for num1, num2, num3 in product(num_list1, num_list2, num_list3):` 

`       if num1 + num2 + num3 == 12:` 

`            return num1, num2, num3`

相比之前的代码，使用 product() 的函数只用了一层 for 循环就完成了任务

zip 取代了map, python3可以将多个可迭代对象的元素组合成元组，然后返回这些元组组成的迭代器。在 for 循环中使用 zip() 函数可以方便地同时遍历多个可迭代对象。

可迭代对象的长度不相等，zip() 函数会以长度最短的可迭代对象为准进行迭代。

`for (x,y) in zip(L1,L2):`

`do something`

Counter 是一个计数器，它可以帮助我们针对某项数据进行计数。

deque 提供了一个双端队列，你可以从头/尾两端添加或删除元素。使用 [collections.deque] 类型来替代列表。因为 deque 是基于双端队列实现的，无论是在头部还是尾部追加元素，时间复杂度都是 O(1)。

`d = deque(range(50))`

`print(len(d))`

//输出: 5

`value = d.popleft()`

`print(value)`

#### **break**

break只终止最内层的循环，对于循环嵌套来说。

![](image/png/break.png)



### try:

try语句会捕获所有try下的异常并处理，出现异常直接调用except下的处理，而且会继续往下执行，忽略try中的错误。

`try:`

`except:`

`pass`

`finally:`

使用try excpet可以让你关注代码真正要做的工作。

![](image/png/try1.png)

![](image/png/try2.png)

![](image/png/try3.png)

with expression as variable:   

​	block

with所求值的对象必须有一个__enter__()方法，一个__exit__()方法。

with可以用来简化try-finally代码，看起来比try finally更清晰，所以说with用很优雅的方式处理上下文环境产生的异常。with关键字的用法如下：

1.先执行expression，然后执行该表达式返回的对象实例的__enter__函数，然后将该函数的返回值赋给as后面的变量。(注意，是将__enter__函数的返回值赋给变量)

2.然后执行block代码块，不论成功，错误，异常，在block执行结束后，会执行第一步中的实例的__exit__函数

### 函数

the `\*` 用于解引用 列表和元组到 函数参数

`l1 = ['a', 'b', 'c']`

`print(\*l1)`

`a b c`

\*\*` 用于解引用字典到 key 参数

`l1 = ['a', 'b', 'c']`

`l1.append('d')`

`line_kargs = {'lw': 1.5, 'alpha': 0.7}`

`legend_kargs = {'bbox_to_anchor': (0., 1.02, 1., .102),`

`'loc': 3}`

`def arg_print(\*l1):`

`print(l1)`

`def arg_print_dict(\*\*arg):`

`print(arg)`

`arg_print(\*l1)`

`arg_print_dict(\*\*line_kargs)`

`arg_print_dict(\*\*legend_kargs)`

#### **内置函数build in function**(BIF)

* isinstance() 函数来判断一个对象是否是一个已知的类型:

isinstance(object, classinfo)

参数：object -- 实例对象。

classinfo -- 可以是直接或间接类名、基本类型或者由它们组成的元组。

* type() 接受一个对象做为参数，并返回它的类型对象。
* cmp(), str() 和 type() 内建函数，可以用于所有的标准类型。
* 内建函数 list(),str()和 tuple()被用做在各种序列类型之间转换。
* dir() 函数返回的列表容纳了在一个模块里定义的所有模块，变量和函数。

In Python3, use the input()取代raw_input().

input可接收一个Python表达式作为输入。

* range(start, stop, step)用于生成一个整数序列，常用于 for 循环中的计数器。
* help(funcname) 返回函数的说明文档。
* `max()`, `min()`, `sum()`, `all()`, `any()`可以用于迭代器的内置函数
* 内建字符串函数.strip()、.split() 对应 .rstrip()、.rsplit()
* 文件相关BIF:

`path = os.getcwd()`

`os.chdir()`

`if not each_line.find(“:”)== -1:`

​	`(head,body)=each_line.split(“:”,1)`

`os.makedirs('/home/jcserver/python3/test_dir')`

* `import datetime`

`now_time = datetime.datetime.now()`

// 格式化字符串

`str_now_time = now_time.strftime("%Y-%m-%d %H:%M:%S")`

#### **自定义函数**

1. 函数代码块以 def 关键词开头，后接函数标识符名称和圆括号()和：。
2. 任何传入参数和自变量必须放在圆括号中间。圆括号之间可以用于定义参数。
3. 函数的第一行语句可以选择性地使用文档字符串，用于存放函数说明。
4. 函数内容以冒号起始，并且缩进。
5. return [表达式] 结束函数，选择性地返回一个值给调用方。

不带表达式的return相当于返回 None，None不属于bool型变量，属于NoneType。

def functionname( parameters ):

"函数_文档字符串"

function_suite

return [expression]

保证函数调用中实参的顺序与函数定义中形参的顺序一致.编写函数时，可给每个形参指定默认值。在调用函数中给形参提供了实参时，Python将使用指定的实参值；否则，将使用形参的默认值。

局部变量只能在其被声明的函数内部访问，而全局变量可以在整个程序范围内访问。调用函数时，所有在函数内声明的变量名称都将被加入到作用域中。Python 会智能地猜测一个变量是局部的还是全局的，它假设任何在函数内赋值的变量都是局部的。

显式声明global VarName会告诉 Python， VarName 是一个全局变量，这样 Python 就不会在局部命名空间里寻找这个变量了

`Money = 2000`

`def AddMoney():`

`“显式声明global 变量”`

`global Money`

`Money = Money + 1`

`print MoneyAddMoney()`

`print Money`

* 不定长参数

你可能需要一个函数能处理比当初声明时更多的参数。这些参数叫做不定长参数，和上述2种参数不同，声明时不会命名。基本语法如下：

`def functionname([formal_args,] \*var_args_tuple ):`

`"函数_文档字符串"`

`function_suite`

`return [expression]、`

语法：告诉你期待的输入类型和输出类型。上面代码期待的类型为int。

def read_bytes(self, size: int) -> bytes:

在 Python 3.5 中， 引入了类型注解（type hints）， 引入了变量注解（Variable Annotations）。

在声明变量时，变量的后面可以加一个冒号，后面再写上变量的类型，如 int、list 等等。

在声明方法返回值的时候，可以在方法的后面加一个箭头，后面加上返回值的类型，如 int、list 等等。

* python生成器

从句法上讲，生成器是一个带 yield 语句的函数。一个函数或者子程序只返回一次，但一个生成器能暂停执行并返回一个中间的结果----那就是 yield 语句的功能，返回一个值给调用者并暂停执行。当生成器的 next()方法被调用的时候，它会准确地从离开地方继

续。

函数调用栈通常采用后进先出（LIFO）的结构

![](image/png/function.png)

1. 避免不必要的函数调用

函数调用会产生额外的开销，因此应尽量避免不必要的函数调用。例如，可以使用循环代替递归调用，以减少函数调用的次数。

2. 使用局部变量而非全局变量

局部变量存储在函数调用栈中，而全局变量存储在全局命名空间中。使用局部变量可以减少函数调用栈的深度，从而提高程序性能。

3. 利用内置函数和库函数

Python的内置函数和库函数经过优化，通常比自定义函数更高效。在编写程序时，尽量使用这些内置函数和库函数。

4. 优化递归算法

递归算法可能导致函数调用栈过深，从而引发栈溢出错误。在编写递归算法时，应尽量优化算法，减少递归深度。

#### **递归recursive**

`def factorial_recursive(x):`

`""" Calculates factorials, x * x-1 * x-2 ... 1, for an integer >= 0"""`

​	`assert(x >= 0)`

​	`return x * factorial_recursive(x-1) if x > 1 else 1`

在递归算法中，函数会调用自己来解决更小的子问题，直到达到基本情况（递归终止条件）:

![](image/png/recursive.png)

“recursive_sum”的递归函数来计算两个整数x（包括x）和y（不包括y）之间的整数之和(把y-1看成递归终止条件)

`def recursive_sum(x,y):`

`assert(x < y)`

`return ( x + recursive_sum(x+1, y) if (y-1) > x else x)`

长度为n的布尔字符串是n个0或1个字符的字符串。编写一个递归函数来枚举给定长度的布尔字符串集，例如，对于n=3，我们有“000”、“001”、“010”、“011”、“100”、“101”、“110”、“111”

`def bool_str_recursive(n):`

`#terminate condition first...`

`if n == 1:`

​	`return ['0', '1']`

`shorter_str = bool_str_recursive(n-1)`

`return [s_str+bit for s_str in shorter_str for bit in ['0', '1'] ]`

#### **lamda匿名函数**

一个完整的 lambda“语句”代表了一个表达式，这个表达式的定义体必须和声明放在同一行。我们现在来演示下匿名函数的语法:

lambda [arg1[, arg2, ... argN]]: expression

lambda 表达式运作起来就像一个函数，当被调用时，lambda 表达式返回可调用的函数对象。一个 lambda 作用域除了局部 lambda/函数，对于程序其他部分是不能对进行访问的。

方法：

`students= [`

`{"sge":15,"name":"Tom","score":95},`

`{"sge":12,"name":"Ana","score":94},`

`{"sge":18,"name":"Bob","score":92}]`

`students_sge = sorted(students, key=lambda x: x["sge"]) # 按照学号排序 ， 从小到大`

`students_score = sorted(students, key=lambda x: x["score"], reverse=True) # 按照成绩排序 ， 从大到小`

filter(函数，序列)

filter函数用于过滤序列，过滤掉不符合条件的元素，返回由符合条件元素组成的新列表。该函数接收两个参数，第一个为函数，第二个为序列，序列的每个元素作为参数传递给函数进行判断，然后返回 True 或 False，最后将返回 True 的元素放到新列表中。

注意：Python2.7返回的是列表，Python3.x返回的是迭代器对象。

`return list(filter(fn,lst))`

`custom_filter([1,2,3,4,5], lambda x: x > 3)`

`custom_filter([1,2,3,4], lambda x: x % 2 == 0)`

`assert custom_filter([1,2,3,4], lambda x: x % 2 == 0) == [2,4]`

回调函数是一个函数，在另一个函数中被作为参数传递，并在该函数执行完后被调用。 闭包是由一个函数及其相关的引用环境组合而成的实体，可以访问函数外部的变量。 在某些情况下，回调函数需要访问到它所在的父函数的变量，这时就需要使用闭包来实现。 通过将回调函数放在闭包内部，可以将父函数的变量保存在闭包的引用环境中，使得回调函数能够访问到这些变量。

#### **偏函数partial、生成器yield**

x = list(range(100)) # requires allocating memory to store 100 integers

x = range(100) # This does not make the list, so the memory is never allocated.

偏函数是将所要承载的函数作为partial()函数的第一个参数，原函数的各个参数依次作为partial()函数后续的参数

用于生成器函数，暂停函数执行并返回一个值

存在着两个独立的逻辑：数据生成（read 调用与 chunk 判断） 与 数据消费。

`Yield is like return, in that you return a value from the function and temporarily the function exits, however the state of the function is not lost, and the function can be resumed to return more values.`

`This allows a function to act like an iterator over a sequence, where the function incrementally yields values, one for each successive resumption of the function.`

`def make_numbers(m):`

​	`i = 0`

​	`while i < m:`

​		`yield i`

​		`i += 1`

​	`for i in make_numbers(10):`

​		`print("i is now", i)`

`type(make_numbers(10))`

`<class 'generator'>`

`#We don't need to include the parentheses in some cases`

`x = sum(i\*\*2 for i in range(100)) # sum the first 100 square numbers`

## 等同于

`def square_numbers(m):`

`i = 0`

`while i < m:`

`yield i**2`

`i += 1`

`x = sum(square_numbers(100))`

`print(f"Sum of the first hundred square numbers {x}")`

### 模块

系统交互的专用库os.

# 使用 dis 模块查看字节码

import dis

# 导入模块

`import support`

`import support as spt # 其中spt 是模块support 的别名`

#导入模块 fib 的 fibonacci 函数或类，使用如下语句：

`from fib import fibonacci`

`from car import Car, ElectricCar #导入多个类`

`from fib import fibonacci as fibccc #其中fibccc是函数fibonacci 的别名`

当你导入一个模块，Python 解析器对模块位置的搜索顺序是：

1、当前目录

2、如果不在当前目录，Python 则搜索在 shell 变量 PYTHONPATH 下的每个目录。

3、如果都找不到，Python会察看默认路径。Linux默认路径一般为/usr/lib/python3/。

模块搜索路径存储在 system 模块的 sys.path 变量中。变量里包含当前目录，PYTHONPATH和由安装过程决定的默认目录。

PYTHONPATH 变量：作为环境变量，PYTHONPATH 由装在一个列表里的许多目录组成。PYTHONPATH 的语法和 shell 变量 PATH 的一样。

当解释器遇到 import 语句，如果模块在当前的搜索路径就会被导入。

linux 系统模块和包位置： /usr/lib/python3/dist-packages目录下。

#### **Python中的包**

![](image/png/package.png)

包是一个分层次的文件目录结构，它定义了一个由模块及子包，和子包下的子包等组成的 Python 的应用环境。包就是文件夹，但该文件夹下必须存在 __init__.py 文件, 该文件的内容可以为空。__init__.py 用于标识当前文件夹是一个包。

tree -L 2 /usr/lib/python3/dist-packages可以查看包的层次。

1) NumPy：用于科学计算和数据分析的库，提供了高效的多维数组和矩阵运算功能。

2) Pandas：用于数据处理和分析的库，提供了高效的数据结构和数据操作功能。

3) Matplotlib：用于数据可视化和绘图的库，提供了各种绘图函数和图形展示方式。

4) Seaborn是一个基于matplotlib的Python数据可视化库，提供了更高级的接口和更美观的默认样式，使得绘制统计图形更加方便和美观。

4) Plotly：一款交互式的数据可视化工具，可用于创建丰富的图形和可视化应用程序，支持多种编程语言和平台。

#### **pandas**

Pandas 和 NumPy 常常一起使用，Pandas 负责数据的组织、清洗和分析，而NumPy 负责底层数值计算。

![](image/png/pandas.png)

pandas.DataFrame() 这个函数的重要参数有 pandas.DataFrame(data = …, index = …,columns = …)。

其中，data 可以是各种数据类型，包括字典、列表、NumPy 数组、Pandas Series 等。这些数据将用于构建 DataFrame 的内容。

index 用于指定行标签的数据。index 是一个可选参数。函数中 columns 参数用于指定列标签的数据。它也是一个可选参数，创建的数据帧的行标签、列标签均为默认从 0 开始的整数索引。

对于已经创建的数据帧，可以通过 pandas.DataFrame.set_axis() 修改行标签 ( e )、列标签 ( d )。而代码 2 e 创建数据帧时设定了行标签、列标签。

`list_fruits = [['apple', 11],`

`['banana', 22],`

`['cherry', 33],`

`['durian', 44]]`

`df_from_list1 = pd.DataFrame(list_fruits)`

# 设定行索引

`df`_from_list1.set_axis(['a', 'b', 'c', 'd'], axis='index')

# 设定列标签

`df`_from_list1.set_axis(['Fruit', 'Number'], axis='columns')

### FILE文件

`fh = open("test.txt")`

`content = fh.readlines() # Read the contents of the file`

`print(type(content)) # Yup, content is now a list of strings`

`<class 'list'>`

`from csv import reader`

`f = open('test_table.csv', 'r')`

`nikkei_data = reader(f)`

`next(nikkei_data)`

返回一行数据

拷贝文件并按1024字节写入新文件：

`with open(src_file, "rb") as fp:`

​	`buf = fp.read()`

​	`bytes_total = len(buf)`

`with open(dest_file, "wb+") as fp_dest:`

​	`for i in range(0,len(buf),1024): # Step through sequence 1024 characters at a time`

​	`fp_dest.write(buf[i:i+1024]) #`

​	`fp_dest.flush()`

`print(bytes_total)`

不同模式打开文件的完全列表：

文件格式

t：以文本格式打开文件（默认）。

b：以二进制格式打开文件。

这一类参数可以与其它的模式参数组合使用，

* 读写模式

r：以只读方式打开文件（默认模式）。文件指针定位在文件头的位置。文件不存在会报错。

w：以只写方式打开文件。如果文件存在，则打开文件，清空文件内容，从文件头开始编辑；如果文件不存在，则创建新文件，打开编辑。

a：以追加方式打开文件，同样是只写，不允许进行读操作。如果文件存在，则打开文件，将文件指针定位到文件尾。因此，新的内容是追加在已有内容之后。如果文件不存在，则创建新文件进行写入。

+：打开一个文件进行更新（可读写）。注意：该模式不能单独使用，需要与r/w/a组合使用。文件指针的位置取决于另一个组合参数。

组合模式

r+：打开一个文件用于读写。如果文件存在，则打开文件，将文件指针定位在文件头，新写入的内容在原有内容的前面；如果文件不存在会报错。

w+：打开一个文件用于读写。如果文件存在，则打开文件，清空原有内容，进入编辑模式；如果文件不存在，则创建一个新文件进行读写操作。

a+：以追加模式打开一个文件用于读写。如果文件存在，则打开文件，将文件指针定位在文件尾，新写入的内容在原有内容的后面；如果文件不存在，则创建一个新文件用于读写。

|  |  |
| --- | --- |
| 序号 | 方法及描述 |
| 1 | [file.close()]  关闭文件。关闭后文件不能再进行读写操作。 |
| 2 | [file.flush()] 刷新文件内部缓冲，直接把内部缓冲区的数据立刻写入文件。 |
| 3 | [file.fileno()]  返回一个整型的文件描述符(file descriptor FD 整型), |
| 4 | [file.isatty()]  如果文件连接到一个终端设备返回 True，否则返回 False。 |
| 5 | [file.next()] 返回文件下一行。 |
| 6 | [file.read([size])] 从文件读取指定的字节数，如果未给定或为负则读取所有。 |
| 7 | [file.readline([size])]  读取整行，包括 "\n" 字符。 |
| 8 | [file.readlines([sizeint])]  读取所有行并返回列表，若给定sizeint>0，则是设置一次读多少字节，这是为了减轻读取压力。 |
| 9 | [file.seek(offset[, whence])] 设置文件当前位置 |
| 10 | [file.tell()] 返回文件当前位置。 |
| 11 | [file.truncate([size])] 截取文件，截取的字节通过size指定，默认为当前文件位置。 |
| 12 | [file.write(str)] 将字符串写入文件，返回的是写入的字符长度。 |
| 13 | [file.writelines(sequence)] 向文件写入一个序列字符串列表，如果需要换行则要自己加入每行的换行符。 |

* `os.listdir('dir_path'): Return the [list] of files and directories in a specified directory path.`
* `os.walk('dir_path') Recursively get the list of all files in a directory and subdirectories.`
* `os.scandir('path'): Returns directory entries along with file attribute information.`
* `glob.glob('pattern'): glob module to list files and folders whose names follow a specific pattern.`

### 类，一切皆是类

type("hello")

"hello".__class__

使用 __init__() 函数将值赋给[对象属性] \t "/home/jcserver/Documents\\x/_blank)，或者在创建对象时需要执行的其他操作。

每次使用类创建新对象时，都会自动调用 __init__() 函数。

Python类中规定，函数的第一个参数是实例对象本身，并且约定俗成，把其名字写为self。self 参数是对类的[当前实例] \t "/home/jcserver/Documents\\x/_blank)的引用，用于访问属于该类的变量。它必须是类中任意函数的首个参数：其作用相当于java中的this，表示当前类的对象，可以调用当前类中的属性和方法

python类中可以直接增加变量和修改变量，使用 del 关键字删除对象的属性

类定义不能为空，但若要写无内容的类 或类方法，使用 pass 语句来避免错误。

`import copy`

`p1 = Point(3, 4)`

`p2 = copy.copy(p1)`

`p1 == p2`

p1 is not p2 #因为拷贝属于浅拷贝，If we use copy we only clone the original objects, not the referenced objects, so the reference object is shared.

![](image/png/copy.png)

#### **b = a: 赋值引用**

a 和 b 都指向同一个对象。

![IMG_256](image/png/copy1.png)

#### **b = a.copy(): 浅拷贝**

1. a 和 b 是一个独立的对象，但他们的子对象还是指向统一对象（是引用）。

![IMG_257](image/png/copy2.png)

#### **b = copy.deepcopy(a): 深度拷贝**

a 和 b 完全拷贝了父对象及其子对象，两者是完全独立的。

![IMG_258](image/png/copy3.png)

SOLID原则：

面向对象编程中最重要的原则之一：面向接口而非具体实现来编程。

1. Single responsibility principle（单一职责原则）每个类都应该只有一种职责。
2. 类应该对扩展开放，对修改封闭。在不修改某个类的前提下，扩展它的行为。
3. 使用继承时，子类（派生类）对象应该可以在程序中替代父类（基类）对象使用，而不破坏程序原本的功能。
4. 高层模块不应该依赖于低层模块，二者都应该依赖于抽象。需要创造一个处于二者中间的抽象，然后让两个模块可以都依赖这个新的抽象层。
5. 接口是模块间相互交流的抽象协议，一个接口所提供的方法，应该就是使用方所需要的方法，不多不少刚刚好。

![](image/png/class.png)

类语法：

class ClassName(object):

'class documentation string' #类文档字符串

class_suite #类体

◄class 定义一个类，类是一种数据结构，包含属性和方法，用于创建实例对象

◄def __init__() 用于初始化对象的属性，在对象创建时自动调用

◄self 表示当前对象的引用，用于访问对象的属性和调用对象的方法

◄@property 装饰器，将方法转换为属性，使得方法像属性一样访问

◄@classmethod 装饰器，将方法定义为类方法，而不是实例方法

◄cls 用于访问类的属性和调用类的方法

◄super().__init__() 调用父类的构造方法，用于在子类的构造方法中初始化父类的属性

实例的变量名如果以__开头，就变成了一个私有变量（private），只有内部可以访问，外部不能访问，

在 Python 语言中，对象是通过引用传递的。在赋值时，不管这个对象是新创建的，还是一个已经存在的，都是将该对象的引用赋值给变量。

Python调用类的__init__()构造函数方法来创建Dog实例时，将自动传入实参self。

实参self是一个指向实例本身的引用，让实例能够访问类中的属性和方法。

my_dog = Dog(“alice”,6)

Python自动返回一个表示这条小狗的实例。我们将这个实例存储在变量my_dog中。在这里，命名约定很有用：我们通常可以认为首字母大写的名称（如Dog）指的是类，而小写的名称（如my_dog）指的是根据类创建的实例。

以下划线开头的标识符是有特殊意义的。以单下划线开头 _foo 的代表不能直接访问的类属性，需通过类提供的接口进行访问，不能用 from xxx import \* 而导入。

以双下划线开头的 __foo 代表类的私有成员，以双下划线开头和结尾的 __foo__ 代表 Python 里特殊方法专用的标识。

**继承：**

class ElectricCar(Car):

"""电动汽车的独特之处"""

def __init__(self, make, model, year):

"""初始化父类的属性"""

super().__init__(make, model, year)

定义了子类 ElectricCar。定义子类时，必须在括号内指定父类的名称。

父类也称为超类（superclass）。super()是一个特殊函数，帮助Python将父类和子类关联起来。

在ElectricCar类中，我们添加了一个名为 self.battery的属性（见）。这行代码让Python

创建一个新的 Battery 实例，并将该实例存储在ElectricCar类的属性self.battery中。每当方法__init__()被调用时，每个ElectricCar实例都包含一个自动创建的Battery实例。

class ElectricCar(Car):

"""电动汽车的独特之处"""

 def __init__(self, make, model, year):

"""初始化父类的属性，再初始化电动汽车特有的属性"""

super().__init__(make, model, year)

self.battery = Battery()

#### **抽象/实现**

抽象指对现实世界问题和实体的本质表现，行为和特征建模，建立一个相关的子集，可以用于描绘程序结构，从而实现这种模型。抽象不仅包括这种模型的数据属性，还定义了这些数据的接口。对某种抽象的实现就是对此数据及与之相关接口的现实化(realization)。现实化这个过程对于客户程序应当是透明而且无关的。

#### **封装/接口**

封装描述了对数据/信息进行隐藏的观念，它对数据属性提供接口和访问函数。通过任何客户端直接对数据的访问，无视接口，与封装性都是背道而驰的，除非程序员允许这些操作。作为实现的一部分，客户端根本就不需要知道在封装之后，数据属性是如何组织的。在 Python 中，所有的类属性都是公开的，这就需要在设计时，对数据提供相应的接口，以免客户程序通过不规范的操作来存取封装的数据属性。

#### **派生/继承/继承结构**

派生描述了子类的创建，新类保留已存类类型中所有需要的数据和行为，但允许修改或者其它的自定义操作，都不会修改原类的定义。继承描述了子类属性从祖先类继承这样一种方式。多态的概念指出了对象如何通过他们共同的属性和动作来操作及访问，而不需考虑他们具体的类。多态表明了动态（又名，运行时）绑定的存在，允计重载及运行时类型确定和验证。大部分类都是单继承的，多重继承只限用在对两个完全不相关的类进行联合

#### **自省/反射**

dir()和 type()内建函数即是实现类对象在运行期取得自身信息。

使用dir()和特殊类属性__dict__来查看一下类的属性：

工厂函数是一种返回对象的函数。它就像一个工厂，接收一些参数，根据这些参数来创建并返回不同类型的对象。工厂函数的核心目的是将对象的创建和使用分离，使得代码更加模块化和灵活。

### 正则表达式

模块：regular expression

import re

在markdown中用“\(https?://(?:[-\w.]|(?:%[\da-fA-F]{2}))+[^\s]*”通配符替换超链接成功！

[a-zA-z]+://[^\s]*

1、 数字：^[0-9]\*$

2、 n位的数字：^\d{n}$

3、 至少n位的数字：^\d{n,}$

4、 m-n位的数字：^\d{m,n}$

5、 零和非零开头的数字：^(0|[1-9][0-9]\*)$

6、 非零开头的最多带两位小数的数字：^([1-9][0-9]\*)+(.[0-9]{1,2})?$

7、 带1-2位小数的正数或负数：^(\-)?\d+(\.\d{1,2})?$

8、 正数、负数、和小数：^(\-|\+)?\d+(\.\d+)?$

9、 有两位小数的正实数：^[0-9]+(.[0-9]{2})?$

10、 有1~3位小数的正实数：^[0-9]+(.[0-9]{1,3})?$

11、 非零的正整数：^[1-9]\d\*$ 或 ^([1-9][0-9]\*){1,3}$ 或 ^\+?[1-9][0-9]\*$

12、 非零的负整数：^\-[1-9][]0-9"\*$ 或 ^-[1-9]\d\*$

13、 非负整数：^\d+$ 或 ^[1-9]\d\*|0$

14、 非正整数：^-[1-9]\d\*|0$ 或 ^((-\d+)|(0+))$

15、 非负浮点数：^\d+(\.\d+)?$ 或 ^[1-9]\d\*\.\d\*|0\.\d\*[1-9]\d\*|0?\.0+|0$

16、 非正浮点数：^((-\d+(\.\d+)?)|(0+(\.0+)?))$ 或 ^(-([1-9]\d\*\.\d\*|0\.\d\*[1-9]\d\*))|0?\.0+|0$

17、 正浮点数：^[1-9]\d\*\.\d\*|0\.\d\*[1-9]\d\*$ 或 ^(([0-9]+\.[0-9]\*[1-9][0-9]\*)|([0-9]\*[1-9][0-9]\*\.[0-9]+)|([0-9]\*[1-9][0-9]\*))$

18、 负浮点数：^-([1-9]\d\*\.\d\*|0\.\d\*[1-9]\d\*)$ 或 ^(-(([0-9]+\.[0-9]\*[1-9][0-9]\*)|([0-9]\*[1-9][0-9]\*\.[0-9]+)|([0-9]\*[1-9][0-9]\*)))$

19、 浮点数：^(-?\d+)(\.\d+)?$ 或 ^-?([1-9]\d\*\.\d\*|0\.\d\*[1-9]\d\*|0?\.0+|0)$

1、 汉字：^[\u4e00-\u9fa5]{0,}$

2、 英文和数字：^[A-Za-z0-9]+$ 或 ^[A-Za-z0-9]{4,40}$

3、 长度为3-20的所有字符：^.{3,20}$

4、 由26个英文字母组成的字符串：^[A-Za-z]+$

5、 由26个大写英文字母组成的字符串：^[A-Z]+$

6、 由26个小写英文字母组成的字符串：^[a-z]+$

7、 由数字和26个英文字母组成的字符串：^[A-Za-z0-9]+$

8、 由数字、26个英文字母或者下划线组成的字符串：^\w+$ 或 ^\w{3,20}$

9、 中文、英文、数字包括下划线：^[\u4E00-\u9FA5A-Za-z0-9_]+$

10、 中文、英文、数字但不包括下划线等符号：^[\u4E00-\u9FA5A-Za-z0-9]+$ 或 ^[\u4E00-\u9FA5A-Za-z0-9]{2,20}$

11、 可以输入含有^%&',;=?$\"等字符：[^%&',;=?$\x22]+

12、 禁止输入含有~的字符：[^~\x22]+

1、 Email地址：^\w+([-+.]\w+)\*@\w+([-.]\w+)\*\.\w+([-.]\w+)\*$

2、 域名：[a-zA-Z0-9][-a-zA-Z0-9]{0,62}(/.[a-zA-Z0-9][-a-zA-Z0-9]{0,62})+/.?

3、 InternetURL：[a-zA-z]+://[^\s]\* 或 ^http://([\w-]+\.)+[\w-]+(/[\w-./?%&=]\*)?$

4、 手机号码：^(13[0-9]|14[0-9]|15[0-9]|166|17[0-9]|18[0-9]|19[8|9])\d{8}$

5、 电话号码("XXX-XXXXXXX"、"XXXX-XXXXXXXX"、"XXX-XXXXXXX"、"XXX-XXXXXXXX"、"XXXXXXX"和"XXXXXXXX)：^(\(\d{3,4}-)|\d{3.4}-)?\d{7,8}$

6、 国内电话号码(0511-4405222、021-87888822)：\d{3}-\d{8}|\d{4}-\d{7}

7、 18位身份证号码(数字、字母x结尾)：^((\d{18})|([0-9x]{18})|([0-9X]{18}))$

8、 帐号是否合法(字母开头，允许5-16字节，允许字母数字下划线)：^[a-zA-Z][a-zA-Z0-9_]{4,15}$

9、 密码(以字母开头，长度在6~18之间，只能包含字母、数字和下划线)：^[a-zA-Z]\w{5,17}$

10、 强密码(必须包含大小写字母和数字的组合，不能使用特殊字符，长度在8-10之间)：^(?=.\*\d)(?=.\*[a-z])(?=.\*[A-Z]).{8,10}$

11、 日期格式：^\d{4}-\d{1,2}-\d{1,2}

12、 一年的12个月(01～09和1～12)：^(0?[1-9]|1[0-2])$

13、 一个月的31天(01～09和1～31)：^((0?[1-9])|((1|2)[0-9])|30|31)$

14、 钱的输入格式：

a.有四种钱的表示形式我们可以接受:"10000.00" 和 "10,000.00", 和没有 "分" 的 "10000" 和 "10,000"：^[1-9][0-9]\*$

b.这表示任意一个不以0开头的数字,但是,这也意味着一个字符"0"不通过,所以我们采用下面的形式：^(0|[1-9][0-9]\*)$

c.一个0或者一个不以0开头的数字.我们还可以允许开头有一个负号：^(0|-?[1-9][0-9]\*)$

d.这表示一个0或者一个可能为负的开头不为0的数字.让用户以0开头好了.把负号的也去掉,因为钱总不能是负的吧.下面我们要加的是说明可能的小数部分：^[0-9]+(.[0-9]+)?$

e.必须说明的是,小数点后面至少应该有1位数,所以"10."是不通过的,但是 "10" 和 "10.2" 是通过的：^[0-9]+(.[0-9]{2})?$

f.这样我们规定小数点后面必须有两位,如果你认为太苛刻了,可以这样：^[0-9]+(.[0-9]{1,2})?$

g.这样就允许用户只写一位小数.下面我们该考虑数字中的逗号了,我们可以这样：^[0-9]{1,3}(,[0-9]{3})\*(.[0-9]{1,2})?$

h.1到3个数字,后面跟着任意个 逗号+3个数字,逗号成为可选,而不是必须：^([0-9]+|[0-9]{1,3}(,[0-9]{3})\*)(.[0-9]{1,2})?$

15、 xml文件：^([a-zA-Z]+-?)+[a-zA-Z0-9]+\\.[x|X][m|M][l|L]$

16、 中文字符的正则表达式：[\u4e00-\u9fa5]

17、 双字节字符：[^\x00-\xff] (包括汉字在内，可以用来计算字符串的长度(一个双字节字符长度计2，ASCII字符计1))

18、 空白行的正则表达式：\n\s\*\r (可以用来删除空白行)

19、 HTML标记的正则表达式：<(\S\*?)[^>]\*>.\*?</\1>|<.\*? /> (网上流传的版本太糟糕，上面这个也仅仅能部分，对于复杂的嵌套标记依旧无能为力)

20、 首尾空白字符的正则表达式：^\s\*|\s\*$或(^\s\*)|(\s\*$) (可以用来删除行首行尾的空白字符(包括空格、制表符、换页符等等)，非常有用的表达式)

21、 腾讯QQ号：[1-9][0-9]{4,} (腾讯QQ号从10000开始)

22、 中国邮政编码：[1-9]\d{5}(?!\d) (中国邮政编码为6位数字)

23、 IP地址：\d+\.\d+\.\d+\.\d+ (提取IP地址时有用)

24、 IP地址：((?:(?:25[0-5]|2[0-4]\\d|[01]?\\d?\\d)\\.){3}(?:25[0-5]|2[0-4]\\d|[01]?\\d?\\d))

25、PV6 地址： (([0-9a-fA-F]{1,4}:){7,7}[0-9a-fA-F]{1,4}|([0-9a-fA-F]{1,4}:){1,7}:|([0-9a-fA-F]{1,4}:){1,6}:[0-9a-fA-F]{1,4}|([0-9a-fA-F]{1,4}:){1,5}(:[0-9a-fA-F]{1,4}){1,2}|([0-9a-fA-F]{1,4}:){1,4}(:[0-9a-fA-F]{1,4}){1,3}|([0-9a-fA-F]{1,4}:){1,3}(:[0-9a-fA-F]{1,4}){1,4}|([0-9a-fA-F]{1,4}:){1,2}(:[0-9a-fA-F]{1,4}){1,5}|[0-9a-fA-F]{1,4}:((:[0-9a-fA-F]{1,4}){1,6})|:((:[0-9a-fA-F]{1,4}){1,7}|:)|fe80:(:[0-9a-fA-F]{0,4}){0,4}%[0-9a-zA-Z]{1,}|::(ffff(:0{1,4}){0,1}:){0,1}((25[0-5]|(2[0-4]|1{0,1}[0-9]){0,1}[0-9])\\.){3,3}(25[0-5]|(2[0-4]|1{0,1}[0-9]){0,1}[0-9])|([0-9a-fA-F]{1,4}:){1,4}:((25[0-5]|(2[0-4]|1{0,1}[0-9]){0,1}[0-9])\\.){3,3}(25[0-5]|(2[0-4]|1{0,1}[0-9]){0,1}[0-9]))

26、URL 链接： ((http|ftp|https)://)(([a-zA-Z0-9\._-]+\.[a-zA-Z]{2,6})|([0-9]{1,3}\.[0-9]{1,3}\.[0-9]{1,3}\.[0-9]{1,3}))(:[0-9]{1,4})\*(/[a-zA-Z0-9\&%_\./-~-]\*)?

# pyinstaller

pip install pyinstaller

将 Python 代码打包成一个可执行文件的工具，它会将你的 Python代码和所有依赖项打包成一个单独的可执行文件，让你的代码可以在没有Python解释器的情况下运行。这使得你可以将你的 Python 应用程序发布给没有安装 Python 的用户，或者将它们放在没有 Python 环境的机器上。

使用第三方库pipreqs生成项目的 requirements.txt 文件，pipreqs会分析项目中的 Python 源代码文件，找出所有依赖的包，并将它们及其版本写入 requirements.txt 文件。pipreqs可以只将用到的库生成到requirements.txt文件。

pip install pipreqs

pipreqs ./ --encoding=utf8 --force

新建build.sh脚本进行一键打包

以串口助手为例：

Qt Designer 不需要独立下载，在安装 PySide6 后，执行sudo .venv/bin/pyside6-designer打开 Qt Designer；

修改UI界面资源后，平时使用QT creator设计器设计UI，然后可将其转化成.py文件，以供.py脚本使用。

pyside6-uic UI/robotDialog.ui > UI/robot_dialog.py



引用不是新定义一个变量，而是给已存在变量取了一个别名，[编译器] \o "编译器)不会为引用变量开辟内存空间，它和它引用的变量共用同一块内存空间

****语法：****

****类型& 引用变量名(对象名) = 引用实体；****

* 引用在定义时必须初始化
* 一个变量可以有多个引用
* 一个引用可以继续有引用
* 引用一旦引用一个实体，再不能引用其他实体
* 可以对任何类型做引用【变量、指针…】

****1、引用作为参数****

　　引用的一个重要作用就是作为函数的参数。以前的C语言中函数参数传递是值传递，

使用引用传递函数的参数，在内存中并没有产生实参的副本，它是直接对实参操作；而使用一般变量传递函数的参数，当发生函数调用时，需要给 形参分配存储单元，形参变量是实参变量的副本；如果传递的是对象，还将调用拷贝构造函数。因此，当参数传递的数据较大时，用引用比用一般变量传递参数的效 率和所占空间都好。

我们不想让其拷贝到临时变量中进行返回，是可以通过引用来进行返回的，这样就可以减少拷贝，对程序做了一小部分的优化

当需要将函数中的临时变量返回时，无论这个变量是在栈区、堆区或者静态区开辟空间，都会通过一个临时变量去充当返回值【小一点的话可能是寄存器eax，大一点可能是在上一层栈帧开好的】然后再返回给外界的值做接受

1. ****常引用****

****语法：****

常引用声明方式：const 类型标识符 &引用名=目标变量名；

引用型参数应该在能被定义为const的情况下，尽量定义为const 。

****3、引用作为返回值****

要以引用返回函数值，则函数定义时要按以下格式：

****语法：****

类型标识符 &函数名（形参列表及类型说明）
{

函数体

}

C89引入了函数原型的概念，要求在使用函数之前必须声明函数的参数类型和返回值类型。

C99的重要新特性

3.2.1 变长数组（VLA）

C99允许在声明数组时使用变量作为数组的长度，这使得数组的长度可以在运行时确定。

C99引入了C++风格的单行注释，使用//符号。

复合字面量允许在表达式中直接创建匿名的结构体或数组。

# pip的基本命令

| **工具名称** | **类型** | **Python版本支持** | **安装方式** | **特点** | **适用场景** |
| --- | --- | --- | --- | --- | --- |
| **venv**（推荐） | 内置模块 | ≥ 3.3 | 无需安装，内置 | 轻量级、官方推荐、使用简单 | 通用开发、日常项目 |
| **virtualenv** | 第三方工具 | 2.x 和 3.x | pip install virtualenv | 功能丰富、兼容多版本 | 需要兼容旧版本或高级功能 |
| **conda** | Anaconda自带 | 2.x 和 3.x | 随 Anaconda/Miniconda 安装 | 跨语言包管理、数据科学生态 | 数据科学、机器学习 |

Python包索引（PyPI）是Python编程语言的软件仓库

pip的工作流程主要包括以下步骤：

1. **查找**：在PyPI（Python包索引）上查找指定的包。
2. **下载**：从PyPI或其他指定的源下载包及其依赖。
3. **安装**：将包及其依赖安装到Python环境中。
4. **验证**：验证安装的包是否符合要求。

### 2.1 安装包

使用pip install命令安装包，例如：

pip install numpy

### 2.2 卸载包

使用pip uninstall命令卸载包，例如：

pip uninstall numpy

### 2.3 列出已安装包

使用pip list命令列出所有已安装的包：

pip list

### 2.4 显示包的信息

使用pip show命令显示指定包的信息：

pip show numpy

### 2.5 生成requirements.txt文件

使用pip freeze > requirements.txt命令生成一个包含所有依赖的requirements.txt文件，用于部署或分享环境。

### 2.6 安装包列表

使用pip install -r requirements.txt命令从requirements.txt文件中安装所有包。

### 2.7 搜索包

使用pip search命令搜索包：

pip search numpy

### 2.8 升级包

使用pip install --upgrade <packagename>命令升级包：

pip install --upgrade numpy

### 2.9 强制重新安装包

使用pip install --force-reinstall <packagename>命令强制重新安装包。

# 管理依赖关系

### 3.1 创建requirements.txt文件

使用pip freeze > requirements.txt命令创建一个包含所有依赖的requirements.txt文件。

### 3.2 安装依赖

使用pip install -r requirements.txt命令安装requirements.txt文件中的所有依赖。

### 3.3 依赖冲突处理

如果遇到依赖冲突，可以通过以下方法解决：

* 使用pip install <packagename>=<version>指定包的特定版本。
* 使用虚拟环境隔离依赖。

# 创建和管理虚拟环境

### 4.1 创建虚拟环境

使用python -m venv venv命令创建一个名为venv的虚拟环境。

### 4.2 激活虚拟环境

在Linux或macOS上：

source venv/bin/activate

### 4.3 在虚拟环境中安装包

在激活虚拟环境后，可以使用pip install命令安装包，这些包只会安装到虚拟环境中。

### 4.4 退出虚拟环境

使用以下命令退出虚拟环境：

deactivate

### 4.5 虚拟环境的好处

* 避免不同项目之间的依赖冲突。
* 保持项目环境的隔离。
* 方便分享和部署项目。

# 常见问题及解决方案

VS Code或PyCharm等编辑器打开.ipynb文件，直接调试运行。

运行前，选择好venv环境。

![](image/png/code.png)

### 5.1 安装包时遇到权限问题

使用sudo pip install <packagename>（在Linux上）或以管理员身份运行命令提示符（在Windows上）。

### 5.2 找不到某个包

检查网络连接或尝试使用pip install <packagename>。

### 5.3 解决依赖冲突

使用虚拟环境或指定包的特定版本。

### 5.4 升级pip本身

使用pip install --upgrade pip命令升级pip。