#引入所需的库
from scipy.fft import fft,fftfreq
import numpy as np
import matplotlib.pyplot as plt

# 设置中文字体
plt.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False

#数据提取函数
def read_file(file_path):
    file = open(file_path,'r',encoding='utf-8')

    lines = file.readlines()

    file.close()

    x_line = []
    y_line = []

    for i in lines:
        i = i.strip()
        i = i.replace('(',' ').replace(')','')
        i = i.split(',')
        x,y = map(float,i)
        x_line.append(x)
        y_line.append(y)
    
    return np.array(x_line),np.array(y_line)


#数据处理
x, y = read_file('test.txt') #提取数据

dt = 0.01
N = len(x) #设置基本量

xline = fftfreq(N, dt)[:N//2] #绘图用横轴

x_fft = fft(x)
y_fft = fft(y) #fft计算

x_fft = np.abs(2.0/N*x_fft[:N//2])
y_fft = np.abs(2.0/N*y_fft[:N//2]) #结果处理为所需结果


#绘图
fig, axes = plt.subplots(1,3, figsize = (15,7)) #画板总宣称

axes[0].plot(xline,x_fft,'b-',linewidth = 1) #图形本体
axes[0].set_title('X方向幅度频域谱') #标题
axes[0].set_xlabel('频率') #x轴标签
axes[0].set_ylabel('幅度') #y轴标签
axes[0].grid(True) #显示网格
axes[0].set_xlim(0,0.4) #设置x轴显示范围

axes[1].plot(xline,y_fft,'b')
axes[1].set_xlim(0,0.4)
axes[1].set_title('Y方向幅度频域谱')
axes[1].set_xlabel('频率')
axes[1].set_ylabel('幅度')
axes[1].grid(True)
axes[1].set_xlim(0,0.4)

axes[2].plot(x,y)

fig.suptitle('实验结果绘图') #总标题

plt.tight_layout() #自动适配各组件让画面美观
plt.show() #展示