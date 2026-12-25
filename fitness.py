print("=== 健身訓練計算器 ===")

weight = float(input("請輸入訓練重量(公斤)："))
reps = int(input("請輸入訓練次數："))
sets = int(input("請輸入訓練組數："))

volume = weight * reps
total_volume = volume * sets

print(f"單組訓練量：{volume} 公斤")
print(f"全部訓練量：{total_volume} 公斤")