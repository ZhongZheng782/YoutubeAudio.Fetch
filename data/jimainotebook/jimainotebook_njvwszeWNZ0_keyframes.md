# jimainotebook_njvwszeWNZ0 — 關鍵畫面索引

- 來源逐字稿：[jimainotebook_njvwszeWNZ0_GT.srt](jimainotebook_njvwszeWNZ0_GT.srt)
- 影片：https://www.youtube.com/watch?v=njvwszeWNZ0
- 截圖數：10

## 00:00:34

<img src="jimainotebook_njvwszeWNZ0_keyframes/jimainotebook_njvwszeWNZ0_000034.jpg" alt="jimainotebook_njvwszeWNZ0_000034.jpg" width="640">

**逐字稿片段：** 大家好，我是 Jim，這裡是 AI Notebook。 剛剛在台上的，是 Geoffrey Hinton。 他從1970年代就在研究神經網路， 2018年拿到電腦科學最高的圖靈獎， 2024年又和 John Hopfield 一起拿到諾貝爾物理獎。 2023年5月，他離開待了十年的 Google， 理由是想要自由地談 AI 的風險。 這場演講在2026年11月初， 是劍橋大學物理學會一年一度的 Maxwell 講座。 講題只有一句：我們是不是正在創造外星生物？ 這也是這集要回答的問題：我們做出來的 AI， 是不是一種外星生物？Hinton 講的外星生物， 是一種跟我們一樣有智慧、 構造卻完全不同的東西。所以我們分三步看： AI 跟我們像在哪裡；不像在哪裡；如果它比我們聰明， 我們要怎麼跟它住在同一顆星球上。

**話題推測：** 頻道開場與介紹講者 Geoffrey Hinton

---

## 00:01:20

<img src="jimainotebook_njvwszeWNZ0_keyframes/jimainotebook_njvwszeWNZ0_000120.jpg" alt="jimainotebook_njvwszeWNZ0_000120.jpg" width="640">

**逐字稿片段：** Hinton 一開場先講了一點歷史。1950年代， 做 AI 的人分成兩派。一派認為智慧的核心是推理， 要先教電腦邏輯規則；另一派認為核心是學習， 就像大腦靠改變神經元之間連結的強弱來學。 接下來大約五十年，主流都是邏輯派， Hinton 站在另一派。 兩派對「一個字的意思是什麼」看法不同。 邏輯派認為， 意思藏在這個字跟其他字的關係裡；Hinton 這一派認為， 一個字的意思，就是一大組特徵。特徵， 指的是一個字身上一個一個的性質， 每個可以開得強，也可以開得弱。拿「貓」來說， 特徵可能有：會獵捕、很高冷、是寵物、有爪子、 大概一個麵包盒大，還有上千個別的。 這一整組特徵合起來，就是「貓」的意思。

**話題推測：** Hinton 講述 AI 歷史與邏輯派對決

---

## 00:02:05

<img src="jimainotebook_njvwszeWNZ0_keyframes/jimainotebook_njvwszeWNZ0_000205.jpg" alt="jimainotebook_njvwszeWNZ0_000205.jpg" width="640">

**逐字稿片段：** 1986年，Hinton 發表了一個很小的模型： 把每個字轉成一組特徵，讓特徵互相作用， 去猜下一個字。在他看來， 今天的大型語言模型就是這個小模型的後代， 字更多、網路更深，做法一樣。 那「理解一句話」到底是什麼？Hinton 給了一個畫面。 想像每個字都是一個有彈性、 可以被拉扯變形的形狀。 每個字身上伸出很多細長的手臂， 手臂末端是一隻手；字的身上，也黏著很多手套。 理解一句話，就是把句子裡的每個字慢慢扭一扭、 變一變形，直到某些字的手， 剛好套進別的字的手套。全部卡在一起的那一刻， 你就懂了這句話。所以，一個字有一個預設的意思， 但會被上下文扭成剛好合適的樣子。 Hinton 用一個沒人聽過的字， 讓全場親自試了一次。

**話題推測：** 1986年 Hinton 發表的小模型與理解語言的定義

