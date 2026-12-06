# Canvas Studio

使用 Python 和 Tkinter 製作的簡易繪圖程式。

## 製作動機

想嘗試使用 Python 製作一個有操作介面的應用程式，
因此選擇小畫家作為練習題目。

除了基本的繪圖功能，也加入了上一步、下一步、
檔案儲存及圖片匯出等功能，練習課堂上學過的
程式設計與資料結構。

## 功能

- 自由手繪
- 橡皮擦
- 直線、矩形、橢圓繪製
- 選擇畫筆顏色
- 調整畫筆粗細
- 上一步與下一步
- 清除畫布
- 儲存及開啟 JSON 檔案
- 匯出 PNG 圖片

## 使用工具

- Python
- Tkinter
- Pillow
- Visual Studio Code

## 程式檔案

| 檔案 | 用途 |
| --- | --- |
| main.py | 主視窗及按鈕配置 |
| canvas.py | 畫布及滑鼠操作 |
| tools.py | 不同圖形的繪製 |
| history.py | 上一步與下一步 |
| file_manager.py | 檔案讀取、儲存及圖片匯出 |

## 執行方式

安裝所需套件：

    pip install -r requirements.txt

執行程式：

    python main.py

## 快捷鍵

| 快捷鍵 | 功能 |
| --- | --- |
| Ctrl + Z | 上一步 |
| Ctrl + Y | 下一步 |
| Ctrl + S | 儲存 |
| Ctrl + O | 開啟檔案 |

## 未來想增加的功能

- 匯入圖片
- 文字輸入
- 圖形選取與移動
- 自訂畫布大小
- 更多筆刷樣式
