import os
import traceback

def 函数样例(x, y, z = 1):
	a = x*y
	b = y / z - 1
	c = ((z + x == 5) and (bool(b) == True))
	d = a + b + int(c)
	return d
lambda函数样例 = lambda x,y,z: (x*y) + (y / z - 1) + int((z + x == 5) and (bool(y / z - 1) == 0))

函数样例属性 = 函数样例.__code__
lambda函数样例属性 = lambda函数样例.__code__

try:
	print("函数样例属性.co_argcount   :\t", repr(函数样例属性.co_argcount   ))
	print("函数样例属性.co_code       :\t", repr(函数样例属性.co_code       ))
	print("函数样例属性.co_consts     :\t", repr(函数样例属性.co_consts     ))
	print("函数样例属性.co_filename   :\t", repr(函数样例属性.co_filename   ))
	print("函数样例属性.co_firstlineno:\t", repr(函数样例属性.co_firstlineno))
	print("函数样例属性.co_flags      :\t", repr(函数样例属性.co_flags      ))
	print("函数样例属性.co_name       :\t", repr(函数样例属性.co_name       ))
	print("函数样例属性.co_names      :\t", repr(函数样例属性.co_names      ))
	print("函数样例属性.co_nlocals    :\t", repr(函数样例属性.co_nlocals    ))
	print("函数样例属性.co_stacksize  :\t", repr(函数样例属性.co_stacksize  ))
	print("函数样例属性.co_varnames   :\t", repr(函数样例属性.co_varnames   ))
	print()
	print()
	print("lambda函数样例属性.co_argcount   :\t", repr(lambda函数样例属性.co_argcount   ))
	print("lambda函数样例属性.co_code       :\t", repr(lambda函数样例属性.co_code       ))
	print("lambda函数样例属性.co_consts     :\t", repr(lambda函数样例属性.co_consts     ))
	print("lambda函数样例属性.co_filename   :\t", repr(lambda函数样例属性.co_filename   ))
	print("lambda函数样例属性.co_firstlineno:\t", repr(lambda函数样例属性.co_firstlineno))
	print("lambda函数样例属性.co_flags      :\t", repr(lambda函数样例属性.co_flags      ))
	print("lambda函数样例属性.co_name       :\t", repr(lambda函数样例属性.co_name       ))
	print("lambda函数样例属性.co_names      :\t", repr(lambda函数样例属性.co_names      ))
	print("lambda函数样例属性.co_nlocals    :\t", repr(lambda函数样例属性.co_nlocals    ))
	print("lambda函数样例属性.co_stacksize  :\t", repr(lambda函数样例属性.co_stacksize  ))
	print("lambda函数样例属性.co_varnames   :\t", repr(lambda函数样例属性.co_varnames   ))
except:
	traceback.print_exc()
finally:
	print()
	os.system("pause")