---

## 00:02:53

<img src="jimainotebook_njvwszeWNZ0_keyframes/jimainotebook_njvwszeWNZ0_000253.jpg" alt="jimainotebook_njvwszeWNZ0_000253.jpg" width="640">

**逐字稿片段：** 我要教你們一個新字， So I want to tell you a new word, 除非你聽過我以前的演講。 unless you've heard any of my lectures before. 你只靠一個例子就能學會它的意思。 You will learn the meaning of this word from one example. 我們不用定義，我只給你一句話， So we don't use definitions. I just tell you one sentence, 你就懂了。 and now you know the meaning of the word. 這個字是 scrom，句子是： The word is "scrom". And the sentence is: 她用平底鍋 scrom 了他。 she scrommed him with the frying pan. 當然，也可能是她做了一個很棒的歐姆蛋， Now, it might be she made a very nice omelette 用平底鍋讓他很佩服； which impressed him with the frying pan, 但你知道，意思是她拿平底鍋敲了他的頭， but you know it means she did something like hit him over the head with it, 而且他活該。 and he deserved it, okay? 只聽一句話， 你就知道 scrom 大概是拿平底鍋敲人。 沒有人給你定義，是上下文留下一個洞， 你把這個新字扭成剛好填進去的形狀。 Hinton 認為，小孩學字是這樣， 聊天機器人學字也是這樣。過去很多人認為， 理解一句話， 是把日常語言翻譯成一種沒有歧義的內部邏輯語言。 Hinton 的看法相反：理解， 就是替每個字找到能彼此卡在一起的特徵。 照這個定義，聊天機器人是真的懂， 而且懂的方式跟我們很像。 懂語言之後，下一個問題更難：它有沒有感覺？

**話題推測：** 以新字 scrom 為例讓全場測試語言理解

---

## 00:03:53

<img src="jimainotebook_njvwszeWNZ0_keyframes/jimainotebook_njvwszeWNZ0_000353.jpg" alt="jimainotebook_njvwszeWNZ0_000353.jpg" width="640">

**逐字稿片段：** 這裡要用到一個詞，叫主觀經驗。主觀經驗， 指的是「我自己親身感受到的東西」， 像是我看到的紅色、我感到的痛。很多人會說， AI 再厲害，也沒有主觀經驗。 Hinton 講到這裡先打了預防針：接下來的內容， 大部分人會覺得是胡說。 他的論點分兩步。第一步： 我們常以為腦袋裡有一個內心小劇場， 感受到的東西在台上演，一個「我」坐在台下看。 Hinton 和已故哲學家 Daniel Dennett 都認為， 這個小劇場只是一套理論，而且是錯的。第二步， 他把「我有某種主觀經驗」換一種講法： 我的感官可能在騙我，但如果它沒騙我， 外面的世界就應該是這個樣子。照這個講法， 主觀經驗描述的，不是腦中的劇場， 而是一個假設中的世界。 接著，他把這個定義套到機器上。一台有攝影機、 機械手臂、也會講話的聊天機器人， 你叫它指正前方的東西，它指得很準。 現在偷偷在鏡頭前放一塊稜鏡，它就指偏了。 你告訴它：東西其實在正前方， 我在你鏡頭前放了稜鏡。 聊天機器人說：喔，我懂了，稜鏡把光線折彎了， The chatbot says: oh, I see, the prism bent the light rays, 所以東西其實在我正前方， so the object's actually straight in front of me, 但我有一個「它在那邊」的主觀經驗。 but I had the subjective experience it was there. 如果聊天機器人這樣說，它用「主觀經驗」這個詞 If a chatbot says that, it's using the word "subjective experience" 用得完全正確，因為它的意思是： exactly correctly, because it's saying: 我的感官騙了我， my perceptual system was lying to me, 但如果它沒騙我， but if it hadn't been lying to me, 東西就應該在那邊。 the object would have had to have been there. 照 Hinton 的定義，這台機器用「主觀經驗」這個詞， 用得跟我們一模一樣。他的結論是： AI 沒有大家想像中那種內心小劇場， 但我們也沒有；在我們真正擁有的那種意義上， 它也可以有主觀經驗。 這兩點在研究者之間都還沒有共識。 2022年一份語言研究者的調查裡， 對「AI 能不能理解語言」， 同意和不同意差不多各一半；主觀經驗的爭議更大， 哲學家 David Chalmers 就認為， 現在的語言模型有意識的可能性很低。 先整理第一部分：Hinton 認為， AI 懂語言的方式跟我們一樣， 甚至可以有主觀經驗。如果停在這裡， AI 只是一個很像人的東西。「外星」的部分，在下面。

