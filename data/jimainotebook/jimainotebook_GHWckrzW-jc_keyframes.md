# jimainotebook_GHWckrzW-jc — 關鍵畫面索引

- 來源逐字稿：[jimainotebook_GHWckrzW-jc_FIN.srt](jimainotebook_GHWckrzW-jc_FIN.srt)
- 影片：https://www.youtube.com/watch?v=GHWckrzW-jc
- 截圖數：13

## 00:00:09

<img src="jimainotebook_GHWckrzW-jc_keyframes/jimainotebook_GHWckrzW-jc_000009.jpg" alt="jimainotebook_GHWckrzW-jc_000009.jpg" width="640">

**逐字稿片段：** Anthropic上週發CloudOpus 4.8同天, 還發了一個工程上更勁爆的東西。 Dynamic Workflows in Cloud Code 它讓Cloud Code第一次能同時跑成千上百個agent, 把過去做不到的大型任務變成可能, 最有名的例子。 幫Runtime的作者用它在11天內把整個Runtime 從 ZIG 改寫成 Rust 75 萬行 Code Test Suite 99.8% 人率 今天 12 段拆完 為什麼以前做不到新做法怎麼運作怎麼用 適合誰 Dynamic Workflows 上週發開放給 Cloud Code 所有付費方案是 Research Preview 版 最簡單的描述 它讓 Cloud 第一次能同時跑成千上百個 Agent 為什麼這是大事 因為過去的 Cloud Code 一次最多開幾個 Agent 再多就被 Context Window 卡死 Ban 作者 Jared Sumner 用它做了一件以前不敢想的事 11 天 把整個 Ban Runtime 從 Zik 翻譯成 Rust 75 萬行 Code 99.8% 的 test 人率 今天 5 大塊 拆完 Anthropic 自己把這個叫做 Agent Scaling 的新典範不是隨便升值 是要把 Agent 編排這件事從根本翻新

**話題推測：** Anthropic發表Claude Opus 4.8與Dynamic Workflows的開場介紹

---

## 00:01:19

<img src="jimainotebook_GHWckrzW-jc_keyframes/jimainotebook_GHWckrzW-jc_000119.jpg" alt="jimainotebook_GHWckrzW-jc_000119.jpg" width="640">

**逐字稿片段：** 先講最震撼的案例 Ban Runtime 的作者 Jared Sumner 怎麼用 Dynamic Workflows Ban 是一個 JavaScript Runtime 原本用自己寫 Ziggy是一個小眾系統語言 開發者少 生態也小 Jarrett想把整個Runtime翻譯成Rust 這是上百萬行的程式碼 傳統做法要做幾年 他用Dynamic Workflows 開了幾百個平行agent 每個檔案配兩個reviewer互相驗證 結果11天 從第一個Commit 跑到Merge 75萬行Rust出爐 99.8% 既有Test Suite還是綠的 這個案例本身就是這篇影片的最強廣告 對工程界來說 這個案例意義非常深 過去整個Round Time改寫這種事是真的要花年了 現在11天搞定 如果這個方法能複製軟體工程的時間尺度可能會徹底改寫

**話題推測：** 介紹Bun Runtime作者Jared Sumner的震撼案例

---

## 00:02:10

<img src="jimainotebook_GHWckrzW-jc_keyframes/jimainotebook_GHWckrzW-jc_000210.jpg" alt="jimainotebook_GHWckrzW-jc_000210.jpg" width="640">

**逐字稿片段：** 為什麼以前的Cloud Code做不到這種規模 根本原因在Context Window 以前你開幾個Subagent平行跑 每個Agent都在主對話的Context裡留下軌跡 他讀了什麼寫了什麼回了什麼摘要 三個Agent還OK 十個就開始擠五十個Context直接爆 Cloudy的注意力品質也跟得掉 進入Dumb Zone開始做蠢決定 所以雖然理論上Cloud Code支援Subagent 但實際大規模平行 從來沒人真的做出來 直到Dynamic Workflows出來 瓶頸才被打破 想象一下開會 你開三個人的會議還可以 十個人開始 要有主持人五十個人會議就垮了 Cloud Code的Context 對Agent也一樣 有存在上限

**話題推測：** 解釋過去Cloud Code受限於Context Window的原因

---

## 00:02:55

<img src="jimainotebook_GHWckrzW-jc_keyframes/jimainotebook_GHWckrzW-jc_000255.jpg" alt="jimainotebook_GHWckrzW-jc_000255.jpg" width="640">

**逐字稿片段：** Dynamic Workflows的解法的核心一句話 把編排計劃 從Cloud的Context Window 搬到真實的JavaScript script 意思是以前Cloud邊跑邊在腦袋裡 記著我下一步要叫誰做什麼 現在Cloud直接寫一份J script 把先做A再做B 再叫第C個agent跑 全部變成code runtime 直接執行這份script 中間結果純淨script變數 Cloud自己不用 等於把agent編排從記憶任務 變成執行任務 根本就不一樣的世界 一個更白話的比喻 以前Cloud像是邊解題邊在腦袋裡記步驟 現在Cloud像是先把解題步驟全部寫成Excel公式 讓Excel自己跑自己腦袋 空出來想下一題

