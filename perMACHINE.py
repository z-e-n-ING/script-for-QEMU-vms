
import sys
import os
def genIps(n,ip):
    ide = int(ip.split('.')[-1])
    core = ip[:-1]



    n = 20
    ides = [ide + i for i in range(n)]

    sides = [str(i) for i in ides]

    ips = [core + i for i in sides]
    return ips



filename= 'machine.py'
cmds = []
args = sys.argv
n = args[1]
i = 0
c= 'A'

if len(args>1): 
    ip,port = args[1].split(':')
    ips = genIps(n,ip)


while True :
    n-=1
    cmds.append("./mchine.py "+ c +" ")
    c =chr(ord(c) + 1)
    if c == 'Z':
        c = 'a'
    if n == 0 or c == 'z' :
        break
    
cmds = [a + b for a,b in zip(cmds,ips)] 

