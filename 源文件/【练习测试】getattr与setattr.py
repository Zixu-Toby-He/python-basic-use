class 测试类1:
	def __init__(self,属性1,属性2,属性3):
		self.属性1 = 属性1
		self.属性2 = 属性2
		self.属性3 = 属性3
#class 测试类2:
#	def __init__(self,属性1,属性2,属性3,**更多属性):
#		测试类.属性1 = 属性1
#		测试类.属性2 = 属性2
#		测试类.属性3 = 属性3
#	def __getattr__(self,)

def main():
	print("对象1 = 测试类1(1,2.0,\"3\")")
	对象1 = 测试类1(1,2.0,"3")
	print("对象1.属性1            -> {}".format(对象1.属性1))
	print("getattr(对象1,\"属性1\") -> {}".format(getattr(对象1,"属性1")))
	print("")

	对象1成员表 = {}
	for 成员 in dir(对象1):
		对象1成员表[成员] = getattr(对象1, 成员)
	print("dir(对象1) -> 以下\n\t{}".format(dir(对象1)))
	print("对象1中所有属性")
	for 成员,值 in 对象1成员表.items():
		print("\t{:<20s} -> {}".format(成员,repr(值)))
	print("")
	
	print("hasattr(对象1,\"新对象\") -> {}".format(hasattr(对象1,"新对象")))
	对象1.__dict__["新对象"] = [4, 5, 6]
	print("对象1.__dict__[\"新对象\"] = [4,5,6]")
	print("对象1.新对象 -> {}".format(对象1.新对象))
	print("setattr(对象1, \"新对象\", (7,8,9))")
	setattr(对象1, "新对象", (7,8,9))
	print("对象1.新对象 -> {}".format(对象1.新对象))
	

if __name__=="__main__":
	try:
		main()
	except Exception as e:
		import traceback
		traceback.print_exc()
	print("")
	input("回车继续")
		