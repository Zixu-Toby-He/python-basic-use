import os
import code
a=1
b=2

if __name__=="__main__":
	try:
		code.interact(banner="hello python\n",local=locals())
	except:
		print()
		os.system("pause")