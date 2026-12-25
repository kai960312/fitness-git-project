print("=== 健身訓練計算器 ===")

weight = float(input("請輸入訓練重量(公斤)："))
reps = int(input("請輸入訓練次數："))

volume = weight * reps

print(f"單組訓練量：{volume} 公斤")