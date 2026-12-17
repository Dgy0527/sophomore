class Person:
    def __init__(self,name,gender,age):
        self.name=name
        self.gender=gender
        self.age=age

    def show_info(self):
        print(f"姓名：{self.name},性别：{self.gender},年龄：{self.age}")

class Student(Person):
    def __init__(self,name,gender,age):
        super().__init__(name,gender,age)
        self.__ID=""
        self.__dept=""
        self.__major=""
        self.__total=0

    def set_info(self,sid,dept,major):
        self.__ID=sid
        self.__dept=dept
        self.__major=major

    def cal_score(self,*scores):
        self.__total=sum(scores)

    def show_info(self):
        print(f"姓名：{self.name},学号：{self.__ID},性别：{self.gender},年龄：{self.age},"
              f"学院：{self.__dept},专业及班级：{self.__major},总成绩：{self.__total}")

stu=Student("张三","男",19)
stu.set_info("20250101","网络安全学院","信息安全技术应用2班")    
stu.cal_score(90,100,80)
stu.show_info()


    