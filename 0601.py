# name = input("請輸入您的名字: ")
# print("Hello, ", name, "歡迎")

# 匯入需要的功能
import tkinter as tk

# 建立主視窗
topwin = tk.Tk()

# 定義主視窗標題
topwin.title("我的第一個Python圖形介面程式")

# 設定主視窗大小與位置
topwin.geometry("600x300+50+550")

# click事件
def onClick():
    # 取得文字輸入欄位中的文字，並清除左右空白
    name = textbox1.get().strip()

    # 修改顯示結果標籤的文字
    if name:
        lable2["text"] ="Hello, " + name + " 歡迎"
    else:
        lable2["text"] = "您還沒輸入名字"

# 建立一個容器元件(面板)
panel = tk.Frame(topwin, height = 50, bg = "lightyellow", relief = tk.RAISED, bd = 2)

#將容器元件放置在主視窗的上方,且填滿視窗寬度
panel.pack(side="top", fill="x")

# 建立標籤元件
lable1 = tk.Label(panel, text = "請輸入名字: ", font = ("Arial", 16), anchor = "e", width = 12)
lable1.pack(side = "left")

# 建立文字輸入欄位
textbox1 = tk.Entry(panel, font = ("Arial", 16), width = 15)
textbox1.pack(side = "left", fill = "x", padx = 3, expand = True)

# 建立顯示結果的標籤
lable2 = tk.Label(topwin, text = "Hello,請輸入名字", font = ("Arial", 18), anchor = "center")
lable2.pack(side = "top", anchor = "center", fill = "both", expand = True, padx = 10, pady = 10)

# 建立按鈕元件
button1 = tk.Button(topwin, text = "確定Click", font = ("Arial", 16), width = 12, bg = "lightgreen", relief = tk.RAISED, bd = 2, anchor = "center", command = onClick)
button1.pack(side = "bottom", expand = True, ipadx = 10, ipady = 5)

# 啟動主程式
topwin.mainloop()
