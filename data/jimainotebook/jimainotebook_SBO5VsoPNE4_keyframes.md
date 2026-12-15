# jimainotebook_SBO5VsoPNE4 — 關鍵畫面索引

- 來源逐字稿：[jimainotebook_SBO5VsoPNE4_GT.srt](jimainotebook_SBO5VsoPNE4_GT.srt)
- 影片：https://www.youtube.com/watch?v=SBO5VsoPNE4
- 截圖數：5

## 00:00:23

<img src="jimainotebook_SBO5VsoPNE4_keyframes/jimainotebook_SBO5VsoPNE4_000023.jpg" alt="jimainotebook_SBO5VsoPNE4_000023.jpg" width="640">

**逐字稿片段：** 可是同一時間，我們開始看到裂縫了。 But at the same time, we are starting to see the cracks. 大家好，我是 Jim，這裡是 AI Notebook。 剛剛台上這位是 Dex Horthy， 他當時是 HumanLayer 這家公司的執行長， 做的是讓 AI 寫程式的工具。這集要講的， 是最近矽谷很常聽到的一個詞：軟體工廠。意思是， 不再是一個人配一個 AI 寫程式，而是一群 AI 分工， 自己接工作、自己寫、自己檢查， 甚至自己把修改送進正式的程式碼。 所以這集只問一個問題：讓一群 AI 自己寫軟體， 人還要做什麼？我們分三步走。 先看幾座真的在跑的軟體工廠， 長什麼樣子；再看為什麼完全不讓人插手的工廠會出問題；最後回來看， 人到底該站在哪裡。這集的資料， 來自 Uber 工程團隊的分享，以及 Factory、 HumanLayer、Warp 這幾家做 AI 寫程式工具的公司。 HumanLayer 在2026年11月併入了 Factory， Horthy 現在也是 Factory 的一員。

**話題推測：** 介紹講者 Jim 與本集主題「軟體工廠」的背景

---

## 00:01:15

<img src="jimainotebook_SBO5VsoPNE4_keyframes/jimainotebook_SBO5VsoPNE4_000115.jpg" alt="jimainotebook_SBO5VsoPNE4_000115.jpg" width="640">

**逐字稿片段：** Horthy 在演講裡，先畫了一張2022年、 AI 還沒普及時的軟體團隊流程圖。 它本來就像一條生產線。進料口是工單： 大家決定要做什麼，寫進一個追蹤系統。 有人領走一張工單，把功能寫出來，跑測試， 交出一份修改申請。這種申請叫 pull request， 簡稱 PR，中文常叫合併請求。意思是： 我改了這些地方，請你看過，同意了， 再把它併進正式的程式碼。看的那個動作， 叫程式碼審查。審查通過，就上線。使用者回報 bug、 提新需求，監控系統在半夜出事時把工程師叫醒， 這些又變成新的工單，回到進料口。 AI 進來之後，先改變的是施工那一站：從人寫， 變成 agent 寫，從幾天縮到幾分鐘、幾小時。接著， 品管、審查也有 AI 幫忙， 線上的問題直接接回進料口。 工程師 Addy Osmani 在2026年7月的文章裡， 畫的也是同一張圖。 所以軟體工廠大致就是這幾站：進料、分派、施工、 品管、審查、核准、出貨，再把回報接回來。 接下來看幾座真的在跑的工廠， 每一座都是這幾站的不同組合。 先看一家大公司。2026年11月， Uber 的工程經理 Adam Huda 和首席工程師 Ty Smith， 在 Port 這家公司辦的研討會上， 講了 Uber 自己的軟體工廠。 我們之前做過一集 Uber 怎麼讓 AI 共用同一套 skill， 這次看的是整條生產線。 Uber 有大約五千位工程師。 他們的工廠入口是一個叫 Minion 的 agent， 大約一年半前開始做， 現在可以從規劃一路做到驗證。Uber 每個月的 PR， 有 15% 是透過 Minion 產生的；一開始做的是雜務， 現在已經在做中等難度的功能，而品質維持穩定， 甚至變好。他們在台上，拿一個真的上線過的功能， 從頭走一遍。

