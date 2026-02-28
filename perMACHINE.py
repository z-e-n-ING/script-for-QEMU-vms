
import sys
import os
def genIps(n,ip):
    ip,port = ip.split(':')
    ide = int(ip.split('.')[-1])
    core = ip[:-1]
    nets=[]


    n = 20
    ides = [ide + i for i in range(n)]

    sides = [str(i) for i in ides]
    ips = [core + i for i in sides]
    for i in ips:
        nets += [i +':'+port]
    return nets

# def networks(args):
#     l =[]
    
#     for i in range(0,len(args),2):
#         m,nets =args[i] , args[i+1]
#         l.append((m,nets))
#     for e in l :
        
        
    

filename= 'machine.py'
cmds = []
args = sys.argv
n = args[1]
i = 0
c= 'A'

if len(args>1): 
    match args[2]:
        # case '-s': 
        #     networks(args[3::])
            
            
        case _:
            ips = genIps(n,args[3])


while True :
    n-=1
    cmds.append("./mchine.py "+ c +" ")
    c =chr(ord(c) + 1)
    if c == 'Z':
        c = 'a'
    if n == 0 or c == 'z' :
        break
    
cmds = [a + b for a,b in zip(cmds,ips)] 


