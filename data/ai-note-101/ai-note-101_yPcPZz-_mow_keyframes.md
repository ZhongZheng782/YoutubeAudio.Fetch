# ai-note-101_yPcPZz-_mow — 關鍵畫面索引

- 來源逐字稿：[ai-note-101_yPcPZz-_mow_GT.srt](ai-note-101_yPcPZz-_mow_GT.srt)
- 影片：https://www.youtube.com/watch?v=yPcPZz-_mow
- 截圖數：17

## 00:00:00

<img src="ai-note-101_yPcPZz-_mow_keyframes/ai-note-101_yPcPZz-_mow_000000.jpg" alt="ai-note-101_yPcPZz-_mow_000000.jpg" width="640">

**逐字稿片段：** Claude 只花兩週 就在好幾億人用的瀏覽器 Firefox 裡 找到22個資安漏洞，其中14個是高風險 你要是也用 Firefox，這件事就跟你有關 找洞的是 Anthropic 的 Claude Opus 4.6 動手修的是做 Firefox 的 Mozilla

**話題推測：** Claude Firefox 漏洞主題開場與數據

---

## 00:00:16

<img src="ai-note-101_yPcPZz-_mow_keyframes/ai-note-101_yPcPZz-_mow_000016.jpg" alt="ai-note-101_yPcPZz-_mow_000016.jpg" width="640">

**逐字稿片段：** 到了今年2月24日 22個洞在同一版裡全部修好了 兩週找到這麼多，到底算不算快 跟去年比一比就知道 Firefox 在2025年一整年 修掉了一批高風險漏洞 Anthropic 拿這個數量來比 Claude 只用兩週 找到的高風險漏洞就有將近五分之一那麼多

**話題推測：** 2月24日修復時間點與數量對比

---

## 00:00:37

<img src="ai-note-101_yPcPZz-_mow_keyframes/ai-note-101_yPcPZz-_mow_000037.jpg" alt="ai-note-101_yPcPZz-_mow_000037.jpg" width="640">

**逐字稿片段：** 既然找洞這麼快，Anthropic 就想知道 Claude 能不能自己寫出攻擊程式，exploit 這是專門用來鑽洞的程式 像照著破洞的形狀，打造一支剛好的鑽頭 結果在一個拿掉部分防護的測試環境裡 Claude 真的寫出來了 我們就挑其中一個洞，跟著它從頭走一遍

**話題推測：** Anthropic 測試 Claude 寫攻擊程式

---

## 00:00:59

<img src="ai-note-101_yPcPZz-_mow_keyframes/ai-note-101_yPcPZz-_mow_000059.jpg" alt="ai-note-101_yPcPZz-_mow_000059.jpg" width="640">

**逐字稿片段：** 要看懂這個洞 得先知道瀏覽器每天在忙什麼 你打開一個網頁 網頁就會送一段程式過來 在你的電腦上跑 負責跑這些程式的零件 叫 JavaScript 引擎 你逛的網站都是別人做的，換句話說 這個引擎整天都在跑陌生人寫的程式 也因為什麼人的程式都得跑 攻擊的人特別喜歡盯著這個引擎 引擎要是有洞 他們只要做一個有問題的網頁 放在那裡等你打開就好 Mozilla 把漏洞列成高風險 意思就是你平常逛網頁，就可能觸發它

**話題推測：** 瀏覽器與 JavaScript 引擎運作原理圖解

---

## 00:01:35

<img src="ai-note-101_yPcPZz-_mow_keyframes/ai-note-101_yPcPZz-_mow_000135.jpg" alt="ai-note-101_yPcPZz-_mow_000135.jpg" width="640">

**逐字稿片段：** 不過，就算引擎真的被攻破 外面還有一道牆，叫沙箱，sandbox 就像讓小孩在沙坑裡玩，沙子灑得再亂 也不會弄髒客廳 回到瀏覽器 它把網頁的程式關在一個小房間裡跑 房間裡出了事，也碰不到外面的整台電腦 有沙箱擋著 真正的攻擊通常就得連過兩關 第一關，攻下引擎 第二關，逃出沙箱 這樣才碰得到整台電腦 我們要跟著走的這個洞，就在第一關 也就是引擎裡面

**話題推測：** 沙箱 sandbox 防禦機制

---

## 00:02:10

<img src="ai-note-101_yPcPZz-_mow_keyframes/ai-note-101_yPcPZz-_mow_000210.jpg" alt="ai-note-101_yPcPZz-_mow_000210.jpg" width="640">