**話題推測：** 展示 2022 年 AI 普及前的軟體團隊流程圖

---

## 00:02:56

<img src="jimainotebook_SBO5VsoPNE4_keyframes/jimainotebook_SBO5VsoPNE4_000256.jpg" alt="jimainotebook_SBO5VsoPNE4_000256.jpg" width="640">

**逐字稿片段：** 這是一個真的透過我們的工廠上線的功能。 This is a real feature that got shipped through our factory. 萬聖節前後，你可能在 Uber App 裡看過， You may have actually saw it around Halloween time in the Uber apps. 一個新的開場畫面，上面有一些糖果。 There was a new splash screen that we showed that had some treats on it. 它是這樣做出來的：團隊用了 Minion， So this is how it happened. The team used Minions. 放進一份規格，用 Figma 畫設計， They put in a spec. They used Figma for coming up with the designs. 再由一位工程師把它送進工廠。 This got put into the factory system by an engineer. 這個功能， 是萬聖節期間 Uber App 打開時的一個節慶畫面。 我們跟著它走。進料口，是團隊寫好的規格， 加上設計師在 Figma 畫好的畫面， 由一位工程師送進工廠。第一站， 在 agent 還在寫的時候就開始檢查。程式風格、 測試涵蓋率這些檢查，當場跑，發現問題， 當場自動修。 這樣問題在送進正式的自動測試流程之前就修掉了， 測試流程的負擔也跟著變小。 第二站，是在模擬的 iPhone 和 Android 手機上， 把 App 實際打開，看畫面對不對，功能開著試一次、 關著也試一次。最後出來兩個 PR，一個 iOS、 一個 Android。第三站，是把 PR 弄到全部檢查通過。 結果，Android 那個沒過。工廠收到失敗的訊號， 自動修好，再跑一次。 第四站，是 AI 審查。 Uber 自己做了一個專門審程式的 agent，只能讀、 不能改程式，每個月要看幾十萬個 PR。 他們分享了一個調整：一開始， 審查意見附上「我有幾成把握」， 結果收到的人一直在爭這個數字；後來改成標示問題有多嚴重， 大家就比較好處理。 第五站，是核准。Uber 正在做一條叫「綠色通道」的路： 看這次修改的風險、會影響多大範圍、 團隊自己的規則，風險低的，可以不用等人。 目前開放在大約一百個內部專案。 但萬聖節畫面這種會直接出現在使用者面前的功能， 不會走綠色通道，要真人看過才能上。最後一站， 是合併。PR 太多，他們把主要分支分成兩條： 一條是剛合併、 還在驗證中的；一條是全部驗證完成的。 把握很高的修改先合併，驗證完才算數， 出問題就由 agent 快速修正或撤回。萬聖節過完， 又有一個 PR 從 Minion 出來，把這個畫面刪掉。 這座工廠還會修自己。 Minion 在做萬聖節畫面的時候， 如果碰到抓不到資料、執行逾時這類問題， 會自己開一張問題單，再由 Minion 去分析、修正、 比較修正前後的效果。這套還在早期， 問題單的分類目前還有人在幫忙。

**話題推測：** 展示 Uber 萬聖節功能上線的實際案例與運作流程

---

## 00:05:11

<img src="jimainotebook_SBO5VsoPNE4_keyframes/jimainotebook_SBO5VsoPNE4_000511.jpg" alt="jimainotebook_SBO5VsoPNE4_000511.jpg" width="640">

