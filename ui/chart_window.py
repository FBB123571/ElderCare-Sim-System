import sqlite3
import matplotlib.pyplot as plt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure

# 设置中文字体，防止乱码（根据系统环境，SimHei 是 Windows 常用字体）
plt.rcParams['font.sans-serif'] = ['SimHei'] 
plt.rcParams['axes.unicode_minus'] = False

class HealthChart(FigureCanvas):
    def __init__(self):
        # 1. 创建 Figure 对象，设置背景色和边距
        self.fig = Figure(figsize=(5, 4), dpi=100, facecolor='#f8f9fa')
        self.ax = self.fig.add_subplot(111)
        super().__init__(self.fig)
        
        # 初始化美化
        self.setup_style()

    def setup_style(self):
        """设置图表的基础样式"""
        self.ax.set_title('老人实时健康监测仿真', fontsize=12, fontweight='bold')
        self.ax.set_xlabel('最近采样点 (Time)', fontsize=10)
        self.ax.set_ylabel('心率 (bpm)', fontsize=10)
        self.ax.grid(True, linestyle=':', alpha=0.5)

    def update_chart(self):
        """从数据库读取数据并重绘图表"""
        try:
            # 连接数据库
            conn = sqlite3.connect('data/elder_care.db')
            cursor = conn.cursor()
            
            # 取最近的 20 条数据
            # 排序逻辑：先按 ID 倒序取 20 条，再按时间正序排列以便绘图
            cursor.execute('SELECT heart_rate, timestamp FROM health_data ORDER BY id DESC LIMIT 20')
            rows = cursor.fetchall()
            conn.close()

            if not rows:
                return

            # 数据处理
            data = [row[0] for row in rows][::-1] 
            # 如果想展示时间戳，可以在这里处理 timestamps = [row[1][-5:] for row in rows][::-1]

            # 2. 清除旧图，重新绘制
            self.ax.clear()
            
            # 绘制“健康阈值”背景区域（60-90 bpm 设为绿色安全区）
            self.ax.axhspan(60, 90, color='green', alpha=0.1, label='正常范围')
            
            # 绘制心率折线
            # color='red' 代表心率，ms=6 是点的大小
            self.ax.plot(data, marker='o', markersize=6, linestyle='-', 
                         linewidth=2, color='#e74c3c', label='实时心率')

            # 3. 细节美化
            self.ax.set_title('老人实时健康监测回放', fontsize=12)
            self.ax.set_ylim(40, 130)  # 固定 y 轴范围，防止图表抖动
            self.ax.set_ylabel('心率 (bpm)')
            self.ax.set_xlabel('连续采样样本')
            
            # 标记最新数值
            current_hr = data[-1]
            color = 'red' if current_hr > 90 or current_hr < 60 else 'darkgreen'
            self.ax.text(len(data)-1, current_hr + 5, f'{current_hr}', 
                         color=color, fontweight='bold', ha='center')

            self.ax.legend(loc='upper left', fontsize=8)
            self.ax.grid(True, linestyle='--', alpha=0.3)

            # 4. 刷新画布
            self.draw()
            
        except Exception as e:
            print(f"图表更新失败: {e}")