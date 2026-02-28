
import sys
import os


def genIps(n:int,ip:str):
    ip,port = ip.split(':')
    temp = ip.split('.')
    ide = int(temp.pop())
    print(temp)
    
    core = ".".join(temp)
    print(core)
    nets=[]


    ides = [ide + i for i in range(n)]
    
    sides = [str(i) for i in ides]
    ips = [core + i for i in sides]
    for i in ips:
        nets += [i +':'+port]
    return nets

def networks(args):
    l =[]
    net = []
    for i in range(0,len(args),2):
        m,nets =args[i] , args[i+1]
        l.append((m,nets))
    for e in l :
        net+=genIps(int(e[0]),e[1])
    return net
    

filename= 'machine.py'
cmds = []
args =sys.argv# ["-","20","-s","2","1.1:10","5","2.2.2:30","1","1.1.2:55"]#
n = int(args[1])
i = 0
c= 'A'

while True :
    n-=1
    cmds.append("./mchine.py "+ c +" ")
    c =chr(ord(c) + 1)
    if c == 'G':
        c = 'a'
    if n == 0 or c == "g" :
        break

if len(args)>1: 
    match args[2]:
        case '-s': 
            ips = networks(args[3::])
            
            
        case _:
            ips = genIps(n,args[2])

cmds = [a + b for a,b in zip(cmds,ips)] 

#print(cmds)
#os.system('&'.join(cmds))