**逐字稿片段：** 接著看工具公司 Factory 在 AI Engineer 大會上的示範， 他們的產品叫 Workstreams。最上面是總指揮， 負責分派、不自己動手；下面是做事的 agent， 各自跑在一台獨立的機器上；中間一個共用資料夾， 放計畫、 規格和交接紀錄；再加上照排程或事件把工作叫起來的自動化。 他們在台上，打開幾條真的在跑的工作線。 第一條是 Horthy 自己的， 做一個 Factory 的新功能，跑了大約兩個禮拜。 這裡有 22 個已經合併的 PR， So there's, you know, 22 merged PRs from here, 還有 5 個草稿、2 個開著等審。 and five draft PRs, and two open PRs. 我本來開了 30 個，還是 10 個吧， I did have like 30 open PRs, or 10 open PRs, 結果管自動測試流程的同事叫我， but then the CI team told me 別再讓那些審查機器人一直空轉了。 that we should stop thrashing all the review bots. 所以他給這條線定了一條規則： 任何時候只開兩個 PR 等審，工廠要盯著它們， 有衝突就更新，通過就合併， 再從草稿裡補一個上來。 現場他還加了一個自動化：PR 一被核准， 就自動合併。 第二條是遷移。Kyle Mistele， 他也是 HumanLayer 的共同創辦人， 他有一條工作線跑了大約一個禮拜， 在把十萬行 Go 語言的程式改寫成 TypeScript。 這套系統是好幾個彼此連線的服務， 所以每個 agent 都在自己的雲端環境裡， 開一個小型的 Kubernetes 叢集， 把整組服務全部跑起來， 改完一段就拿整組測一次。 以前 agent 都擠在自己的筆電上， 還會為了搶同一個連接埠，把彼此的服務關掉。 第三條是例行工作。Ross Cefalu 說， 他們會叫總指揮每天掃一次最新的資安漏洞， 或每天整理一次 bug 回報、 挑出最重要的；找到的問題可以先回報給人， 也可以直接修，比較簡單的修補會直接自動合併。 連他們的業務團隊都開始用， 一個客戶開一條工作線， 這個客戶的來龍去脈都放在裡面。 這些工廠的配置，能不能寫下來，讓別人照著蓋？ 以終端機軟體起家的 Warp， 在2026年12月10日公開了一份規格， 叫 Open Factory Spec，開放工廠規格，用 MIT 授權。 它把整座工廠寫成一個資料夾： 最上層是 factory.yaml 這個設定檔， 寫工廠管哪個程式庫、用哪個模型、 工作經過哪些站；旁邊放每個工人的工作說明、 開工的觸發條件、工人做事的獨立環境， 還有 skill 和評分標準。總指揮在這裡叫 foreman， 工頭；要停下來等人的地方，叫 gate，核准閘門。 Warp 也在 GitHub 上放了二十幾座寫好的範例工廠。 我們挑五座差最多的，各走一遍。 第一座，只做審查。這是最小的工廠，只有一個工人。 有人對主要分支開了 PR，工廠就醒來；還是草稿、 或標了「進行中」的，就跳過。審查工人讀完修改， 在 PR 上留下意見，就結束了。它不改程式， 也不決定能不能合併。 第二座，從 Slack 接單。 有人在指定的 Slack 頻道裡標記工廠， 說「幫我改一下這個按鈕」。工頭在同一個討論串裡， 先把要做的事重說一遍；需求太模糊， 就問一個問題。接著交給施工工人， 在獨立的 Linux 環境裡改程式、開 PR， 工頭再把連結和測試結果貼回討論串。 審查和合併，由人來做。 第三座，修資安漏洞。每週一早上九點，排程響起。 工頭先確認這個漏洞跟我們的程式庫有沒有關係；有關係， 就交給評估工人，去翻程式用到的外部套件， 確認有問題的版本真的在裡面， 判斷能不能安全升級。 如果升級會讓其他功能壞掉， 或根本還沒有修補版本，就停在閘門前， 等維護者明確選一條路。設定檔裡特別寫了： 無關的留言、或只是問個問題，都不算核准。 可以安全升級的， 交給修補工人做最小幅度的升級、跑測試、 重新掃描、開草稿 PR，再由審查工人檢查， 有問題退回重做。工頭的工作說明寫著： 不准自己合併 PR。 第四座，先寫規格，等人核准。 工程師在 GitHub 工單貼上「可以交給工廠」的標籤， 工廠開工。工頭先過濾：只是發問的、 bug 還重現不出來的、要同時改好幾個程式庫的， 先退掉。接著規格工人寫一份規格，放進草稿 PR， 停在第一道閘門：人可以直接改規格、要求重寫， 或留言指名這一版， 表示核准；貼一個「已核准」標籤或機器人留言， 都不算數。核准後， 施工工人照這一版規格寫程式；審查工人檢查， 明確的錯誤退回施工，需要判斷的， 停在第二道閘門問人。 第五座，不同公司的 AI 分工。工單貼上標籤開工， 工頭用 Warp 自己的 agent 收單、 分派；施工用 Anthropic 的 Claude Code；審查用 OpenAI 的 Codex。 範例的說明是：寫的和審的用不同家族的模型， 審查才比較獨立。有疑問就停下來等人， 合併還是人。 剛剛這幾座工廠，最後一關都是人。 有沒有連最後一關都拿掉的？有，這種叫關燈工廠， 這個詞來自製造業，指全自動、 連燈都可以關掉的工廠。照 Horthy 的說法， 把這個詞帶進軟體圈的是 Dan Shapiro。 最常被提到的例子， 是做存取權限管理的 StrongDM。 StrongDM 的 AI 團隊在2025年7月成立， 一開始三個人。2026年2月，他們公開了做法， 規則只有兩條：程式碼不准由人來寫， 也不准由人來審。 那人做什麼？人寫規格，再寫一大堆「情境」， 也就是從使用者角度描述的完整操作過程。 這些情境刻意放在程式碼之外， 寫程式的 agent 看不到，像一份不公開的考卷。 agent 寫完，就拿情境去跑，再由另一個模型判斷， 有多少比例的操作會讓使用者滿意， 他們把這個比例叫「滿意度」。為了大量測試， 他們還做了一批模仿外部服務的分身，例如 Okta、 Jira、Slack 和 Google 的文件、試算表， 一小時能跑幾千個情境。 他們甚至寫了一條經驗法則： 如果今天每位工程師還沒花掉至少一千美元的 token， 你的軟體工廠還有進步空間。 另一端，Osmani 叫它亮燈工廠：同一條生產線， 在需要判斷的地方，燈一直開著。 而且不必整座工廠只選一種， 每個環節可以各自決定要不要人。 所以軟體工廠有很多種：大公司的整條生產線、 一個人的兩個 PR 規則、十萬行的遷移、只審查的、 接單做到 PR 的、修漏洞的、先寫規格的、 多家 AI 分工的，還有連人都不審的。差別在於， 哪幾站要開燈，閘門放在哪裡。 想關燈的理由很直接：這些工廠裡， 只有審查台沒有變快。Uber 在台上講得很直白。 有些東西開始撐不住了。 Some things are starting to fall apart. 其實在軟體工廠出現之前，我們的自動測試流程就已經在燒了， Even before the software factory got here, our CI has been on fire. 合併隊伍也在燒，團隊一直被叫起來處理， Our merge queue has been on fire. Our teams are getting paged. 拿著滅火器到處跑，說拜託不要再來了。 They're running around with fire extinguishers. They're saying, please, no more. 團隊跟我們說審查做不完， Teams are telling us they're overloaded in review. 審查要排的隊多了一倍以上， The review queues have more than doubled. 最大的程式庫，合併一次 Our largest repos have gone from minutes to hours 從幾分鐘變成幾小時。 on how long it takes to merge in. 審查要排的隊多了一倍以上，最大的程式庫， 合併一次從幾分鐘變成幾小時。 Factory 的 Ross 也提過，有一天早上， 他團隊裡有人一次丟了 37 個 PR 給他審。 那乾脆把審查台撤掉，像 StrongDM 那樣，可以嗎？ Horthy 自己試過。2025年7月， HumanLayer 全面關燈。他的感覺是， agent 大概三到六個月之後就開始吃力。 認真跑幾個月， 總會碰到一個 agent 解決不了的問題： 用了最好的提示、做了研究、試著重現，還是解不掉， 最後只能回頭去挖那份你三個月前就沒在讀的程式碼。 而這段時間，網站掛著，使用者很不高興。 這只是他的感覺，沒辦法證明， 因為現在沒有好的測驗能測量這件事。 問題出在哪？Horthy 給的名字，叫可維護性。 可維護性指的是，這份程式碼之後好不好改。 可維護性差的程式，你改一個地方， 別的地方跟著壞，加一個小功能， 就要在很多檔案裡同時動刀。 為什麼 AI 在這件事上特別弱？ 要回到模型是怎麼訓練出來的。寫程式的模型， 有很大一部分是用強化學習練出來的。 強化學習的做法是，讓模型做題目，做對給獎勵， 做錯不給，反覆很多次， 模型就越來越常做出能拿到獎勵的事。 Horthy 拿常用的考題 SWE-bench 當例子： 每題大約十五分鐘的工作量， 從真實的開放原始碼專案裡挑一個 bug 讓模型修， 修完跑測試。測試是一段自動檢查的程式， 確認功能有沒有照預期運作。新的測試通過、 舊的也沒壞，就拿一分，否則零分。這套打分裡， 沒有任何地方能因為「程式設計得很差」而扣分。 所以模型學到的，就是讓測試通過， 例如在不需要的地方多包一層錯誤攔截， 或硬把資料型別轉來轉去。 那找另一個 AI 當評審呢？Horthy 的看法是， 如果模型真的知道好程式長什麼樣子， 它一開始就會寫出來了；用 AI 審 AI， 可以把最低標準拉高，但補不上這個洞。 那為什麼不直接把可維護性，加進訓練的分數裡？ Horthy 的解釋是：驗證程式能跑、測試通過， 比較容易；驗證可維護性，難上好幾個數量級， 因為爛架構的代價，是以月、以年來計算的。 一道考題十五分鐘就打完分，架構好不好， 卻要幾個月、甚至幾年後才看得出來， 這中間的時間差，現在的訓練方法接不起來。 所以至少現在，人還是要讀程式碼。 整理一下：燈不能全關，因為訓練 AI 的考題， 看不到幾個月後才浮現的架構問題；但人如果只坐在最後面一個一個審 PR， 又會變成整座工廠最慢的那一關。 Horthy 的答案，不是讓人審得更快， 而是讓人更早出手。 重點是，在前面花三十分鐘 The main idea here is thirty minutes over here 規劃、對齊想法，可以在審查時省下好幾個小時。 in pre-planning and alignment can save you hours in review. 所以每一行程式碼都讀，其實做得到。 And so it's actually feasible to still read every line of code. 這部分先跳過。 Let me skip this part. 簡單說，你的 PR 不是太多。 Basically, the summary here is like, you don't have too many PRs. 如果你被 PR 淹沒，其實是品質不好的 PR 太多， If you're drowning in PRs, you actually have too many bad PRs, 因為好的 PR，審起來是一種享受。 because a good PR is a joy to review. 他把動工前的決定分成四層，由粗到細。 第一層是產品：要解決什麼問題， 做出來長什麼樣子。第二層是系統架構： 有哪些元件，彼此怎麼約定，資料怎麼存。 第三層是程式設計， 在他看來這是最常被忽略的一層：函式叫什麼、 輸入輸出是什麼、誰呼叫誰。第四層是垂直切片， 決定實作順序：每一片都從資料庫一路做到畫面， 做完就能單獨檢查，而不是先做完所有資料庫、 再做所有畫面。小事不用走這一套， 直接交給 agent。 好的 PR 審起來輕鬆， 是因為裡面都是事先討論過的東西， 審的人只是在確認：對，這就是我們講好的。 Horthy 那條兩週的工作線就是這樣， 共用資料夾裡先放了產品需求文件、技術設計、 要分成哪幾片， 還先傳給產品經理和其他工程師給意見， 大家對計畫討論清楚，AI 才開工。 第二件事，是讓工廠記住人說過的話。 審過幾十個 PR， 你會發現自己一直在寫同一句意見。 Factory 的做法， 是把這些意見變成自動檢查規則， 這種規則叫 lint， 它會在程式碼送出前自動掃一遍， 看到不合規定的寫法就擋下來。Kyle 的做法是， 讓自動排程定期翻所有的 PR， 找出人一直重複講的話， 寫成 lint 規則；Ross 舉了一個例子： 他們有位工程師很不喜歡某一種前端寫法， 現在整個程式碼裡一個都沒有，因為有規則擋著。 Uber 走得更遠： 他們讓一個模型根據過去的事故產生審查規則， 再讓另一個模型專門挑這條規則的毛病， 通過了才上線。 第三件事，是決定閘門放在哪裡。 Warp 規格的範例裡，就有一道放在前面的閘門： 如果修改會動到資料庫結構或對外的介面， 規格寫完要先有人簽核，才能施工。 Uber 的綠色通道則是反過來， 替低風險的修改把閘門打開， 讓人的注意力留給真正有風險的東西。 最後是架構。Uber 被問到長期的可維護性，回答是： 目前沒看到事故或 bug 變多， 但這只能說明短期品質；所以他們讓工廠另外跑維護的工作， 例如定期清掉沒在用的程式碼。 但核心的架構決定，還是需要人很警覺地判斷， agent 動得太快，核心架構很容易越來越亂。

