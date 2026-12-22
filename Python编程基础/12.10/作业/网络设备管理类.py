# 题目
'''
任务背景：运维平台需要对网络设备做统一管理。请设计 NetworkDevice 类，录入设备信息，并完成规定测试。
具体要求

类创建：定义 NetworkDevice 类。
类属性：vendor = "Huawei"（厂商）。
实例方法：定义实例方法 device(self, name, ip, status="离线")，在方法内部创建 设备名称name、设备ip、设备状态status 三个实例属性，如果用户输入的ip地址合法则将输入的ip地址赋值给设备ip实例属性。
定义类方法：device_info（cls，dscp），传入设备的描述信息并打印设备的详细信息如“设备名称为路由器R1、厂商名称为huawei、IP地址为192.168.1.1、设备描述为运营商路由器，状态的离线”。
定义静态方法：is_valid_ip(ip)：判断是否为合法 IPv4 地址（4 段、每段 0–255 的整数），打印结果。
测试要求：创建对象，传入参数name=“交换机S1”，ip=“172.1.16.16”，dscp=“核心交换机”，调用实例方法打印设备信息、调用类方法打印设备描述信息、调用静态方法判断ip是否合法。

'''



class NetworkDevice:
    # 类属性：厂商
    vendor = "Huawei"

    # 题目要求：实例方法 device
    def device(self, name, ip, status="离线"):
        self.name = name
        self.status = status
        # IP合法才赋值
        if NetworkDevice.is_valid_ip(ip):
            self.ip = ip
        else:
            self.ip = "非法IP"

    # 类方法
    @classmethod
    def device_info(cls, obj, dscp):
        print(f"设备名称为{obj.name}、厂商名称为{cls.vendor}、IP地址为{obj.ip}、设备描述为{dscp}，状态为{obj.status}")

    # 静态方法校验IP
    @staticmethod
    def is_valid_ip(ip):
        parts = ip.split('.')
        if len(parts) != 4:
            print(False)
            return False
        for p in parts:
            if not p.isdigit():
                print(False)
                return False
            num = int(p)
            if num < 0 or num > 255:
                print(False)
                return False
        print(True)
        return True


# ========= 测试代码（题目指定参数） =========
dev = NetworkDevice()
# 调用实例方法device
dev.device(name="交换机S1", ip="172.1.16.16")
# 调用类方法
NetworkDevice.device_info(dev, dscp="核心交换机")
# 调用静态方法
NetworkDevice.is_valid_ip("172.1.16.16")
