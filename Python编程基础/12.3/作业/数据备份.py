import os

def backup_file(src_file,dest_dir):
    """逐行复制单个源文件到备份目录"""
    # 构建备份后的完整路径
    dest_path=os.path.join(dest_dir,os.path.basename(src_file))
    with open(src_file,'r',encoding='utf-8') as f_read:
        with open(dest_path,'w',encoding='utf-8') as f_write:
            # 逐行复制
            for line in f_read:
                f_write.write(line)
    print(f"文件备份成功：{src_file} -> {dest_path}")

def main():
    # 1、接受用户输入(待备份的文件/文件夹、备份存放目录) 
    source=input("请输入要备份的文件/文件夹路径：").strip()
    backup_dir=input("请输入备份存放的目标目录").strip()

    # 2、备份目录不存在就创建
    if not os.path.exists(backup_dir):
        os.makedirs(backup_dir)
        print(f"备份目录不存在,已创建:{backup_dir}")

    # 3、判断要备份的是文件还是文件夹
    if os.path.isfile(source):
        # 要备份的是文件时,存在才备份,不存在则提示退出
        if not os.path.exists(source):
            print(f"要备份的文件{source}不存在，程序退出")
            return
        backup_file(source,backup_dir)
    elif os.path.isdir(source):
        # 要备份的是文件夹时,遍历里面所有文件逐个备份
        for filename in os.listdir(source):
            full_src = os.path.join(source,filename)
            # 只备份文件,跳过子文件夹
            if os.path.isfile(full_src):
                backup_file(full_src,backup_dir)
    else:
        print("输入的路径既不是文件也不是文件夹，退出")

if __name__=="__main__":
    main()