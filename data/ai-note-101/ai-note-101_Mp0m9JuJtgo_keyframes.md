# ai-note-101_Mp0m9JuJtgo — 關鍵畫面索引

- 來源逐字稿：[ai-note-101_Mp0m9JuJtgo_FIN.srt](ai-note-101_Mp0m9JuJtgo_FIN.srt)
- 影片：https://www.youtube.com/watch?v=Mp0m9JuJtgo
- 截圖數：9

## 00:00:00

<img src="ai-note-101_Mp0m9JuJtgo_keyframes/ai-note-101_Mp0m9JuJtgo_000000.jpg" alt="ai-note-101_Mp0m9JuJtgo_000000.jpg" width="640">

**逐字稿片段：** Cloud Code底下跑的,是一個叫Bun的程式。 他讓JavaScript寫的程式不用開瀏覽器,直接在電腦上執行。 2025年底,Anthropic把Bun買了下來。 Bun的作者最近一個人帶著上百個Cloud,一個多月寫出幾百萬行程式。 2026年11月,他在AI Engineer Code Summit上講,這麼多AI寫的程式他怎麼敢拿去出貨。 他的答案幾乎都落在測試上。 講者Jared Sumner是Bunn的創辦人 Bunn被買下之後 他也跟著進了Anthropic 在夏季中,我重新創作了Bone&Rust 這是一個在更大的程度上的項目 這一個早期的組合是比這個項目更大的項目 我認為現在大型項目中的挑戰是 如何能夠堅定地輸送 有數千萬的線路,寫作者所寫的 這就是我想要討論的 我對這個項目的想法是

**話題推測：** 講者開場介紹 Bun 與 Anthropic 背景

---

## 00:01:41

<img src="ai-note-101_Mp0m9JuJtgo_keyframes/ai-note-101_Mp0m9JuJtgo_000141.jpg" alt="ai-note-101_Mp0m9JuJtgo_000141.jpg" width="640">

**逐字稿片段：** 他投影片上的標題 比他嘴上多講了半句 要從一開始就為測試做設計 而且得讓模型沒辦法在測試上作弊 這集我們整理了三個看點 Bun為什麼改寫成Rust Cloud Code又為什麼不改 上百個AI寫出來的幾百萬行程式 要拿什麼來考 還有 程式跑得更快 數字也好看了 它為什麼還一直砍掉重寫 他開場一句帶過的RUST改寫 為什麼要改 臺上沒講 寫在他2026年7月的部落格里

**話題推測：** 展示投影片標題並帶入測試核心議題

---

## 00:02:13

<img src="ai-note-101_Mp0m9JuJtgo_keyframes/ai-note-101_Mp0m9JuJtgo_000213.jpg" alt="ai-note-101_Mp0m9JuJtgo_000213.jpg" width="640">

**逐字稿片段：** Bung原本是用Zik寫的 Zik跟C語言一樣 記憶體由程式自己借 自己歸還 他們說 Bung的bug清單裡很大一部分出在這上面 一塊記憶體已經歸還了 程式還拿著舊位置在用 或是同一塊歸還了兩次 或是出錯的時候忘了歸還 換成Rust 這幾種錯多半在編譯的時候就會被擋下來 Cloud Code那邊 他們想讓它更省記憶體 開得更快 所以也認真想過要不要跟著改 因為Bun是一個很容易做的項目, 因為測試用的語言是根據它所使用的語言, 所以因為測試用的語言都在TypeScript裡面, 我們可以使用Zig和Rust版本的測試, 而Cloud Code的測試用在TypeScript裡面, 所以我們必須使用Cloud Code的測試系統。 Cloud Code的測試 你不可以再相信測試了 So that seemed like it'd be too risky So instead What if we just make JavaScript faster So we don't have to rewrite it in Rust

**話題推測：** 說明 Bun 改寫成 Rust 的程式記憶體背景與部落格內容

---

## 00:03:43

<img src="ai-note-101_Mp0m9JuJtgo_keyframes/ai-note-101_Mp0m9JuJtgo_000343.jpg" alt="ai-note-101_Mp0m9JuJtgo_000343.jpg" width="640">

