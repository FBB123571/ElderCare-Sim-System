import sys
import os
import csv
from PyQt5.QtWidgets import (QApplication, QMainWindow, QPushButton, QVBoxLayout, 
                             QWidget, QMessageBox, QTextEdit, QLabel)
from PyQt5.QtCore import Qt

# 确保 Python 能找到 modules 和 ui 文件夹
current_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.append(current_dir)

# 导入你之前写的数据库和图表模块
try:
    from modules.database import init_db, save_health_record
    from ui.chart_window import HealthChart
except ImportError as e:
    print(f"导入失败，请检查文件夹结构: {e}")

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle('智能养老陪伴机器人仿真系统 - 2026竞赛版')
        self.resize(1000, 800)

        # 1. 主布局
        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)
        self.main_layout = QVBoxLayout(self.central_widget)

        # 2. 日志显示区（用于显示报警信息）
        self.main_layout.addWidget(QLabel("🚀 系统运行日志与实时报警:"))
        self.log_display = QTextEdit()
        self.log_display.setReadOnly(True)
        self.log_display.setStyleSheet("background-color: #f0f0f0; font-family: Consolas;")
        self.main_layout.addWidget(self.log_display)

        # 3. 动态图表区（显示心率折线）
        self.main_layout.addWidget(QLabel("📊 老人健康数据实时看板 (最近20条):"))
        self.chart = HealthChart()
        self.main_layout.addWidget(self.chart)

        # 4. 控制按钮区
        self.btn_run = QPushButton('▶ 执行实验数据仿真回放 (CSV -> DB)')
        self.btn_run.setFixedHeight(50)
        self.btn_run.setStyleSheet("background-color: #28a745; color: white; font-weight: bold; font-size: 16px;")
        self.btn_run.clicked.connect(self.run_simulation)
        self.main_layout.addWidget(self.btn_run)

        # 5. 模拟对话区
        self.main_layout.addWidget(QLabel("💬 陪伴机器人对话模拟:"))
        self.chat_input = QTextEdit()
        self.chat_input.setFixedHeight(60)
        self.chat_input.setPlaceholderText("请输入老人想说的话...")
        self.main_layout.addWidget(self.chat_input)

        self.btn_send = QPushButton('发送语音指令')
        self.btn_send.clicked.connect(self.simulate_chat)
        self.main_layout.addWidget(self.btn_send)

    def run_simulation(self):
        """核心：读取CSV，存入DB，判断报警，更新图表"""
        csv_file = 'data/mock_sensor_data.csv'
        if not os.path.exists(csv_file):
            QMessageBox.warning(self, "错误", "未找到数据文件，请先运行 mock_data_generator.py")
            return

        try:
            with open(csv_file, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                count = 0
                for row in reader:
                    ts = row['timestamp']
                    hr = int(row['heart_rate'])
                    bp = row['blood_pressure']
                    bs = float(row['blood_sugar'])

                    # 存入数据库
                    save_health_record(ts, hr, bp, bs)
                    
                    # 实时报警逻辑：如果心率超过 90
                    if hr > 90:
                        self.log_display.append(f"<font color='red'>[{ts}] ⚠️ 警报：检测到心率异常（{hr} bpm）！已通知家属。</font>")
                    else:
                        self.log_display.append(f"[{ts}] 数据采集正常：心率 {hr}")
                    
                    count += 1
                
                # 更新下方的图表
                self.chart.update_chart()
                QMessageBox.information(self, "完成", f"成功处理 {count} 条实验数据并存入数据库。")

        except Exception as e:
            QMessageBox.critical(self, "运行出错", str(e))

    def simulate_chat(self):
        """模拟简单的陪伴回复逻辑"""
        user_text = self.chat_input.toPlainText()
        if user_text:
            self.log_display.append(f"<b>老人：</b>{user_text}")
            # 简单的逻辑分支模拟
            if "不舒服" in user_text or "疼" in user_text:
                reply = "机器人：收到！我已经记录了您的不适感，并准备联系医生，请先坐下休息。"
            else:
                reply = "机器人：好的，我会一直陪着您的。今天天气不错，要听首歌吗？"
            
            self.log_display.append(f"<font color='blue'><b>系统回复：</b>{reply}</font>")
            self.chat_input.clear()

if __name__ == '__main__':
    # 启动前确保数据库已初始化
    init_db()
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())