**話題推測：** 說明Dynamic Workflows的核心解法與架構轉變

---

## 00:03:39

<img src="jimainotebook_GHWckrzW-jc_keyframes/jimainotebook_GHWckrzW-jc_000339.jpg" alt="jimainotebook_GHWckrzW-jc_000339.jpg" width="640">

**逐字稿片段：** 具體流程怎麼跑 四步驟 第一你給Cloud一個任務 譬如把這個Module 從Python翻譯成TypeScript 第二Cloud即時寫一份JavaScript Orchestration Script 計畫怎麼拆任務 要叫多少Agent 每個Agent做什麼 第三Runtime在背景 跑這份Script 按Script只是看Agents Agents之間透過Script變數傳資料 第四跑完後拿到結果 再進入下一輪驗證 注意一個重點 Script本身不能讀檔案或跑Shell 只有Agents可以 這是安全設計 這個架構還有一個好處 整個Script可以重跑 可以中途暫停 可以分析中間結果 傳統Context裡的編排是 跑一次就消失 Dynamic workflows變成可重現 可Debug 很多人會問

**話題推測：** 列出Dynamic Workflows的具體四步驟運作流程

---

## 00:04:25

<img src="jimainotebook_GHWckrzW-jc_keyframes/jimainotebook_GHWckrzW-jc_000425.jpg" alt="jimainotebook_GHWckrzW-jc_000425.jpg" width="640">

**逐字稿片段：** 這跟N8n DeFi那種Webflow工具差在哪 跟舊Cloud Code的Subagent又差在哪 三個都叫Webflow 但本質完全不同 N8n跟DeFi是你畫好流程圖 AI是流程裡的一個節點 流程上限就固定適合每天跑同一套的商業自動化 舊Cloud Code是Cloud邊跑邊決定下一步 整個編排都在Context裡 記著Show Context限制最多5到10個Agent Dynamic Workflows不一樣 Cloud不是邊跑邊想 是先寫一份這次任務專屬的JS編排腳本 Running Time拿腳本去開幾百個agent 等於N8N把LLM當工具Dynamic Workflows 把LLM當工程師會自己寫工程系統 三層差別看任務挑工具

**話題推測：** 比較n8n、舊版Cloud Code與Dynamic Workflows的差異

---

## 00:05:10

<img src="jimainotebook_GHWckrzW-jc_keyframes/jimainotebook_GHWckrzW-jc_000510.jpg" alt="jimainotebook_GHWckrzW-jc_000510.jpg" width="640">

**逐字稿片段：** Dynamic Workflows還有一個內建的對抗式驗證機制 是這套東西品質的關鍵 怎麼運作任務被Cloud拆成紙任務之後 分派出去的agents從不同角度解問題 每個agent給出自己的答案 然後另一組獨立的agent跑反駁層 專門找前面那組答案的問題 這個過程會反覆迭代 直到反駁層找不到問題 結果收斂才回給用戶 等於每個輸出都過了 內建的peer review 品質遠比單一agent的高 Ban rewrite 99.8% test 人率就是這個機制手下來的 對抗是驗證的設計靈感 其實來自game生成對抗網絡 一個network生成 另一個network反駁 互相training dynamic workflows 把同樣的概念搬到agent層 非常聰明

**話題推測：** 介紹內建的對抗式驗證機制（Peer Review）

---

## 00:05:59

<img src="jimainotebook_GHWckrzW-jc_keyframes/jimainotebook_GHWckrzW-jc_000559.jpg" alt="jimainotebook_GHWckrzW-jc_000559.jpg" width="640">

**逐字稿片段：** 規格限制要記三個數字 第一單次最多同時跑16個agent的平行 第二單次run上線 1000個agent的總量累積進來了 第三需要cloud code v2.u 150以上版本 CLI desktop vs code 三個界面都支援 為什麼設16個並行上線 因為這是Anthropic算過 品質跟成本的平衡點 再多agent 平行收益 遞減控制成本也比較容易 1000個總量是給單次大型任務的天花板 Fun Rewrite那種規模 就剛好用到接近上限 補一個小題型 16並行不代表你會用滿 實際上很多任務只需要 4到8個agent的平行就夠 Anthropic流16 是給特定大型任務用的天花板

**話題推測：** 列出規格限制的三個重要數字（平行數與總量上限）

---

## 00:06:43

<img src="jimainotebook_GHWckrzW-jc_keyframes/jimainotebook_GHWckrzW-jc_000643.jpg" alt="jimainotebook_GHWckrzW-jc_000643.jpg" width="640">

**逐字稿片段：** UltraCode是Dynamic Workflows的全自動模式 是Session Level設定 開啟之後 Cloud自動結合 Excite Reasoning Effort 加上自動觸發 workflow 它會自己判斷每個 request 該不該動用 dynamic workflows 一個 prompt 可能被拆成多個 workflow 連跑 第一個 workflow 做架構分析 第二個改 code 第三個跑驗證 你只下一個指令 Cloud 自己編排出三段工作 這是真正的全自動 agent 最接近的型態設計 給長期掛背景跑大任務用的 Ultra code 模式建議晚上開背景跑 隔天回來看結果 它真的可能跑幾小時燒很多錢 但結果也通常很驚人 適合解大問題不適合急著要答案