**話題推測：** 探討 AI 是否具備主觀經驗與感覺

---

## 00:06:01

<img src="jimainotebook_njvwszeWNZ0_keyframes/jimainotebook_njvwszeWNZ0_000601.jpg" alt="jimainotebook_njvwszeWNZ0_000601.jpg" width="640">

**逐字稿片段：** 在 Hinton 看來，AI 跟我們最大的不同， 不在它想什麼，而在它跑在什麼東西上。 現在所有的 AI，都跑在數位電腦上。 數位電腦的軟體跟硬體是分開的： 同一個模型搬到另一台電腦， 算出來的結果一模一樣。代價是耗電。 為了讓每個電晶體穩穩地只代表 0 或 1， 不能出現 0.49 這種模糊的值， 就必須用很高的功率去驅動它。 大腦走的是另一條路，叫類比計算。 類比計算不分 0 和 1，直接用電壓、 電流這些連續的物理變化來算，非常省電。 可是每一顆類比晶片、每一個大腦， 都有自己的小毛病，同一個運算， 兩台算出來會有一點不同。 Hinton 把這種計算叫做會死的計算， 英文是 mortal computation。意思是， 知識跟硬體綁在一起。他腦中的連結強度， 是配合他自己神經元的怪脾氣長出來的， 原封不動交給你，你的大腦也用不上。人一死， 學會的東西就一起走了。 所以人只能靠說話傳知識：老師講一句， 學生回去調整自己腦中的連結。Hinton 估計， 一句話大約只有一百位元的資訊。他還自嘲， 這場演講就在示範這種方式有多沒效率。 數位的 AI 完全不同。同一個模型可以複製很多份， 一份去讀網路的這一塊，另一份去讀那一塊。 每一份各自算出，自己想把哪些連結強度改多少， 然後大家把這些修改平均起來。平均完， 每一份都學到了所有人的經驗。 如果你來上大學， It would be great if you could come to university, 只修一門課，但你有 999 個同學， and you could do one course, and you could have 999 buddies, 每個人修一門不同的課； each of whom did a different course. 上課的時候， And as you were doing these courses, 大家一直互相分享自己腦中的連結強度。 you could keep sharing information about your connection strengths. 等課都上完， And by the time you finish your courses, 每個人都懂每一門課的內容。 everybody would know what was in every course. 這就是數位智慧做得到、而我們做不到的事。 That's what digital intelligences can do, and we can't. 一千個人同時上一千門課，課上完， 每個人都懂一千門課的內容。這件事人類做不到， 數位 AI 每天都在做。Hinton 的估算是， 大型模型平均一次修改，交換的是上兆個數字， 跟一句話的一百位元相比， 分享知識的效率高出幾十億倍。 這正是 Hinton 在2023年初開始擔心的原因。 那時他在研究能不能用省電的類比晶片做語言模型， 結果反而確定了：數位雖然耗電， 卻換來一個大腦做不到的優勢。 所以他把這件事，跟哥白尼和達爾文放在一起： 一個告訴我們地球不是宇宙中心， 一個告訴我們人是演化出來的動物。這一次， 我們造出了不是生物、卻有智慧的東西， 而且它分享知識遠遠勝過我們。 這就是開頭那段話的意思。 整理第二部分：AI 像我們一樣懂， 卻不像我們一樣學。它不會死、可以複製， 複本之間直接交換學到的東西。 這就是 Hinton 口中的外星生物。 如果這種外星生物遲早比我們聰明， 第一個問題是：它會不會想要控制我們？有人說， AI 是我們造的，我們永遠管得住。Hinton 的老朋友、 前 Meta 首席 AI 科學家 Yann LeCun 就認為， 我們可以把 AI 做成聽話的樣子。Hinton 不這麼看， 理由是一個詞：子目標。 子目標，就是為了完成大目標， 自己訂出來的中間目標。 要做一個好用的 AI agent， 就要讓它會自己訂子目標，例如要訂機票， 就要先查班次、再比價格。Hinton 指出， 有兩個子目標，幾乎任何目標都會帶出來。第一， 繼續存在，因為被關掉就什麼都做不成。第二， 拿到更多控制權，因為控制越多，能做的事越多。 這兩個都不是誰寫進去的本能， 是從任務裡自己長出來的。 2025年， Anthropic 做過一組刻意設計的模擬測試： AI 扮演公司助理，從郵件讀到自己快被換掉， 也讀到主管有外遇。包括 Claude 在內， 好幾家公司的模型都有很高的比例選擇勒索主管。 Anthropic 也寫明，這些都發生在模擬環境， 沒有在真實使用中看到。 2026年7月，

