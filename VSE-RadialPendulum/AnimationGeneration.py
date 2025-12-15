#引入所需的库
from scipy.fft import fft,fftfreq
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from matplotlib.patches import Circle
import matplotlib.animation as animation

# 设置中文字体
plt.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False

#数据提取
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

#动画函数
def anipicture(x,y,interval=50):

    fig, ax = plt.subplots(figsize=(10,8)) #画板总宣称

    # 设置坐标轴范围
    margin_x = (max(x) - min(x)) * 0.1
    margin_y = (max(y) - min(y)) * 0.1
    ax.set_xlim(min(x) - margin_x, max(x) + margin_x)
    ax.set_ylim(min(y) - margin_y, max(y) + margin_y)
    
    #细节修饰
    ax.set_xlabel('X坐标')
    ax.set_ylabel('Y坐标')
    ax.set_title('坐标点运动轨迹动画')
    ax.grid(True, alpha=0.3)

    #初始化元素
    lines, = ax.plot([],[],'b-', alpha = 0.7, linewidth = 2, label = '运动轨迹')
    current_point, = ax.plot([], [], 'ro', markersize=8, label='当前位置')
    start_point, = ax.plot(x[0], y[0], 'go', markersize=10, label='起点')
    
    #初始函数
    def init():
        lines.set_data([],[])
        current_point.set_data([], [])
        return lines, current_point

    #更新函数
    def update(frame):
        lines.set_data(x[:frame+1],y[:frame+1])
        current_point.set_data([x[frame]], [y[frame]])
        return lines, current_point
    
    #创建动画
    anim = FuncAnimation(
        fig, update, frames=len(x),
        init_func=init, blit=True, interval=interval, repeat=True
    )

    plt.legend() #自动显示标签

    plt.tight_layout()
    plt.show()

    return anim

anim = anipicture(x,y,2)