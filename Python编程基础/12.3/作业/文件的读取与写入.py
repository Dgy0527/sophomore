# 1、写入
with open("test_file.txt","w",encoding="utf-8") as f:
    f.write("姓名\n")
    f.write("班级\n")
    f.write("学号\n")

# 2、追加
with open("test_file.txt","a",encoding="utf-8") as f:
    f.write("I like ctf\n")
"""
# 2、追加
add=input("请输入你要追加的个人简历信息：")
with open("test_file.txt","a",encoding="utf-8") as f:
    f.write(add)
"""

# 3、读取全部内容并打印
with open("test_file.txt","r",encoding="utf-8") as f:
    content=f.read()
print(content)