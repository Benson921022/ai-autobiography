# AI 自傳修飾小幫手

期末上機考題目三。使用 Groq AI 將自傳或申請動機改寫成指定語氣，並提供修改建議。

## 安裝與執行

1. 安裝 Python 3.10 或更新版本。
2. 執行 `python -m pip install -r requirements.txt`。
3. 在專案根目錄建立 `.env`，填入自己的 `GROQ_API_KEY`（參考 `.env.example`）。
4. 執行 `python app.py`，開啟終端機顯示的本機網頁網址。

請勿將含有真實 API key 的 .env 提交到 GitHub。

## 系統架構

本系統採用四層式架構，各層負責不同的功能，降低程式耦合度並方便維護與測試。

| 檔案名稱 | 架構分層 | 主要職責 |
| --- | --- | --- |
| config.py | 設定層 | 定義語氣清單、字數限制、建議條數及 AI 模型名稱 |
| ai_client.py | AI 呼叫層 | 讀取 API Key、組合 AI 指令、呼叫 Groq API 及提供假的 AI |
| service.py | 應用邏輯層 | 輸入驗證、字數計算、AI 回覆解析及處理訊息 |
| app.py | 介面層 | 建立 Gradio 網頁介面及處理使用者操作 |
| requirements.txt | 套件管理 | 記錄專案所需的 Python 套件 |
| .gitignore | 版本控制設定 | 避免敏感資料與暫存檔案被提交 |
| .env.example | 環境變數範例 | 提供 API Key 設定格式 |
| README.md | 專案文件 | 說明系統功能、架構及執行方式 |

本系統不需要儲存使用者資料，因此不設置資料庫及資料層。
