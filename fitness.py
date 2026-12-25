print("=== 健身訓練計算器 ===")

weight = float(input("請輸入訓練重量(公斤)："))

if weight <= 0:
    print("錯誤：訓練重量必須大於零！")
else:
    reps = int(input("請輸入訓練次數："))
    sets = int(input("請輸入訓練組數："))

    volume = weight * reps
    total_volume = volume * sets
    pounds = weight * 2.20462

    print(f"單組訓練量：{volume} 公斤")
    print(f"全部訓練量：{total_volume} 公斤")
    print(f"訓練重量換算：{pounds:.2f} 磅")