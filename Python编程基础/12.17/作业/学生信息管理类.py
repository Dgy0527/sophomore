class Student:
    def __init__(self,name,sid,score):
        self.name=name
        self.sid=sid
        self.__score=score

    def get_score(self):
        return self.__score

    def set_score(self,new_score):
        if 0 <= new_score <= 100:
            self.__score=new_score
        else:
            print("分数不合法,不修改！")

    def show_info(self):
        print(f"姓名：{self.name},学号：{self.sid},分数：{self.__score}")

s1=Student("张三","2025001",88)
s2=Student("李四","2025002",95)

s1.show_info()
s2.show_info()

print("张三的分数：",s1.get_score())

s1.set_score(120)
s2.show_info()