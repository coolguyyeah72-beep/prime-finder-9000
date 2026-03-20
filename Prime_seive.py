from tqdm import trange,tqdm
from psutil import Process
from time import perf_counter_ns as perfCounterNs
from math import sqrt , floor
import matplotlib.pyplot as plt
import csv , os

if os.path.exists("Current_graph_temp.csv"):
    os.remove("Current_graph_temp.csv")
maxP=int(input("what number do you want the sieve to search to:"))
toPlotOrNotToPlot=input("do you want a plot of ram usage over time? Y/N: ")
if toPlotOrNotToPlot =="Y" or toPlotOrNotToPlot =="y":
    toPlotOrNotToPlot=True
else:
    toPlotOrNotToPlot=False

process = Process() #this is for the psutil module. used for ram tracking

primelist=[]
#list generator
primelist.append(2)
for i in trange(3,maxP+1,2,desc="generating list of values"):
    primelist.append(i)
print(f"current ram usage is {(process.memory_info().rss)/1000000}mb  ")
input("enter to continue")
start=perfCounterNs()
max_check=floor(sqrt(maxP))
if toPlotOrNotToPlot:
    grapher=open("Current_graph_temp.csv","a",newline="")
index = 0 
for index_value in range(len(primelist)): #glorified for loop, it just works
    currentcheck = primelist[index]
    if currentcheck >= max_check:
        break
    RAM =(process.memory_info().rss)/1000000
    if toPlotOrNotToPlot:
        graphwriter = csv.writer(grapher, delimiter=',',
        quotechar='|', quoting=csv.QUOTE_MINIMAL)
        elapsed= (perfCounterNs()-start)/10*9
        graphwriter.writerow([elapsed,RAM])

    print(f"\ramount left to check = {len(primelist)}, checking {currentcheck} current ram usage is {RAM}mb    ",end="")
    oldlength = len(primelist)
    index+=1
    #print(primelist)
    if currentcheck==2:
        continue
    primelist=[x for x in primelist if x%currentcheck!=0 or x<=currentcheck] #the real meat and potatoes
    #print(primelist)

end = perfCounterNs()
try:
    grapher.close()
except:
    pass
print("")
print(f"this took {(end- start)/10**9} seconds")
print("done there are",len(primelist),"primes up to",maxP)
print("writing primes to txt file")
with open(f"primes up to {maxP}.txt","w") as text:
    text.write(f"there are {len(primelist)} primes up to {maxP}\n")
    for primes in tqdm(primelist,desc="writing to file"):
        text.write(f"{primes}\n")
print("finished the prime file")
#input("press enter to see all twin primes up to this point")
#print("\nnow working on twinprime file")
twinprimes = []
twinprimes = [(x,x+2) for index,x in tqdm(enumerate(primelist),desc="searching for twin primes") if index<len(primelist)-2 if primelist[index+1]-primelist[index] == 2 ]
del primelist #this ensures that you dont run out of ram
print(f"there are {len(twinprimes)} pairs up to {maxP}")
with open(f"twinprimes to {maxP}.txt","w") as text:
    text.write(f"there are {len(twinprimes)} twin prime pairs")
    for value in tqdm(twinprimes,desc="now making twin prime file"):
        text.write(f"{value}\n")


if toPlotOrNotToPlot:
    ramY=[]
    timeX=[]
    with open("Current_graph_temp.csv","r",newline="") as chartvalues:
        chartreader = csv.reader(chartvalues, delimiter=',', quotechar='|')
        for rows in chartreader:
            timeX.append(float(rows[0]))
            ramY.append(float(rows[1]))

    plt.plot(timeX, ramY, '-')
    plt.xlabel("time in seconds")
    plt.ylabel("ram usage of program")
    plt.xticks([timeX[0],timeX[-1]])
    plt.yticks([ramY[0],ramY[-1]])
    plt.show()
