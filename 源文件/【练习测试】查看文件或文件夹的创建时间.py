import os
import time

时间戳转时间对象 = time.localtime
时间格式化打印  = lambda 时间对象:time.strftime("%Y年%m月%d日 %H:%M:%S",时间对象)

def 获取时间信息(路径):
	状态 = os.stat(路径)
	try:
		创建时间 = 状态.st_birthtime
	except:
		# 不支持 st_birthtime 且为 windows 环境？
		创建时间 = 状态.st_ctime
	修改时间 = 状态.st_mtime
	访问时间 = 0
	if "st_atime" in dir(状态):
		访问时间 = 状态.st_atime
	return 创建时间,修改时间,访问时间
if __name__=="__main__":
	路径有效 = False
	路径 = "."
	while(not(路径有效)):
		路径 = input("请输入路径（文件或文件夹）:")
		路径有效 = os.path.exists(路径)
		os.system("cls")
	创建时间,修改时间,访问时间 = 获取时间信息(路径)
	print("文件路径：{}".format(路径))
	print("创建时间：{}".format(时间格式化打印(时间戳转时间对象(创建时间))))
	print("修改时间：{}".format(时间格式化打印(时间戳转时间对象(修改时间))))
	print("访问时间：{}".format(时间格式化打印(时间戳转时间对象(访问时间))))
	os.system("pause")
