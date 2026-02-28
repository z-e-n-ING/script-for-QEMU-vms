import sys
import os
import subprocess
tests = ["python perMACHINE.py 20 -s 2 192.168.10.1:3030 3 192.168.2.3:8080 4 192.168.20.54:2014 ","python d:/crs/perMACHINE.py 20 192.168.10.1:3030"]
for test in tests :
    result  = subprocess.run(test,capture_output=True,text=True)#test 3 
    print(result.stdout)
    print(result.stderr)
