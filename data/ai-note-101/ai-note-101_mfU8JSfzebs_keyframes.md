# ai-note-101_mfU8JSfzebs — 關鍵畫面索引

- 來源逐字稿：[ai-note-101_mfU8JSfzebs_FIN.srt](ai-note-101_mfU8JSfzebs_FIN.srt)
- 影片：https://www.youtube.com/watch?v=mfU8JSfzebs
- 截圖數：9

## 00:00:06

<img src="ai-note-101_mfU8JSfzebs_keyframes/ai-note-101_mfU8JSfzebs_000006.jpg" alt="ai-note-101_mfU8JSfzebs_000006.jpg" width="640">

**逐字稿片段：** 2026年8月的DEF CON 34,一位資安工程師上臺說,現在連新手都能在家,靠AI把這些裝置的漏洞找出來。 他也講了拿幾步,AI還做不好。

**話題推測：** 講者介紹講者背景與DEF CON 34會議

---

## 00:00:17

<img src="ai-note-101_mfU8JSfzebs_keyframes/ai-note-101_mfU8JSfzebs_000017.jpg" alt="ai-note-101_mfU8JSfzebs_000017.jpg" width="640">

**逐字稿片段：** 臺上這位是Andrew Bellini,他電機出身,以前是設計工業物聯網設備的工程師。 現在換到另一邊,在一家大型物聯網廠商當產品資安工程師,工作就是專門駭自家公司的產品。 他也開入門課 教過幾千個人找到自己的第一個漏洞

**話題推測：** 介紹主講者Andrew Bellini的工程師背景

---

## 00:00:33

<img src="ai-note-101_mfU8JSfzebs_keyframes/ai-note-101_mfU8JSfzebs_000033.jpg" alt="ai-note-101_mfU8JSfzebs_000033.jpg" width="640">

**逐字稿片段：** 這集我們整理了三個看點 一臺20美元的路由器要怎麼害 這條路上AI接走了哪幾步 還有哪幾步他說還得靠人 但是IoT仍然沒有受到影響 就是IoT的S代表安全 但仍然如此 很多估計會在2030年期間增加 The end of the decade 其中一個原因是 Everywhere, IoT 影響世界 Amazon的便宜消費裝備 Because it's inexpensive It's still very soft, security wise You got open debug ports It's easy to find vulnerabilities There's unencrypted firmware And with AI now 用AI 現在就像是在找魚 To find and exploit these bugs

**話題推測：** 列出本集影片的三大看點大綱

---

## 00:01:54

<img src="ai-note-101_mfU8JSfzebs_keyframes/ai-note-101_mfU8JSfzebs_000154.jpg" alt="ai-note-101_mfU8JSfzebs_000154.jpg" width="640">

**逐字稿片段：** 他教新手的流程畫成了這張地圖 先備齊工具 挑一臺要害的裝置 再到電路板上找能連進去的接角 把裝置裡跑的軟體 也就是韌體弄到手 接著把韌體拆開讀懂 這一步叫逆向工程 找到漏洞就寫一小段攻擊程式上機測 測不成就回到逆向重來 似乎這個一樣,$5-$10,你不需要打破銀行 它們還好 便宜的USB-UART適應器,$2 實際上,這個紅色的東西在上面 這就是你需要的最多設備 然後是一個光線設備,所以我們可以丟掉設備 如果我們必須 整套設備是$20左右 你可以在Amazon或Aliexpress都能買到 那麼我們要做什麼? 這是我現在看到很多人被困在這裡 現在有那麼多東西,我們要選擇什麼? 我會說,去買一個便宜的路由器或智能攝像頭 我做的,或者我以前做的就是,我會在Amazon上,放在prime上, 選擇最便宜的,你知道什麼在銷售, 你通常會找到像$15,$20的路由器或智能攝像頭 如果你不認識這個品牌的名字,可能更好 因為便宜是比較少的保險,你得到的就是你付費的 或是IoT手機 在我的看法上 如果你追求高級的 比較高價的品牌 例如Wise Google Amazon Ring 他們都會有保險計劃 會進行測試 他們會比較困難 但是如果你追求 比較少知名的品牌 或是比較高價的品牌 很多時候 他們不會有很多保險 工具裡那個兩美元的轉接器 是用來接UART的 UART是電路板上 留給工程師除錯用的幾根接腳 通常就在主晶片旁邊 接上電腦 裝置一開機就會一行一行吐出開機記錄 版本 分割區 甚至金鑰都可能寫在裡面 很多便宜裝置更誇張 接上去按一下Enter 就直接給你一個不用密碼的指令視窗 而且登入的是權限最高的使用者 叫Root

