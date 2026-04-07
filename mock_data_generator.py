import csv
import random

# 创建模拟的健康监测数据
def generate_mock_csv():
    with open('data/mock_sensor_data.csv', 'w', newline='') as f:
        writer = csv.writer(f)
        # 表头：时间戳, 心率, 血压, 血糖
        writer.writerow(['timestamp', 'heart_rate', 'blood_pressure', 'blood_sugar'])
        
        # 模拟 100 条连续数据
        for i in range(100):
            hr = random.randint(65, 95)  # 正常心率范围
            bp = f"{random.randint(110, 130)}/{random.randint(70, 85)}" # 正常血压
            bs = round(random.uniform(4.0, 6.1), 1) # 正常血糖
            writer.writerow([f'2026-03-31 10:{i:02d}', hr, bp, bs])
    print("成功生成模拟数据文件：data/mock_sensor_data.csv")

if __name__ == '__main__':
    generate_mock_csv()