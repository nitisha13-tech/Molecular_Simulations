import numpy as np
import matplotlib.pyplot as plt


m=1
k=1
x_0=1
v_0=1
x_t_list=[]
t=20
for i in np.arange(0,t,0.01):
    x_i=x_0*np.cos((np.sqrt(k/m))*i) + v_0*(np.sqrt(m/k))*(np.sin((np.sqrt(k/m))*i))
    x_t_list.append(x_i)
time=np.arange(0,t,0.01)
#print(time)
#print(x_t_list)



import numpy as np

m=1
k=1
x_0=1
v_0=1
x_new_list=[]
t=20

x_old=x_0
v_old=v_0
x_new_list.append(x_0)

for n in np.arange(0.01,t,0.01):
    x_new=x_old + v_old*(0.01) - k*x_old*(0.01)**2/2*m
    v_new=v_old - (k*x_old + k*x_new)*0.01/2

    x_new_list.append(x_new)

    x_old=x_new
    v_old=v_new

#for i in x_new_list:
    #print(i)

time=np.arange(0,t,0.01)
#print(time)

plt.figure(figsize=(8,4))
plt.plot(time,x_new_list,label="Numerical Solution",linewidth=2)
plt.plot(time,x_t_list,'r--',markevery=60,label="Analytical Solution",linewidth=1.5)
plt.xlabel("Time (s)",fontsize=12)
plt.ylabel("Displacement (x)",fontsize=12)
plt.title("Comparison of Analytical vs Numerical Solution",fontsize=13)
plt.legend(fontsize=10)
plt.grid(True,linestyle='--',alpha=0.5)
plt.tight_layout()
plt.show()