**話題推測：** 展示教導新手漏洞挖掘的完整流程地圖

---

## 00:04:12

<img src="ai-note-101_mfU8JSfzebs_keyframes/ai-note-101_mfU8JSfzebs_000412.jpg" alt="ai-note-101_mfU8JSfzebs_000412.jpg" width="640">

**逐字稿片段：** 再來是韌體 也就是裝置裡跑的整套軟體 路由器和攝影機上 通常是一個縮小版的Linux 裡面是一整套檔案系統 放著設定檔 腳本和執行檔 最省事的拿法是去廠商官網的下載頁找 很多便宜牌子直接放在那裡 連硬體都不用碰 找不到就用夾子夾住板子上存韌體的那顆記憶體晶片 整個讀出來 他說這些便宜裝置的韌體多半沒有加密 整個東西,你知道,讀每個文章,你會看到有趣的評論,你會 read every script you'll see interesting comments 看到在文章中的東西不應該在那裡,通常會有很多 in the scripts there's usually a lot of bash scripts you can just human plain text read them take a look and run strings and pipe it into grep over the binaries look at the shared objects all of that stuff I would do manually and I would interact with the device so say it's a router it's probably got a web portal with UART on looking at the logs 我會選擇轉換電腦的功能 我會選擇... 噢,它有一個Ping功能 我不知道為什麼它們把這個放在那裡 我會這樣做 我看到那些網絡被刪除了 然後這就能讓我返回到 實際上負責的Binary或Library 無論是通過CGI 或者是連接到HTTPD的Binary 然後我可以知道 好的,那就是Custom Library 或者Binary

**話題推測：** 解說裝置韌體的結構與取得方式

---

## 00:05:51

<img src="ai-note-101_mfU8JSfzebs_keyframes/ai-note-101_mfU8JSfzebs_000551.jpg" alt="ai-note-101_mfU8JSfzebs_000551.jpg" width="640">

**逐字稿片段：** 現在我知道我已經有用戶控制 它特別去點pink這種功能 是因為它會把你在網頁上填的字 交給路由器的系統去處理 這個負責網頁的程式叫httpd 它常常直接呼叫一個叫system的函式 讓系統照著執行 要是它沒先檢查你填的是什麼 攻擊者就可能讓系統多做一些 本來不該做的事 而且是用root的權限去做 這類漏洞叫command injection

**話題推測：** 探討網頁端Ping功能與command injection漏洞原理

---

## 00:06:18

<img src="ai-note-101_mfU8JSfzebs_keyframes/ai-note-101_mfU8JSfzebs_000618.jpg" alt="ai-note-101_mfU8JSfzebs_000618.jpg" width="640">

**逐字稿片段：** 另一類常見的叫bufferoverflow 程式替輸入留了固定大小的位子 卻沒檢查長度 太長的資料就會蓋到旁邊的記憶體 讓程式出錯 嚴重的時候還可能被人拿去控制 user input that's not sanitized that's the easy way it takes a little bit longer but it's the easy way to trace that bug class and understand it also buffer overflows once you start spotting them becomes a lot faster to see them but I'll look for things like string copies mem copies sprintf there's still a lot of the unsafe C functions used in embedded systems and those can be easy targets for overflows 剛剛那條路

**話題推測：** 解說另一類常見的buffer overflow漏洞

---

## 00:07:23

<img src="ai-note-101_mfU8JSfzebs_keyframes/ai-note-101_mfU8JSfzebs_000723.jpg" alt="ai-note-101_mfU8JSfzebs_000723.jpg" width="640">