**逐字稿片段：** 他投影片上把兩邊的測試並排 Bun的測試是從外面叫Bun 去執行Bun install 只看它有沒有順利跑完 所以裡面不管是Zig版還是Rust版 都能考同一份考卷 投影片上標著兩版都通過 沒有一個測試被跳過或刪掉 整個改寫花了11天 Cloud Code的測試 卻是直接import程式裡的函式來考 程式一換成Rust 這些測試一個也跑不起來 要改就得連考卷一起重寫 新考卷又跟新程式一起寫出來 沒有任何一份舊東西能證明 新版跟舊版做的是一樣 這些好處是Bang團隊自己說的 同一篇部落格也交代了限制 Rust版大約4%的程式碼 寫在unsave區塊裡 這部分編譯器不幫忙把關 Bang底下的JavaScript引擎 JavaScript Core 照舊是C++寫的 所以改完也不等於整個Bang都不會再出這類錯 改寫後的1.4.0版 各項效能只快了2%到5% Zig的作者Andrew Kelly隔天就公開回應 說Bang的問題主要跟Zig和Rust的語言特性無關 他還反問 這套測試既然沒抓到Zig版的那些bug 又怎麼擔保100萬行沒人審過的Rust版 回到Cloud Code 他們選的路是讓JavaScript自己變快 JavaScript平常是邊跑邊翻 程式一邊執行 引擎一邊把它翻成機器碼 像現場口譯 這種做法叫JIT編譯 他說一般的JavaScript程式 大約一半的CPU時間就花在翻譯上 Cloud Code在雲端每開一次 同一份程式又得從頭翻一遍 AOT編譯則是開眼前先把整本翻好 上場直接照著念 開得快也比較省記憶體 這個編譯器要怎麼烤

**話題推測：** 投影片並排展示 Bun 與 Cloud Code 的測試差異

---

## 00:05:26

<img src="ai-note-101_Mp0m9JuJtgo_keyframes/ai-note-101_Mp0m9JuJtgo_000526.jpg" alt="ai-note-101_Mp0m9JuJtgo_000526.jpg" width="640">

**逐字稿片段：** 他拿一張表 跟前面兩個改寫案放在一起比 when it's like an ahead of time like for something like this 因為我們不需要自己寫任何測試 like we actually do write a lot of tests 但我們可以大致相信 這也是Bun的Rust rewrite 我們可以使用Bun的存在測試組 現在我們有Bun的存在測試組 加上WebKids測試,加上Test262,加上Cloud Codes測試 我們也讓Bun自己的測試輪功能在AoT模式上運作 所以這個問題很適合企業 你可以運作所有三個版本的程式 一種是Ajit,一種是早期組織的,一種是沒有類型的 只要這三個模式都一樣 你就知道它能運作,至少是那種程式

**話題推測：** 展示編譯器比較表與 AOT 編譯方法

---

## 00:06:42

<img src="ai-note-101_Mp0m9JuJtgo_keyframes/ai-note-101_Mp0m9JuJtgo_000642.jpg" alt="ai-note-101_Mp0m9JuJtgo_000642.jpg" width="640">

**逐字稿片段：** 他說的三個版本 投影片上畫得很具體 同一支程式 用原本的JIT跑一次 用AOT編好再跑一次 把型別拿掉再編一次 三編印出來的答案都得一樣 他們每送出一次修改 就自動拿18454只這樣的程式來比 模糊測試則是自動生出 一大堆奇形怪狀的程式丟進去 看哪裡會出錯 他們叫Cloud寫了352種產生器 5天就生出4900萬隻程式 但我們也延伸了測試 測試其實會被抓到 因為很容易被騙 至於測試抓不抓得到錯,它是這樣驗的。 先準備31只已知會讓編譯器出錯的程式,交給模糊測試去找。 單獨跑找到27只 把測試工具一起包進執行檔再跑 只找到12只 PO影片上的解釋是 程式碼一多 編譯器做的最佳化就變少 原本會出的錯就藏起來了 考卷本身也要先考過一次 才知道它考不考得出東西 BUN使用了JavaStripCore,也就是WebKit 在戶外 已經超過一個月了 這個複製器經過了五次複製 你可以看到 第一幾個複製器很短 然後我快要發送了 藍色的複製器 然後我發現這個複製器 太長時間了,複製器太長時間了 所以重新複製了 and this next one is shipping next week