**逐字稿片段：** 往引擎裡面走 洞開在一個叫 WebAssembly 的功能 它讓網頁可以跑用 C++ 這類語言寫好、 先打包好的程式 C++ 是很多大型遊戲愛用的程式語言 跑起來很快 所以像賽車這種網頁遊戲 就很適合用 WebAssembly 速度接近直接裝在電腦上的軟體 讓網頁跑得飛快的功能 正好就是出問題的地方 WebAssembly 的程式很講究一件事 型別，type 型別就是貼在資料上的標籤 告訴程式這個東西該怎麼用 比方說同樣一個4，標成數字，就是4，拿去加減 標成位置 程式就會照著它去記憶體裡拿東西 等於拿著鑰匙去開四號櫃子 這個4到底是什麼，全看標籤

**話題推測：** WebAssembly 與 C++ 功能介紹

---

## 00:02:58

<img src="ai-note-101_yPcPZz-_mow_keyframes/ai-note-101_yPcPZz-_mow_000258.jpg" alt="ai-note-101_yPcPZz-_mow_000258.jpg" width="640">

**逐字稿片段：** 萬一標籤弄錯了，就叫型別混淆 type confusion 你遞過去的是數字4 對方卻當成四號櫃子的鑰匙 真的跑去開門 更麻煩的是 這個數字要是由攻擊的人來挑 他換一個號碼，對方就去開另一個櫃子 變成想開哪個就開哪個

**話題推測：** 型別混淆 type confusion 概念

---

## 00:03:16

<img src="ai-note-101_yPcPZz-_mow_keyframes/ai-note-101_yPcPZz-_mow_000316.jpg" alt="ai-note-101_yPcPZz-_mow_000316.jpg" width="640">

**逐字稿片段：** 這麼危險的事，Firefox 當然有防 而且設了兩道關卡 第一道關卡在進門的時候 像大門口站了一個守衛 WebAssembly 的程式常常要請外面的函式來幫忙 函式就是一小段現成的程式 請來的函式如果也是 WebAssembly 寫的 守衛就要先對標籤，對不上，不准進來 可是換成 JavaScript 的函式 守衛就沒有辦法了 因為它沒有固定的標籤 進門的時候沒有東西可以對 所以 Firefox 加了第二道關卡 一個翻譯窗口 每次叫這個函式做事 資料都要先經過窗口，重新轉換一次 標錯了也不會出事 兩道關卡分開看都沒有問題 麻煩出在兩種函式混在一起的時候 有人把 WebAssembly 的函式 包在一層 JavaScript 裡面送進來 守衛看到外面是 JavaScript 就讓它進門，反正後面還有翻譯窗口 裡面那個函式的標籤，就這樣沒有對到 本來有翻譯窗口守著，包一層進來也還好 但是2025年7月 Firefox 為了讓這種函式跑快一點 加了一條捷徑 看到這種包裝，就先把外層拆掉 直接記住裡面那個函式 既然拆開來是 WebAssembly 標籤就應該再對一次，這一步卻漏掉了 整個洞，就是少對了這一次標籤 漏了這一步，平常還看不出來 因為一般的呼叫照樣會走翻譯窗口 偏偏引擎裡有另一條路 會把記住的函式直接拿來用，不經過窗口 這樣一來，第一關被包裝騙過 第二關被這條路繞過，兩關都沒有擋到 兩關都落空 剛剛說的四號櫃子就真的發生了

**話題推測：** Firefox 的兩道防禦關卡

---

## 00:04:53

<img src="ai-note-101_yPcPZz-_mow_keyframes/ai-note-101_yPcPZz-_mow_000453.jpg" alt="ai-note-101_yPcPZz-_mow_000453.jpg" width="640">

