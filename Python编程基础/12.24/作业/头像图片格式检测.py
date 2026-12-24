"""
我们在网站上传头像时，需要按照网站的要求上传指定格式的图片文件，若上传非指定的文件格式会出现错误的提示。例如，某网站只允许用户上传 JPG、PNG 和 GIF 格式的头像。
本题要求编写代码，通过`if-elif-else`语句实现用户上传头像图片格式检测的功能，要求检查用户输入的格式是否为 JPG、PNG 和 GIF 格式，如果是则提示上传成功，否则提示上传失败。
"""

img_type=input("请输入图片格式：").upper()
if img_type == "JPG":
    print("上传成功")
elif img_type == "PNG":
    print("上传成功")
elif img_type == "GIF":
    print("上传成功")
else:
    print("上传失败")