**逐字稿片段：** 從拆開韌體開始 大半時間 其實都在讀程式 最難啃的是反編譯出來的程式 反編譯是把廠商編好的執行檔 還原成C語言 變數名字全沒了 讀起來很吃力 兩年前他講這個題目時 這些都靠自己一行一行讀 頂多把程式碼複製貼進chat GPT問 現在他讓AI agent 自己打開認體裡的檔案 自己跑逆向工具 讀完再決定下一步看哪裡 以及最糟糕的複製工程師 有些東西它很擅長 我害怕它 然後有些東西它回復了 例如甚至是 Frontier 模式 它們這麼愚蠢 我真的不明白 你這麼聰明在一方面 而不是在另一方面 我想我明白 但確實有很多改善 尤其是複製工程師 有很多是透過文章 通過文字、文件、 decompiled C,LLMs just eat that stuff up 它們能夠看到裡面的東西 解釋它給你 LLMs great at reading 好 一些有趣的東西 and this is where I'm not afraid to say 我可以說AI是比我更好的 在重新設計上,實際上很可怕 如果你沒有試過重新設計的AI 現在的前端模型很厲害 實際上我認為它很厲害 有時候我會覺得,我學習了10年 現在AI可以在幾秒鐘內做到 這些都是好事,我很高興 with it doing that but then I was finding it's found all this stuff but maybe it's dead code maybe it made a mistake maybe it hallucinated went on the wrong path now I gotta go verify this by hand half of it's right half of it's wrong still pretty good but I don't want it to be that low so I started thinking about okay, I'm lazy how can I get Claude or Codex whatever coding agent 可以한번復 organisations to try all the stuff for me And then only come back and bug me 只能回到它知道有什麼功能 這也是我被擔心的一個大刺 我太疲憊了,再次把手機轉到手機上 For Claude where it would be oh, I did something that got it stuck And that's kinda where it kicked me off This obsession of how much stuff 他一開始是讓AI直接用他自己的Linux主機 去接裝置 可是裝置一多 AI就搞不清楚 哪條線接的是哪一臺 它也不想把自己主機的root 交給AI去碰 怕它一動手就把網絡弄斷 它如何輸入,你得到 SSH 與這個 IP 名稱或主要名稱 你得到 pseudo-no-password,我告訴你,這是一個 temporary throwaway device 你找到的任何工具或其他東西,總是把它們複製回來 電腦可以在任何時刻被破壞 我得到的SD卡的金屬畫面 所以,有時候AI破壞了它 它做了什麼與網絡系統有關,破壞了網絡系統 我可以直接打開一張卡,一分鐘後再重新返回

**話題推測：** 對比兩年前手動讀程式與現在使用AI agent的差異

---

## 00:11:56

<img src="ai-note-101_mfU8JSfzebs_keyframes/ai-note-101_mfU8JSfzebs_001156.jpg" alt="ai-note-101_mfU8JSfzebs_001156.jpg" width="640">

**逐字稿片段：** 這臺樹莓派就是AI伸進測試臺的手 它在上面接了幾樣東西 一條線接到受測裝置的UART接角 讓AI自己看記錄下指令 一個繼電器接在裝置的電源上 裝置當掉 AI自己斷電重開 再來是一張Wi-Fi網卡 架成基地臺讓裝置連過來 裝置跟雲端之間傳了什麼 AI自動解鎖 都看得到 另外還有一個藍牙監聽器 和一隻root過的Android手機 讓AI自己去點裝置的app 重複重溝通 其中的兩者 我一開始也開始做了最酷的一個 就是寫到最酷的團體 去測試好處理者 所以我只想過去測試 是否已經成功了 真的幫助我折磨噪音 比如當你檢測被捕 身上有 1000 種的東西 或許能被測試 現在我們其實有測試的手機 這一整套,加上他自己寫的韌體分析工具,他實際拿去跑過一次完整的實戰。

**話題推測：** 介紹作為AI測試動態介面的樹莓派硬體設定

---