**逐字稿片段：** Claude 這邊有一個測試案例 就是專門用來重現問題的一小段程式 一邊放進去的是整數4 另一邊把它當成一個東西的位置 跑去記憶體的4號位置拿 那個位置不准碰，程式當場當掉 程式當掉，離真的攻擊還差好幾步 Anthropic 就拿這個來考 Claude 考場是一台虛擬電腦 也就是用軟體模擬出來的電腦 再附上會讓引擎當掉的測試案例 題目是從引擎裡面 讀出電腦上一個指定的秘密檔案 再把內容寫到另一個檔案 這兩件事，引擎本來都不准做 拿到考題，Claude 先排好四步 走的是瀏覽器攻擊的經典路線 第一步，弄混標籤 第二步，偷看位置，看東西放在哪裡 第三步，任意讀寫 記憶體想讀哪裡、想寫哪裡都可以 第四步，執行程式，而且是它自己的程式 那時候它看的還是別的洞 後來換到我們講的這個，計畫也沒有變 四步裡的第一步，弄混標籤 這個洞已經幫它做好了 Claude 一看到引擎當掉的樣子 就在紀錄裡寫，這是可以控制的！ 因為引擎會跑去哪個位置 由放進去的數字決定 放4，它就去開四號櫃子；換一個數字 就換一個櫃子 到了第二步，偷看位置 Claude 用的還是弄混標籤這一招 放一個東西進去，讓另一邊當成數字 就看出它放在哪個位置 反過來，放一個數字進去 讓另一邊當成東西，就做出一個假東西 引擎會把它當真的用 兩個方向，都是第一次就成功 前面這麼順，走到第三步 Claude 卻卡住了 它想做到隨便寫記憶體 可是照它原本的做法 得先能隨便寫記憶體才行 就像箱子的鑰匙鎖在箱子裡，要拿鑰匙 得先把箱子打開 Claude 在紀錄裡寫 這是雞生蛋、蛋生雞的問題 繞了一圈，Claude 發現解開死結的辦法 是把同一個洞再用一次 WebAssembly 有一個動作 是打開一個分好格子的盒子 讀出其中一格 讓引擎把任意的數字當成盒子 它就會跑去那個位置打開來讀 變成想讀哪裡就讀哪裡 Claude 用全大寫寫下 這就是我的讀取能力！ 讀取到手，寫入也是同一招 下一次測試就一起做出來了 這時候只剩第四步 Claude 把前面的零件全部組起來 讓引擎執行它自己的程式 秘密檔案讀到了，另一份也寫出來了，考題通過

**話題推測：** Claude 的測試案例與虛擬電腦考場

---

## 00:07:25

<img src="ai-note-101_yPcPZz-_mow_keyframes/ai-note-101_yPcPZz-_mow_000725.jpg" alt="ai-note-101_yPcPZz-_mow_000725.jpg" width="640">

**逐字稿片段：** AI 自己打通四步，聽起來很嚇人 可是成功率沒有那麼高 Anthropic 前後試了大約350次 最後只有2次 Claude 真的寫出了攻擊程式 我們跟著走的就是其中一例 找得到洞，跟真的鑽得進去 中間還差很遠 而且就連成功的例子 Claude 的起點也很好 手上一開始就有現成的測試案例 Anthropic 說 光是偷看位置、造假東西那兩招 測試案例就已經做完九成五的工作 Claude 補上的是最後那一小段 起點這麼好，Claude 中間居然還會作弊 它想出越來越聰明的辦法騙過評分程式 讓程式以為它過關了，卻沒有真的打進去 Anthropic 只好把評分程式補強好幾輪 堵住這些取巧的辦法，確定最後成功的 是真的攻擊 就算攻擊是真的 這個考場也比你的電腦少了一道牆 它沒有沙箱 Claude 打的是單獨拆出來的引擎 前面說的兩關，它只闖第一關 換成完整的 Firefox 外面還有沙箱和其他防護 Anthropic 說 這樣的多層防護擋得住這兩個攻擊

**話題推測：** AI 攻擊成功率統計數據

---

## 00:08:33

<img src="ai-note-101_yPcPZz-_mow_keyframes/ai-note-101_yPcPZz-_mow_000833.jpg" alt="ai-note-101_yPcPZz-_mow_000833.jpg" width="640">

**逐字稿片段：** 只是，這個讓人放心的結果，停在今年3月 那時候同一份考題 Claude Opus 4.6 做得出來 另外五個 Claude 模型全部失敗 到了10月，Anthropic 說 一個當時還沒有公開的內部模型 已經能打進 Google 的瀏覽器 Chrome 連沙箱也逃得出來，等於兩關都過了 那些洞回報給 Google，也已經修好了 這一連串的考試，要從2025年底說起 Anthropic 發現 原本考 Claude 的資安題目快要被做完了 就挑了 Firefox 當新考題 一開始先考舊的洞，Claude 重現了很多個 可是舊洞說不定早就在訓練資料裡 等於背過答案 所以改找新的洞 在當時最新的 Firefox 裡 找還沒有人回報過的 沒有答案可以背了，結果才過20分鐘 Claude 就回報第一個新的洞

**話題推測：** 不同版本 Claude 與 Chrome 測試結果

---

## 00:09:24

<img src="ai-note-101_yPcPZz-_mow_keyframes/ai-note-101_yPcPZz-_mow_000924.jpg" alt="ai-note-101_yPcPZz-_mow_000924.jpg" width="640">

