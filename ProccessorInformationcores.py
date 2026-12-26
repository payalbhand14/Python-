import platform
import psutil

print("Proccessor :",platform.processor())
print("Architecture :",platform.machine())
print("Physical cores :",psutil.cpu_count(logical=False))
print("Logical cores :",psutil.cpu_count(logical=True))