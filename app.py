import platform
import socket
import os
import datetime

print("=" * 50)
print("   OS2 Task - Docker + GitHub Actions")
print("   Name: Youssef Soltan")
print("   ID  : __STUDENT_ID__")
print("=" * 50)
print("Container hostname :", socket.gethostname())
print("Operating System   :", platform.system(), platform.release())
print("Machine            :", platform.machine())
print("Python version     :", platform.python_version())
print("Process ID (PID)   :", os.getpid())
print("Current time (UTC) :", datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M:%S"))
print("=" * 50)
print("Hello from inside the Docker container!")