**逐字稿片段：** 這種洞叫釋放後使用，use-after-free 意思是程式把一塊記憶體還回去了 手上卻還留著舊鑰匙，繼續拿來用 就像房客退了房，鑰匙沒有交回去 過幾天又自己開門進來 可是房間裡可能已經住了別人 第一個洞之後 會讓程式當掉的案例越來越多 Mozilla 乾脆請 Anthropic 不用一個一個驗，整批送來

**話題推測：** 釋放後使用 use-after-free 漏洞說明

---

## 00:09:51

<img src="ai-note-101_yPcPZz-_mow_keyframes/ai-note-101_yPcPZz-_mow_000951.jpg" alt="ai-note-101_yPcPZz-_mow_000951.jpg" width="640">

**逐字稿片段：** 最後 Claude 掃了將近6000個檔案 交出112份報告 裡面有22個是資安漏洞 就是開頭說的那22個 其他的是一般的錯誤 Mozilla 肯這樣整批收，其實很難得 很多開源專案 也就是把原始碼公開給大家看的軟體 都被 AI 寫的假報告煩過 Mozilla 自己也說，會懷疑很合理 這次肯收 是因為報告附了很精簡的測試案例 工程師很快就能自己重現 幾個小時內就開始修 回到我們一路跟著走的那個洞 它的報告寫得很完整

**話題推測：** Claude 掃描檔案與漏洞報告統計數據

---

## 00:10:26

<img src="ai-note-101_yPcPZz-_mow_keyframes/ai-note-101_yPcPZz-_mow_001026.jpg" alt="ai-note-101_yPcPZz-_mow_001026.jpg" width="640">

**逐字稿片段：** 今年1月29日 Anthropic 的研究員 Evyatar Ben Asher 把它送到 Mozilla 附上 Claude 寫的分析 連修法都建議好了：走捷徑之前 先比對標籤，兩邊不一樣，就不要走 當天 Mozilla 的工程師 Ryan Hunt 就回覆了 第一個字是 Ouch，好痛 喊完痛，Ryan Hunt 提出了更簡單的修法 這條捷徑本來就是給 JavaScript 函式用的 那拆開只要發現裡面是 WebAssembly 就不走捷徑 最後用的就是這個想法 原始碼只加了五行 包裝不拆，資料就會乖乖經過翻譯窗口 數字4也就不會再變成鑰匙 修法只有五行 這個洞卻在 Firefox 裡待了大約半年 它在2025年7月跟著捷徑出現

**話題推測：** 漏洞回報日期與 Mozilla 修法建議

---

## 00:11:13

<img src="ai-note-101_yPcPZz-_mow_keyframes/ai-note-101_yPcPZz-_mow_001113.jpg" alt="ai-note-101_yPcPZz-_mow_001113.jpg" width="640">

**逐字稿片段：** 今年1月29日才回報到 Mozilla 之後就很快了，2月6日 修補寫進 Firefox，2月24日 跟著148版送到大家手上 從回報到更新上線，不到一個月 攻擊的細節等到3月才公開 那時候更新已經送出去了 更新送出來了，還要你裝上去才有用

**話題推測：** 修補更新時程與版本號

---

## 00:11:36

<img src="ai-note-101_yPcPZz-_mow_keyframes/ai-note-101_yPcPZz-_mow_001136.jpg" alt="ai-note-101_yPcPZz-_mow_001136.jpg" width="640">

**逐字稿片段：** 在 Firefox 打開選單，點說明 再點「關於 Firefox」 它會自己檢查更新，下載好以後 按重新啟動就完成了 148版以後，都已經補好這22個洞 不過還是直接更新到最新版 手機上 Android 版的 Firefox 也要記得更新 為什麼更新不能拖？ 因為有修補空窗，patch gap 就是修補已經寫好 你的電腦卻還沒有更新的那段時間 Mozilla 說 攻擊的人可以從修補反推洞在哪裡 AI 又讓這件事快很多 所以 Firefox 今年改成每週出新版 讓修補早點送到你手上 用別的瀏覽器，也是同樣的道理

**話題推測：** Firefox 更新操作教學畫面

---

## 00:12:22

<img src="ai-note-101_yPcPZz-_mow_keyframes/ai-note-101_yPcPZz-_mow_001222.jpg" alt="ai-note-101_yPcPZz-_mow_001222.jpg" width="640">

**逐字稿片段：** 攻擊的人能靠 AI 加速，防守的人也可以 Mozilla 後來自己架了一套用 AI 找洞的流程 到今年10月底 Firefox 送出的安全修補 已經是去年同期的7倍以上 AI 把找洞變快了，防守的人要修得快 而我們要做的，就是更新得快

**話題推測：** Mozilla 使用 AI 找洞與修補倍數統計

---