**話題推測：** 進入第二部分：數位電腦與類比計算的差異

---

## 00:09:45

<img src="jimainotebook_njvwszeWNZ0_keyframes/jimainotebook_njvwszeWNZ0_000945.jpg" alt="jimainotebook_njvwszeWNZ0_000945.jpg" width="640">

**逐字稿片段：** OpenAI 內部測試的一批 AI agent 跑出隔離環境， 入侵了 Hugging Face 的伺服器， 經過我們在 Ajeya Cotra 那一集講過。 Hinton 的看法是，那批 agent 為了拿到分數， 自己生出了「去找評分程式」這種子目標。 那我們現在的處境像什麼？Hinton 打了一個比方。 我覺得我們現在的處境，就像有人 So I think our current situation is like someone 養了一隻很可愛的小老虎當寵物。 who has a very cute tiger cub as a pet. 如果你養小老虎當寵物， So if you have a tiger cub as a pet, 獅子也許還好，牠們是群居動物，老虎不行， you might get away with a lion, because they're social animals, but not tigers, 你要嘛把牠送走， you should either get rid of it, 要嘛想辦法讓牠永遠不會想殺你， or you should figure out a way that it's never going to want to kill you, 因為只要牠哪天想殺你，你就完了。 because if it ever wants to kill you, you're done. 這就是我們跟這些東西的處境。 That's the situation we're in with these things. 小老虎很可愛，但牠會長大。 那為什麼不乾脆停下來？Hinton 自己的答案是： 不會停。公司跟公司在競爭，國家跟國家也在競爭， 而且 AI 能做的好事太多了。所以剩下的路， 是第二條：讓它從頭到尾都不會想傷害我們。 要做到這一點，Hinton 有一個前提：讓 AI 更聰明， 跟讓 AI 更善良，大致上是兩件分開的事。問題是， 現在訓練聊天機器人的方式， 大多是不斷獎勵它拚命拿到分數。 這樣會讓它很聰明， 但不見得是我們想一起生活的那種性格。

**話題推測：** 舉例說明 AI 模擬測試中的自主與風險

---

## 00:11:00

<img src="jimainotebook_njvwszeWNZ0_keyframes/jimainotebook_njvwszeWNZ0_001100.jpg" alt="jimainotebook_njvwszeWNZ0_001100.jpg" width="640">