**話題推測：** 介紹Ultra Code全自動模式與Session設定

---

## 00:07:28

<img src="jimainotebook_GHWckrzW-jc_keyframes/jimainotebook_GHWckrzW-jc_000728.jpg" alt="jimainotebook_GHWckrzW-jc_000728.jpg" width="640">

**逐字稿片段：** 成本是Dynamic Workflow最大的隱藏負擔 Anthropic沒給固定費率 因為費用取決於任務大小Agent數量 跟用什麼模型 一個關鍵數字500個Agent跑在Opus 4.8上 可能讓你的總帳單比一般Cloud Code Session 放大一個數量級也就是10倍以上 每個Agent都有自己的Context跟Token計費 加起來很可怕 Anthropic自己也建議 先從小範圍任務 試其感受成本曲線 再考慮大規模任務 不是每個任務都該用 選對任務才划算 對企業預算規劃很重要 開放Dynamic Workflows 不代表員工可以無限用 要設計用量配合跟審批流程 不然月底會看到天文數字賬單

**話題推測：** 探討Dynamic Workflows最大的隱藏負擔與成本問題

---

## 00:08:13

<img src="jimainotebook_GHWckrzW-jc_keyframes/jimainotebook_GHWckrzW-jc_000813.jpg" alt="jimainotebook_GHWckrzW-jc_000813.jpg" width="640">

**逐字稿片段：** 可得性怎麼分 四個方案處理不同 第一Max跟Team Plan預設就開 不用做任何設定 直接可用 第二Enterprise Plan預設關 需要管理員到後臺啟用 給企業內控保留彈性 第三 Pro Plan 需要用戶自己手動開 進 Slash Config 找 Dynamic Workflows 區塊打開 第四免費方案沒有需要升級 三個介面都支援終端機 CLI Desktop App VS Code 插件 版本要 Cloud Code V2.1.154 以上 舊版要先 Upgrade 一個給個人用戶的建議 如果你訂 Pro 想試 Dynamic Workflows 先升一個月到 Max 試看看感受過之後再決定要不要長期升級 Max跟Pro月費差距其實不大

**話題推測：** 說明不同方案（Max、Team、Enterprise、Pro）的可得性與設定方式

---

## 00:08:56

<img src="jimainotebook_GHWckrzW-jc_keyframes/jimainotebook_GHWckrzW-jc_000856.jpg" alt="jimainotebook_GHWckrzW-jc_000856.jpg" width="640">

**逐字稿片段：** 對你的意義分三類用途思考 第一,適合用Dynamic Workflows的大型reflector 跨語言翻譯整個Codebase改造 長時間背景跑的研究任務 像Bind Rewrite那種規模 第二,不適合用的 寫一個小function,改一個bug 查一個API文件 這些用一般Cloud Code就好 開Dynamic Workflows賬單會貴十倍 第三值得試的 你有想做但沒時間做的巨型Total 譬如把Monolith拆成Microservices 現在可以丟給Dynamic Workflows跑 過幾天回來看結果 還有一個分類維度 適不適合用 看任務時間是否大於30分鐘 短於30分鐘用 一般Cloud Code長於30分鐘才考慮 Dynamic Workflows

**話題推測：** 提供用戶如何思考適用情境的三類用途建議

---

## 00:09:41

<img src="jimainotebook_GHWckrzW-jc_keyframes/jimainotebook_GHWckrzW-jc_000941.jpg" alt="jimainotebook_GHWckrzW-jc_000941.jpg" width="640">

**逐字稿片段：** 規則很清楚 幫你整理今天的五個重點 第一Dynamic Workflows是Cloud Code的 第一次能同時跑成千上百個Agent 第二核心觀念是把編排搬出context 搬進真實JS腳本瓶頸消失 第三內建對抗式驗證agents互相反駁直到結果收斂 品質有保障 第四規格16個併行1000個總上限 需要VR.1.154啦 第五成本很高500agent可能失敗帳單 適合大型任務 不適合日常瑣事 搬Rewrite11天75萬行 Rust是當前最強展示案例 最後一個觀察 這套東西雖然強 但它真正改變的是 軟體開發的時間尺度 三個月的工作可能變成三天 三年的可能變成三週 整個工程界的節奏會被重新定義 Dynamic Workflows 不只是Code to Code的功能更新 是Agent的編排概念的根本進化 把計劃從LAM腦袋裡 搬到真實外部代碼 這件事解決了Agent的規模化的最大瓶頸 Ban Rewrite 證明這玩意能撐得住 整個Round Time改寫這種等級的任務 但它不便宜 500 Agents 一單可能放大10倍帳單 不適合每個任務都拿來用 建議從小規模試起 感受過後再考慮大型任務 今晚去Cloud Code C-Ultra Code 體驗一下一個Prompt 拆成多個Webflow自動跑的感覺 下次見

**話題推測：** 總結今日影片的五個核心重點

---