**話題推測：** 投影片圖解三個版本的程式比對與模糊測試

---

## 00:09:06

<img src="ai-note-101_Mp0m9JuJtgo_keyframes/ai-note-101_Mp0m9JuJtgo_000906.jpg" alt="ai-note-101_Mp0m9JuJtgo_000906.jpg" width="640">

**逐字稿片段：** 他投影片上有一張表 列出這五版各自為什麼被刪 第一版 先把程式轉成bytecode這種中間格式 再去猜形別 結果Cloud Code吃掉1GB記憶體 是原本的三倍多 形別也沒幫上忙 他問Cloud為什麼要繞到bytecode 就有了第二版 自己另外寫一套形別推斷 一天就證明是錯的 投影片上寫 Cloud不會自己問一個東西該不該存在 第三版 改用Bun內建的形別檢查工具 Buncheck 他說那一版是一個晚上 同時開140個agent 一個agent寫一個檔案 一晚寫出40萬行 基本上, 這意味著任何一個物件 it would then assume that And I looked at this and I was like We cannot ship this, this is not good

**話題推測：** 投影片展示五版改寫被刪除或保留的原因列表

---

## 00:10:21

<img src="ai-note-101_Mp0m9JuJtgo_keyframes/ai-note-101_Mp0m9JuJtgo_001021.jpg" alt="ai-note-101_Mp0m9JuJtgo_001021.jpg" width="640">

**逐字稿片段：** 他說的垃圾 投影片上看得到 bun 有個選項會把程式用不到的功能剪掉 所以編譯器得先判斷 你的程式有沒有用到bun.archive Claude寫出來的判斷法 是把程式裡出現過的屬性名稱全部印成一個文字檔 再在裡面搜尋archive這個字 速度和記憶體的數字都很漂亮 這種寫法也不會讓哪個測試失敗 只有人去讀程式碼才看得出來 他一抱怨 Cloud就刪掉了12萬多行 第四版改成分析整支程式 跑起來也很快 可是Cloud Code的建制時間 從33秒一路爬到55秒 他在投影片上承認 這是他自己放著沒管 因為建制變慢的時候 沒有任何一項測試失敗 第五版改成每段程式只走過一遍 建制從79秒降到17秒 這一版留了下來 他說用他編出來的Cloud Code 啟動快2.2倍 記憶體少4.4倍 演講時還在公司內部試用 Large projects like this that haven't shipped yet to rewrite than it is to refactor

**話題推測：** 秀出 Claude 寫出來的程式碼問題與重構過程

---

## 00:11:49

<img src="ai-note-101_Mp0m9JuJtgo_keyframes/ai-note-101_Mp0m9JuJtgo_001149.jpg" alt="ai-note-101_Mp0m9JuJtgo_001149.jpg" width="640">

**逐字稿片段：** BUN能改成RUST Cloud Code卻不改 這場演講給的理由都落在同一處 手上有沒有一份不用重寫 AI也碰不到的考卷 靠著這份考卷 他才敢讓幾百萬行AI寫的程式出貨 可是剛剛那頁投影片也寫了 測試抓不到爛設計 所以他還是得自己讀程式嘛 看到不行的就退回去重寫 原影片20多分鐘 他還講了他整天在做什麼 46天傳了大約5500則訊息 最常打的是continue 還得一直推 Cloud別太保守 也講了這個編譯器跟node.js TypeScript的購版比速度的成績 原影片連結在說明欄 有興趣可以去聽更多

**話題推測：** 總結 Bun 與 Cloud Code 改寫抉擇的關鍵差異

---
