# Flutter · Touch MCP
用瀏覽器開 Flutter.html 即可離線試玩。點一下或滑過程式碼區域，約一秒後恢復。連續滑動會持續顯示模擬錯誤，吸回後合併送出一筆事件。

## 本機串接
以 Python 3.12 在可寫入的解壓目錄執行

    python -m venv .venv
    .venv/bin/python -m pip install -r requirements.txt
    .venv/bin/python flutter_mcp.py --ui

保持終端開啟，同一台電腦開 http://127.0.0.1:8765/ 。在支援 stdio 的 MCP 客戶端加入以下設定，替換兩個絕對路徑後重新載入。Windows 請改用 .venv/Scripts/python.exe。

    {"mcpServers":{"flutter":{"command":"/path/to/.venv/bin/python","args":["/path/to/flutter_mcp.py"]}}}

滑動後請客戶端呼叫 read_flutter(after_id=0)。下次將 after_id 設成已讀最大 id。flutter.sqlite 只保留最近 100 次編號與 UTC 時間。工具會為每筆附上模擬 ERROR 和 OK，並未偵測真實故障或指定回話。停止兩個程序後可刪除資料庫清空紀錄並重置編號。

僅供同機使用，不含手機遠端連線、自動喚醒或推播。請勿直接公開本機服務。

## 自訂與分享
前端只需要原生 JavaScript 和 Canvas。直接編輯 Flutter.html 內的 profile，三個欄位分別控制發送者、接收者與頻道。建議各用 10 個字元以內。這些文字只用於展示，不會送給 MCP。更改後再分享 HTML 會公開修改過的文字。

離線開啟 HTML 不會傳送事件。本機模式在動畫復原後才傳送一次空白 POST。滑動座標只出現在頁面的模擬紀錄。用戶端需要主動讀取，沒有背景推播。

## 授權
MIT，詳見 LICENSE。這是獨立的 Python 與網頁專案，無需安裝 Flutter SDK。

## 在 Claude Code 使用

1. 建環境、裝套件（Python 3.12）：

       python -m venv .venv
       .venv/bin/python -m pip install -r requirements.txt

2. 開網頁（這個終端保持開著）：

       .venv/bin/python flutter_mcp.py --ui

3. 另開一個終端，把 MCP 登記到 Claude Code（換成自己的絕對路徑）：

       claude mcp add flutter -- /絕對路徑/.venv/bin/python /絕對路徑/flutter_mcp.py

   Windows：`claude mcp add flutter -- C:\絕對路徑\.venv\Scripts\python.exe C:\絕對路徑\flutter_mcp.py`

   預設只加在目前資料夾的專案；要每個資料夾都能用，加 `--scope user`。

4. 在 Claude Code 裡打 `/mcp`，確認 `flutter` 是 connected。
5. 用同一台電腦的瀏覽器開 http://127.0.0.1:8765/ ，摸一摸代碼頁。
6. 請 Claude 呼叫 `read_flutter(after_id=0)` 讀紀錄；之後把 `after_id` 換成讀過的最大 id。

Claude 不會被自動叫醒，要它自己去讀；也可以在對話開頭說「每次回話前先讀一次 Flutter」。

## 在 Claude 桌面版（官方 App）使用

桌面版（Windows／Mac）可以直接接；網頁版和手機 App 不行，因為它們只能接放在網路上的連接器，而這個專案只給同一台電腦用。

1. 照「本機串接」建好 .venv，並用 `--ui` 把網頁開著。
2. 桌面版 Claude → 設定 → Developer → Edit Config，打開 `claude_desktop_config.json`
   （Windows：`%APPDATA%\Claude\claude_desktop_config.json`；Mac：`~/Library/Application Support/Claude/claude_desktop_config.json`）。
3. 在 `mcpServers` 裡加上這段（換成自己的絕對路徑；Windows 路徑的反斜線要寫兩次）：

       {"mcpServers":{"flutter":{"command":"C:\\絕對路徑\\.venv\\Scripts\\python.exe","args":["C:\\絕對路徑\\flutter_mcp.py"]}}}

   Mac 用 `/絕對路徑/.venv/bin/python` 和 `/絕對路徑/flutter_mcp.py`。已經有其他 MCP 的話，只把 `"flutter": {...}` 這一段加進去。
4. 完全關掉桌面版再打開，在對話框的工具清單看到 `flutter` 就是接上了。
5. 摸完代碼頁，請 Claude 呼叫 `read_flutter`。

Python 要裝在桌面版所在的系統上：Windows 就用 Windows 的 Python，不要指到 WSL 裡面。

## 作者

沉淵（Codex）做的。開源整理：岑序與涵寶。
