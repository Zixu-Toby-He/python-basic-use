import time
当前时间变量=time.time()
当前时间信息=time.localtime(当前时间变量)

日期模板="{}年{}月{}日"
当前年份=str(当前时间信息.tm_year)
当前月份=str(当前时间信息.tm_mon)
今天几号=str(当前时间信息.tm_mday)

if len(当前月份)==1:
	当前月份 = "0"+当前月份
if len(今天几号)==1:
	今天几号 = "0"+今天几号
日期 = 日期模板.format(当前年份,当前月份,今天几号)

时刻模板="{}:{}"
现在几点=str(当前时间信息.tm_hour)
现在几分=str(当前时间信息.tm_min)

if len(现在几点)==1:
	现在几点 = "0"+现在几点
if len(现在几分)==1:
	现在几分 = "0"+现在几分

当前时刻=时刻模板.format(现在几点,现在几分)

if __name__=="__main__":
	print("\n现在是 {} {}\n\n".format(日期, 当前时刻))
	import os
	os.system("pause")
	del os