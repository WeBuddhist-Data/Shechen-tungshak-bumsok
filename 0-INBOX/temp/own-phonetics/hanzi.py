"""Sound (as spelled by sounds.py) -> Traditional Chinese character(s), read in Mandarin. Chosen for this vault; not taken from any published phonetics."""
T = """bar 巴 bi 比 bor 波 chak 恰 chen 千 chik 吉 cho 秋 chok 秋 chom 瓊 chung 瓊 ché 切 chö 卻 dak 達 dang 當 den 滇 dha 達 di 迪 do 多 dra 札 drak 札 dram 詹 drang 章 drel 哲 dri 知 drip 知 dro 卓 drong 忠 drung 仲 du 杜 dza 匝 dzé 則 dé 德 dün 敦 ga 噶 gang 岡 gi 給 go 郭 gom 貢 gong 貢 gung 公 gyel 嘉 gyi 吉 gyé 傑 gé 格 jik 紀 jung 迥 jön 君 ka 喀 kang 康 kap 喀 kor 廓 ku 庫 kyen 謙 kyer 且 kyi 其 kyo 究 kyop 覺 kyé 界 kyö 卻 kyön 均 kün 昆 ké 克 la 拉 lang 朗 lha 喇 lhum 隆 lo 洛 lop 洛 lum 倫 lé 雷 ma 瑪 mé 梅 na 納 nai 奈 nam 南 nga 阿 ngen 恩 ngo 俄 ngön 恩 ni 尼 nya 尼亞 nyi 尼 nyön 年 né 內 nü 努 pa 巴 par 巴 po 波 pé 貝 pö 博 pön 本 pül 普 ra 惹 ran 然 ru 如 röl 若 sa 薩 sang 桑 sen 森 ser 瑟 sha 夏 shek 謝 shok 秀 shé 謝 si 斯 sil 斯 sir 斯 su 蘇 sum 松 sung 松 tam 丹 tar 塔 ten 典 tra 察 tré 折 trül 初 tsa 擦 tsam 贊 tsel 才 tsi 次 tso 措 tsung 聰 tsé 策 tsül 簇 tu 圖 tuk 突 tup 圖 té 德 tö 對 tön 敦 tül 都 u 烏 wa 哇 wo 沃 wé 威 wö 沃 yang 揚 yi 伊 yum 雍 yé 耶 yül 玉 zhel 協 zhi 希 zhir 希 zhuk 徐 zhé 協 zhön 勳 ü 于""".split()
T += """a 阿 ah 啊 bo 波 am 安 ar 阿 ba 巴 bak 巴 bam 班 bang 邦 bap 巴 ben 班 bha 巴 bho 玻 bik 畢 bim 賓 bu 布 buam 布安 bud 布 bum 崩 bup 布 bur 布 bé 貝 bö 博 bön 本 bü 布 bül 布
cha 洽 cham 羌 chang 昌 chap 恰 char 恰 cher 切 chi 企 chim 欽 chin 慶 ching 清 chip 其 chir 奇 chu 曲 chuam 曲安 chuk 曲 chup 曲 chur 曲 chön 群 chü 曲
da 達 dam 丹 dap 達 dar 達 dat 達 dek 德 del 得 deng 登 dep 得 der 得 dhar 達 dhi 迪 diang 迪昂 dik 迪 dil 迪 dir 迪 dok 多 dom 東 dong 東 dor 多 drar 札 drek 哲 dren 珍 dreng 正 drik 智 dril 智 drim 真 drin 珍 dring 貞 drok 卓 dru 珠 druk 竹 drup 竹 dré 哲 drö 卓 dröl 卓 drön 准 drü 珠 drül 珠 duang 杜昂 duk 篤 dum 敦 dung 東 dur 杜
dzam 贊 dzi 濟 dzin 津 dzok 作 dzu 祖 dzö 佐 dzün 尊 déam 德安 dö 堆 dön 敦 dü 度 dül 度
gak 嘎 gar 嘎 gek 格 gel 格 gem 根 gen 根 ger 格 gha 嘎 ging 京 gir 吉 gok 果 gor 果 gu 古 guk 古 gur 古 gya 嘉 gyang 江 gyen 堅 gyu 居 gyur 久 gyö 覺 gyü 居 gyün 君 gö 貴 göl 果 gön 袞 gü 古 gül 古 gün 袞
ha 哈 ho 霍 hor 霍 hrak 哈 hri 舍 hung 吽 hya 哈雅 hé 黑 ja 嘉 jak 嘉 jam 蔣 jang 江 jar 嘉 jer 傑 ji 吉 jin 津 jing 景 jna 加納 jo 究 jok 究 jom 炯 jong 炯 jor 究 juk 居 jé 傑 jö 覺 jöl 覺
kam 堪 kar 噶 kek 克 kel 格 kem 肯 ken 肯 keng 康 ki 奇 ko 廓 kom 孔 kop 廓 kum 昆 kur 庫 kya 迦 kyam 姜 kyang 強 kyap 嘉 kyil 吉 kyim 欽 kyong 瓊 kö 奎 köl 魁 kön 袞 kü 庫 kül 庫
lak 拉 lam 朗 lap 拉 lar 拉 lek 列 len 連 ler 列 lhak 拉 lhen 練 lho 洛 lhung 隆 lhé 列 lhö 略 lhün 倫 ling 林 lok 羅 lom 隆 long 隆 lor 洛 lu 魯 luk 路 lung 隆 lö 略 lön 倫 lü 呂 lün 倫
mak 瑪 man 曼 mang 芒 mar 瑪 men 門 mi 米 miam 米安 mik 米 min 敏 ming 明 mo 摩 mong 蒙 mor 摩 mu 木 muk 木 mö 密 mön 門 mün 門
nak 納 nang 囊 nar 納 nel 內 nen 念 ngak 阿 ngam 昂 ngang 昂 ngar 阿 ngel 額 ngor 俄 ngu 吳 ngur 吳 ngé 額 ngö 俄 no 諾 nong 農 nor 諾 nu 努 nup 努 nur 努 nyam 娘 nyel 涅 nyen 年 nyer 涅 nyik 尼 nyin 寧 nying 寧 nyok 紐 nyom 紐 nyong 紐 nyung 紐 nyur 紐 nyé 涅 nö 諾 nön 嫩 nün 嫩
o 沃 ok 沃 om 嗡 ong 翁 pak 帕 pam 旁 pang 龐 pap 帕 pel 貝 pen 彭 pet 呸 pok 波 pong 蓬 pop 波 por 波 pra 札 pu 普 pung 彭 pur 普 pün 彭
rak 惹 ram 然 rang 讓 rap 惹 ras 惹斯 rek 熱 rel 熱 ren 仁 rer 熱 ri 日 rik 日 rim 仁 rin 仁 ring 仁 ro 若 rong 榮 rum 榮 rung 榮 ré 熱 rü 如
sak 薩 sam 三 sar 薩 sek 塞 sel 色 sem 森 seng 僧 shak 夏 shan 香 shar 夏 sher 協 shi 希 shik 希 shin 欣 shing 興 shra 夏惹 shu 秀 shuk 秀 shö 雪 shü 旭 shül 旭 sim 辛 sin 辛 sip 西 so 索 sok 索 som 松 song 松 sor 索 suang 蘇昂 sé 色 sö 索 söl 梭 sön 孫 sün 孫
ta 他 tak 達 tang 唐 tap 達 tek 特 tel 特 tem 騰 teng 登 tep 特 ter 德 ti 帝 tik 帝 til 提 tim 廷 ting 定 tip 提 to 托 tok 托 tom 通 tong 東 top 托 tor 托 trak 察 tram 昌 trang 昌 trat 察 trel 徹 treng 稱 tri 赤 trik 赤 trim 沖 trin 欽 tro 綽 trok 綽 truk 楚 trung 沖 trö 綽
tsang 倉 tsap 擦 tsar 擦 tsek 策 tsem 岑 tsen 贊 tser 策 tsik 次 tsok 措 tsom 聰 tsop 措 tsor 措 tsuk 促 tsup 促 tsur 促 tsö 最 tsöl 最 tsön 尊 tsün 村 tun 敦 tung 通 töl 托 tü 圖 tün 屯 ut 烏
wam 汪 wang 旺 war 瓦 wen 溫 wön 溫 ya 雅 yak 雅 yan 揚 yap 雅 yar 雅 yel 耶 yen 嚴 yeng 揚 yer 耶 yin 音 ying 英 yo 約 yong 永 yu 宇 yuk 玉 yung 雍 yö 月 yön 元 yün 雲
za 薩 zak 薩 zang 桑 zap 薩 zar 薩 zer 色 zhak 夏 zhap 夏 zhen 賢 zheng 祥 zhik 希 zhin 信 zhing 興 zhom 雄 zhu 許 zhung 雄 zhöl 雪 zhü 許 zi 希 zik 席 zil 息 zin 辛 zir 息 zok 索 zuk 素 zung 松 zur 蘇 zé 色 zö 最 zöl 梭 é 誒 ö 沃 ön 溫 ül 玉""".split()
HAN = dict(zip(T[::2], T[1::2]))
