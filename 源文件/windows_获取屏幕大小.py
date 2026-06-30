import win32.win32api
import win32.win32gui
import win32.win32print
import win32.lib.win32con

def main():
	屏幕信息 = win32.win32gui.GetDC(0)

	长度 = win32.win32print.GetDeviceCaps(屏幕信息, win32.lib.win32con.DESKTOPHORZRES)
	宽度 = win32.win32print.GetDeviceCaps(屏幕信息, win32.lib.win32con.DESKTOPVERTRES)
	print("屏幕实际长 {} 像素，宽 {} 像素".format(长度,宽度))
	
	放缩长度 = win32.win32api.GetSystemMetrics(0)
	放缩宽度 = win32.win32api.GetSystemMetrics(1)
	
	print("放缩比例下长 {}，宽 {}".format(放缩长度,放缩宽度))
	放缩比例 = 0.5*(长度/放缩长度 + 宽度/放缩宽度)
	print("放缩比例：{}".format(放缩比例))

try:
	main()
except:
	import traceback
	traceback.print_exc()
finally:
	input("回车继续")

