#importing all that is needed
import random
from math import pi
import matplotlib.pyplot as plt #for simulation and maybe graph?

#user's input 

acc=int(input('Choose No. of Points to Plot per Trial: (0-5) '))
tri=int(input('Choose No. of Trials: (0-7) '))

#defining scale of accuracy and trials

dic1={0:1, 1:10, 2:100, 3:1000, 4:10000, 5:100000, 6:1000000}
dic2={0:1, 1:25, 2:50, 3:100, 4:250, 5:500, 6:750, 7:1000}

n=dic1[acc]
num=dic2[tri]

#printing runtime warning

if n*num>10**6:
    print('Warning! Large No. of Points per Trial combined with Large No. of Trials may lead to increased Computing Time.')

#doing the maths of monte carlo pi estimation
# and collecting points for plotting graph

def pi_est():
    count_c=0
    count_t=0
    points_i=[]
    points_o=[]
    for i in range(0,n):
        x=random.uniform(0,1)
        y=random.uniform(0,1)
        if x**2+y**2<=1:
            count_c+=1
            points_i.append((x,y))
        else:
            points_o.append((x,y))
        count_t+=1
    pi_1=4*count_c/count_t
    return pi_1, points_i, points_o

#running estimation for 'num' no. of trials

def pi_tri():
    sum_pi=0
    for i in range(0,num):
        pi_in, circle, total=pi_est()
        if i==0:
            inner=circle
            outer=total
        sum_pi+=pi_in
    return sum_pi, inner, outer
sum_of_pi, inner_points, outer_points=pi_tri()

pi_fin=sum_of_pi/num #calculating mean value of pi

#Finding x,y coordinates
x_in=[]
y_in=[]
for j in inner_points:
        x_in.append(j[0])
        y_in.append(j[1])

x_out=[]
y_out=[]
for k in outer_points:
    x_out.append(k[0])
    y_out.append(k[1])

#printing estimate and error percentage

print('Number of trials:', num)
print('Estimate of pi:', pi_fin)
print('Actual value of pi:', pi)
print('% Error:', abs(pi-pi_fin)/pi*100)

#plotting simulation

plt.scatter(x_in,y_in)
plt.scatter(x_out,y_out)
plt.xlim(0,1)
plt.ylim(0,1)
plt.show()