**話題推測：** 介紹工具公司 Factory 的 Workstreams 產品與多條工作線示範

---

## 00:16:41

<img src="jimainotebook_SBO5VsoPNE4_keyframes/jimainotebook_SBO5VsoPNE4_001641.jpg" alt="jimainotebook_SBO5VsoPNE4_001641.jpg" width="640">

**逐字稿片段：** 最後，Horthy 自己怎麼看「軟體工廠會失敗」這句話？ 在 Factory 那場示範的問答時間， 有人提起他這場演講，他這樣回答。 首先，《軟體工廠為什麼會失敗》 So first of all, "Why Software Factories Fail" 大概不是個好標題。 was probably a bad name for that talk. 看過的人應該懂， And if you watch it, you kind of understand, 我其實很愛軟體工廠。 I actually love software factories, right? 重點是，不是每一座軟體工廠都注定失敗， And the whole point was, not all software factories are doomed to fail, 而是有些做法， but there are things you could do 會讓你的工廠失敗， that might cause your software factory to fail. 例如完全關燈這一類的， Things like going fully lights-off, and things like that, 或者跟自己系統的架構脫節。 and losing touch with the architecture of your system. 回到這集的問題：讓一群 AI 自己寫軟體， 人還要做什麼？照這幾場分享的說法， 人要做三件事。第一，在 AI 動工之前做決定： 要做什麼、架構怎麼搭、程式怎麼安排、先做哪一片。 第二，審計畫，不只審程式碼， 程式碼也只深入看關鍵的部分。第三， 把自己的判斷寫成規則和閘門，決定哪裡要人、 哪裡可以放行，讓工廠下一次自己記得。 用那座廠房來說， 人不是站在出貨門前一張一張蓋章， 而是設計這條生產線、 決定閘門放在哪裡的那個人。Horthy 也提醒， 這些講的是要維護好幾年的複雜系統；如果只是週末寫個小工具， 讓 AI 盡情發揮也沒關係。你呢？如果你是工程師， 你願意讓 AI 寫的程式，不經過任何人看就上線嗎？ 留言告訴我。如果這集對你有幫助， 也可以訂閱 AI Notebook。我是 Jim，我們下次見。

**話題推測：** 總結 Horthy 對軟體工廠會失敗的澄清與人扮演的角色

---