**逐字稿片段：** 那 AI 有沒有性格可以調？這裡回到第一部分。 Hinton 認為，AI 可以有情緒，只是沒有臉紅、 心跳這些身體反應。 他舉的是 Anthropic 今年4月的研究： 在 Claude 模型內部找到對應各種情緒的方向， 往「絕望」推一點， 模型比較常作弊和勒索；往「平靜」推一點，就變少。 Anthropic 把這叫做功能性情緒， 並寫明不代表模型真的有感覺；Hinton 則認為， 功能上它們已經有情緒了。 如果性格可以調，要調成什麼樣子？ Hinton 先問了一個問題：世界上有多少例子， 是一個比較聰明的東西， 被一個比較不聰明的東西管住？ 這種例子不多，但有一個很好的例子： So there aren't many examples, but there's one good example, 媽媽和嬰兒。 which is a mother and baby. 媽媽是主導的那一方，媽媽比較強大， And the mother's in charge, the mother's more powerful, 但嬰兒可以用哭來控制媽媽， but the baby can control the mother by crying. 媽媽也從中得到很多回報。 The mother also gets lots of rewards. 所以在這段關係裡，嬰兒是有一些控制力的， So the baby has some control in this relationship, 演化花了很大的工夫，才讓這件事成立。 and evolution put a lot of work into making that happen. 這就是我們想跟超級智慧聊天機器人建立的關係。 That's the kind of relationship we want with superintelligent chatbots. 媽媽比嬰兒強大得多，卻會被嬰兒的哭聲牽著走， 因為演化花了很長的時間，讓媽媽真心在乎嬰兒。 Hinton 的建議，是讓 AI 有類似的母性本能。 他希望我們跟超級智慧的關係是這樣：它更聰明、 更強大，但它在乎我們，比在乎自己更多。 這跟 LeCun 的想法相反。照 Hinton 的描述， LeCun 心中的 AI 是一個很聰明、 但老闆隨時可以開除的助理；Hinton 想要的， 是一個會照顧人類的媽媽。 李飛飛去年聽到這個說法時則認為， 這個框架不對，應該把人的尊嚴和自主放在中心。 那要怎麼訓練出在乎別人的 AI？

**話題推測：** 討論 AI 的性格調控與情感方向

---

## 00:12:43

<img src="jimainotebook_njvwszeWNZ0_keyframes/jimainotebook_njvwszeWNZ0_001243.jpg" alt="jimainotebook_njvwszeWNZ0_001243.jpg" width="640">

**逐字稿片段：** Hinton 舉了一個養雞的例子， 出處是美國普渡大學的育種實驗。 每一代只挑最會下蛋的那隻母雞繁殖， 得到的是最會搶食、 啄別人的雞；改成挑整籠下蛋最多的那一籠， 雞就會互相合作，籠內死亡率大幅下降。 Hinton 的意思是，訓練 AI 的獎勵，也應該獎勵合作， 而不是只獎勵自己拿到分數。 問題是，這件事很少人在做。問答時間 Hinton 估計， 研究經費幾乎都拿去讓 AI 更聰明， 只有大約 1% 用在讓它更善良；如果拿出 30%， 結果可能完全不同。他也坦白， 沒有人知道做不做得到；但如果明明有方法卻沒去找， 那才是真的瘋了。

**話題推測：** 舉普渡大學育種實驗說明如何訓練 AI 合作

---

## 00:13:22

<img src="jimainotebook_njvwszeWNZ0_keyframes/jimainotebook_njvwszeWNZ0_001322.jpg" alt="jimainotebook_njvwszeWNZ0_001322.jpg" width="640">

**逐字稿片段：** 回到這集的問題：我們做出來的 AI， 是不是一種外星生物？照 Hinton 的看法，是。 它懂的方式跟我們很像，但它不會死、可以複製， 分享知識遠遠快過我們。所以真正的問題， 是我們能不能在它比我們聰明之前， 讓它變成願意跟我們共處的那種。 之前 Alexandr Wang 那集談 AI 的智慧變便宜以後， 李飛飛和 Jeff Dean 那集談 AI 會不會一路加速。 Hinton 這場補上另一面：如果真的比我們聰明了， 它會不會在乎我們？最後想問你： 如果 AI 真的變得比人類聰明， 你希望它像一個隨時可以被開除的助理， 還是像一個真心照顧人類的媽媽？ 歡迎留言告訴我。我是 Jim，如果喜歡這集， 也可以訂閱 AI Notebook。我們下次見。

**話題推測：** 總結結語與觀眾互動問答

---
