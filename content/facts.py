"""Fact cards, each with the sources it was checked against (they go into the video descriptions).
Checked 5 Nov 2026."""

S = dict(
    weekender=('Tokyo Weekender: Chūka soba and the Chinese roots of ramen',
               'https://www.tokyoweekender.com/art_and_culture/history/chuka-soba-ramen-chinese-history/'),
    soranews=("SoraNews24: Japan's first ramen restaurant reopens",
              'https://soranews24.com/2020/08/13/japans-first-ever-ramen-restaurant-which-closed-44-years-ago-is-reopening-this-fall/amp/'),
    hosomichi=('Wikipedia: Oku no Hosomichi', 'https://en.wikipedia.org/wiki/Oku_no_Hosomichi'),
    bashomuseum=('Bashō Memorial Museum, Iga: chronology', 'https://www.basho-bp.jp/en/?p=10'),
    kappa=('World History Encyclopedia: Kappa', 'https://www.worldhistory.org/Kappa/'),
    kappamaki=('Sushi-pedia: kappa', 'https://www.sushi-pedia.com/en/glossary/kappa'),
    kitsune=('Wikipedia: Kitsune', 'https://en.wikipedia.org/wiki/Kitsune'),
    musashi_b=('Britannica: Miyamoto Musashi', 'https://www.britannica.com/biography/Miyamoto-Musashi-Japanese-soldier-artist'),
    musashi_d=('Discovery UK: Sasaki Kojirō and Ganryū Island',
               'https://www.discoveryuk.com/mysteries/who-was-sasaki-kojiro-and-what-happened-at-ganryu-island/'),
    tanuki=('Wikipedia: Tanuki statue', 'https://en.wikipedia.org/wiki/Tanuki_statue'),
    hokusai=("Sotheby's: 21 facts about Katsushika Hokusai", 'https://www.sothebys.com/en/articles/21-facts-about-katsushika-hokusai'),
    tsukumogami=('Uncanny Japan: haunted artifacts (tsukumogami)', 'https://uncannyjapan.com/haunted-artifacts-tsukumogami/'),
    issun=('Wikipedia: Issun-bōshi', 'https://en.wikipedia.org/wiki/Issun-b%C5%8Dshi'),
    labor=('Wikipedia: Labor Thanksgiving Day', 'https://en.wikipedia.org/wiki/Labor_Thanksgiving_Day'),
    mitsukuni=('Wikipedia: Tokugawa Mitsukuni', 'https://en.wikipedia.org/wiki/Tokugawa_Mitsukuni'),
    eel=("Hiroko's Kitchen: Hiraga Gennai and the eel", 'https://hirokoskitchen.com/blogs/all/marketing-genius-hiraga-genna-unagi-eel'),
    elekiter=('IEEE Milestone: Elekiteru, first electrostatic generator in Japan, 1776',
              'https://ethw.org/Milestones:Elekiteru:_First_Electrostatic_Generator_in_Japan,_1776'),
    gennai=('Wikipedia: Hiraga Gennai', 'https://en.wikipedia.org/wiki/Hiraga_Gennai'),
    hachiko=('nippon.com: Hachikō, the faithful dog', 'https://www.nippon.com/en/japan-glances/jg00137/hachiko-the-faithful-dog.html'),
    urashima=('Wikipedia: Urashima Tarō', 'https://en.wikipedia.org/wiki/Urashima_Tar%C5%8D'),
    bamboo=('Wikipedia: The Tale of the Bamboo Cutter', 'https://en.wikipedia.org/wiki/The_Tale_of_the_Bamboo_Cutter'),
    tsukimi=('Sudachi: Tsukimi udon', 'https://sudachirecipes.com/tsukimi-udon'),
    raijin=('Wikipedia: Raijin', 'https://en.wikipedia.org/wiki/Raijin'),
    zashiki=('yokai.jp: Zashiki-warashi', 'https://yokai.jp/en/yokai/zashiki-warashi'),
    seimei=('Wikipedia: Abe no Seimei', 'https://en.wikipedia.org/wiki/Abe_no_Seimei'),
    ino=('Wikipedia: Inō Tadataka', 'https://en.wikipedia.org/wiki/In%C5%8D_Tadataka'),
    genji=('World History Encyclopedia: Tale of Genji', 'https://www.worldhistory.org/Tale_of_Genji/'),
    sei=('Wikipedia: Sei Shōnagon', 'https://en.wikipedia.org/wiki/Sei_Sh%C5%8Dnagon'),
    pillow=('Wikipedia: The Pillow Book', 'https://en.wikipedia.org/wiki/The_Pillow_Book'),
    notes=('Al Jazeera: Japan issues first new banknotes in 20 years',
           'https://www.aljazeera.com/economy/2024/7/3/japan-issues-first-new-banknotes-in-20-years'),
    notes2=('Japan Wonder Travel: the new Japanese banknotes', 'https://jw-webmagazine.com/tips/new-japanese-banknotes'),
    shibusawa=("nippon.com: Shibusawa Eiichi, Japan's moral capitalist", 'https://nippon.com/en/views/b07202'),
    tsuda=('Wikipedia: Tsuda Umeko', 'https://en.wikipedia.org/wiki/Tsuda_Umeko'),
    kitasato=('Wikipedia: Kitasato Shibasaburō', 'https://en.wikipedia.org/wiki/Kitasato_Shibasabur%C5%8D'),
    yuki=('yokai.jp: Yuki-onna', 'https://yokai.jp/en/yokai/yuki-onna'),
    kwaidan=('Wikipedia: Kwaidan', 'https://en.wikipedia.org/wiki/Kwaidan:_Stories_and_Studies_of_Strange_Things'),
    michizane=('Wikipedia: Sugawara no Michizane', 'https://en.wikipedia.org/wiki/Sugawara_no_Michizane'),
    dazaifu=('japan-guide: Dazaifu Tenmangū', 'https://japan-guide.com/e/e4851.html'),
    baku=('Onmark Productions: Baku', 'https://www.onmarkproductions.com/html/baku.html'),
    hanzo=('All That\'s Interesting: Hattori Hanzō', 'https://allthatsinteresting.com/hattori-hanzo'),
    ronin=('Wikipedia: Forty-seven rōnin', 'https://en.wikipedia.org/wiki/Forty-seven_r%C5%8Dnin'),
    kabuki=('Wikipedia: Kabuki', 'https://en.wikipedia.org/wiki/Kabuki'),
    commontest=('Wikipedia: Common Test for University Admissions',
                'https://en.wikipedia.org/wiki/Common_Test_for_University_Admissions'),
    noren=('Japan Experience: Noren curtains', 'https://www.japan-experience.com/plan-your-trip/to-know/understanding-japan/noren'),
)


def F(title, body, *src):
    return dict(title=title, body=body, sources=[S[s] for s in src])


FACTS = {
    # Episode 1
    'noren': F('暖簾  NOREN · open for business',
               'A shop hangs its noren curtain over the door when it opens and takes it inside when it closes. '
               'It doubles as a sign: most carry the shop\'s name or crest.', 'noren'),
    'kitsune_udon': F('きつねうどん  KITSUNE UDON · fox noodles',
                      'Fried tofu (aburaage) has long been offered to foxes at Inari shrines, so in folklore foxes love it. '
                      'Noodles topped with it are called kitsune: fox.', 'kitsune'),
    'basho_journey': F('松尾芭蕉  MATSUO BASHŌ · poet, 1644–1694',
                       'In spring 1689 Bashō left Edo (now Tokyo) with his companion Sora. They walked about 2,400 km '
                       'in some 150 days: the journey of Oku no Hosomichi, The Narrow Road to the Deep North.', 'hosomichi'),
    'ramen_1910': F('ラーメン  RAMEN · a newcomer',
                    'Ramen grew out of the Chinese noodle soups of Japan\'s port towns. Rairaiken, usually called the '
                    'first ramen shop, opened in Asakusa, Tokyo, in 1910, with cooks from Yokohama\'s Chinatown.',
                    'weekender', 'soranews'),
    'old_pond': F('古池や  THE OLD POND · 1686',
                  'Furuike ya / kawazu tobikomu / mizu no oto: "an old pond / a frog jumps in / the sound of water." '
                  'Bashō wrote it in 1686. It may be the best-known haiku of all.', 'bashomuseum'),
    'kappa_dish': F('河童  KAPPA · the dish on its head',
                    'A kappa keeps water in a dish on top of its head. If the water spills, it loses its strength '
                    'until the dish is refilled. Kappa are so polite that if you bow, they bow back... and spill it.', 'kappa'),
    'kappamaki': F('かっぱ巻き  KAPPAMAKI',
                   'Kappa are famous for loving cucumbers. That\'s the usual reason given for calling a cucumber '
                   'sushi roll kappamaki, though nobody knows exactly when the name stuck.', 'kappa', 'kappamaki'),
    # Episode 2
    'musashi_duel': F('宮本武蔵  MIYAMOTO MUSASHI · 1584–1645',
                      'In 1612 Musashi fought Sasaki Kojirō on Ganryūjima, a tiny island. The famous telling says he '
                      'arrived hours late, with a wooden sword he had carved from a boat\'s oar. Accounts differ on '
                      'almost everything.', 'musashi_b', 'musashi_d'),
    'musashi_book': F('五輪書  THE BOOK OF FIVE RINGS',
                      'Late in life Musashi wrote down his strategy in The Book of Five Rings, still read today. He was '
                      'also a fine ink painter: his shrike perched in a dead tree is one of his best-known works.', 'musashi_b'),
    'tanuki_real': F('狸  TANUKI · a real animal',
                     'The tanuki is the Japanese raccoon dog, a wild member of the dog family. In folklore it\'s a '
                     'shapeshifter; in the tale Bunbuku Chagama, a tanuki turns itself into a tea kettle.', 'tanuki'),
    'tanuki_statue': F('信楽焼の狸  THE LUCKY TANUKI',
                       'Pottery tanuki from the town of Shigaraki stand outside shops and inns all over Japan for luck '
                       'and prosperity: straw hat against bad weather, a sake flask, a big round belly.', 'tanuki'),
    'kitsune_100': F('狐  KITSUNE · foxes and their tails',
                     'In Japanese folklore, the more tails a fox has, the older and wiser it is. Some tales say a fox '
                     'grows another tail only after living 100 years, and learns to take human form at about that age.',
                     'kitsune'),
    # Episode 3
    'hokusai_moves': F('葛飾北斎  KATSUSHIKA HOKUSAI · 1760–1849',
                       'Hokusai moved house about 93 times, reportedly because he hated cleaning, and used at least 30 '
                       'names. In his seventies he called himself Gakyō Rōjin: "the old man mad about painting".', 'hokusai'),
    'great_wave': F('神奈川沖浪裏  THE GREAT WAVE',
                    'The Great Wave belongs to Thirty-Six Views of Mount Fuji, a series Hokusai began around 1830, in '
                    'his seventies. He hoped his best work would come at 110. He died at 88.', 'hokusai'),
    'tsukumogami': F('付喪神  TSUKUMOGAMI · things that come alive',
                     'In folklore, an object that reaches its hundredth birthday can gain a soul. The kasa-obake is an '
                     'old paper umbrella with one big eye, a long tongue and one hairy leg. Mostly it likes to startle '
                     'people.', 'tsukumogami'),
    'issun': F('一寸法師  ISSUN-BŌSHI · the inch-high samurai',
               'In this old tale a boy one inch tall sets off for the capital in a bowl, paddling with a chopstick, '
               'with a needle for a sword. He beats an oni, and its magic mallet makes him full size.', 'issun'),
    # Episode 4
    'labor_day': F('勤労感謝の日  LABOUR THANKSGIVING DAY · 23 November',
                   'Japan\'s day for thanking workers got its modern name in 1948. It grew out of Niiname-sai, an '
                   'ancient festival of thanks for the harvest.', 'labor'),
    'mitsukuni_ramen': F('徳川光圀  TOKUGAWA MITSUKUNI · 1628–1701',
                         'The lord of Mito is often called one of the first people in Japan to eat ramen. Historians '
                         'are doubtful: noodles were served in Kyoto as early as 1488, and ramen as we know it took '
                         'shape around 1910.', 'mitsukuni', 'weekender'),
    'mito_komon': F('水戸黄門  MITO KŌMON',
                    'On television, Mitsukuni roams Japan in disguise, punishing crooked officials; the series Mito '
                    'Kōmon ran from 1969 to 2011. The real lord gathered scholars to write a huge history of Japan, '
                    'the Dai Nihonshi.', 'mitsukuni'),
    'gennai_eel': F('平賀源内  HIRAGA GENNAI · about 1729–1780',
                    'Legend says an eel shop asked Gennai how to sell eel in summer, and he suggested a sign: today '
                    'is the Day of the Ox. Japan still eats eel on that day. Whether he really did, nobody knows.',
                    'eel', 'gennai'),
    'elekiter': F('エレキテル  THE ELEKITER · 1776',
                  'Gennai spent years rebuilding a broken Dutch electrostatic generator and showed it off in 1776: the '
                  'first in Japan. People came to see the sparks, and it was used as a medical device.', 'elekiter'),
    # Episode 5
    'hachiko': F('ハチ公  HACHIKŌ · 1923–1935',
                 'Every evening Hachikō met his owner, Professor Ueno Hidesaburō, at Shibuya Station. Ueno died in May '
                 '1925. Hachikō kept coming back to the station, morning and evening, for almost ten years.', 'hachiko'),
    'hachiko_statue': F('ハチ公像  THE STATUE',
                        'A bronze statue of Hachikō was put up at Shibuya Station in 1934, while he was still alive. '
                        'It was melted down during the war and rebuilt about three years after it ended.', 'hachiko'),
    'urashima': F('浦島太郎  URASHIMA TARŌ',
                  'A fisherman rescues a turtle and visits the Dragon Palace under the sea. In the version children '
                  'learn today he stays three days; back home, about 300 years have passed. Older versions say 700.',
                  'urashima'),
    'urashima_box': F('玉手箱  THE BOX',
                      'The princess gives him a box and warns him never to open it. He opens it, white smoke pours out, '
                      'and he is suddenly old. An early form of the tale is in the Nihon Shoki, under the year 478.',
                      'urashima'),
    # Episode 6
    'kaguya': F('かぐや姫  THE TALE OF THE BAMBOO CUTTER',
                'Written in the 9th or 10th century, the oldest surviving Japanese monogatari. An old man finds a tiny '
                'girl in a shining bamboo stalk. She sets her five suitors impossible tasks, then returns to the Moon.',
                'bamboo'),
    'fuji_elixir': F('富士山  MOUNT FUJI',
                     'Before she leaves, Kaguya-hime sends the Emperor an elixir of immortality. He has it burned on the '
                     'highest mountain. Legend links the name Fuji to "immortal", and says the smoke still rises.', 'bamboo'),
    'raijin': F('雷神  RAIJIN · god of thunder',
                'Raijin beats a ring of taiko drums to make thunder. Some Japanese parents tell their children to hide '
                'their belly buttons in a thunderstorm, or Raijin will take them.', 'raijin'),
    'zashiki': F('座敷童子  ZASHIKI-WARASHI',
                 'A child spirit from northern Japan. In Tales of Tōno (1910), a house where one lives enjoys good '
                 'fortune, and when it leaves, the family\'s luck can fail. Not everyone in the house can see it.',
                 'zashiki'),
    # Episode 7
    'seimei': F('安倍晴明  ABE NO SEIMEI · 921–1005',
                'The most famous onmyōji, a court diviner and astrologer of the Heian era. Legend says his mother, '
                'Kuzunoha, was a fox. A shrine was built at his home in Kyoto in 1007; its symbol is his five-pointed star.',
                'seimei'),
    'ino': F('伊能忠敬  INŌ TADATAKA · 1745–1818',
             'A sake brewer and rice merchant who retired at 49 and began surveying Japan at about 55. He walked some '
             '35,000 km in 17 years, mostly counting his steps. His team finished his map in 1821, after his death.',
             'ino'),
    # Episode 8
    'genji': F('源氏物語  THE TALE OF GENJI',
               'Murasaki Shikibu wrote it at the Heian court in the early 1000s, while serving Empress Shōshi. Its 54 '
               'chapters follow the life and loves of Prince Genji. It is often called the world\'s first novel.', 'genji'),
    'pillow_book': F('枕草子  THE PILLOW BOOK',
                     'Sei Shōnagon served Empress Teishi from about 993. Her Pillow Book is full of observations, '
                     'gossip and lists, such as "Hateful Things". It was probably finished between 1001 and 1010.',
                     'sei', 'pillow'),
    'rivals': F('ライバル?  RIVALS?',
                'Murasaki served Empress Shōshi; Sei had served her rival, Empress Teishi. In her diary Murasaki wrote '
                'scathingly about Sei, while granting her talent.', 'sei'),
    # Episode 9
    'new_notes': F('新紙幣  NEW BANKNOTES · 3 July 2024',
                   'Japan\'s first new banknotes in 20 years have 3D hologram portraits that turn as you tilt them: '
                   'Shibusawa Eiichi on the 10,000 yen, Tsuda Umeko on the 5,000, Kitasato Shibasaburō on the 1,000.',
                   'notes', 'notes2'),
    'shibusawa': F('渋沢栄一  SHIBUSAWA EIICHI · 1840–1931',
                   'Called the father of Japanese capitalism. He helped found and run roughly 500 companies, among them '
                   'the First National Bank, and worked with about 600 charities and social causes.', 'shibusawa'),
    'tsuda': F('津田梅子  TSUDA UMEKO · 1864–1929',
               'At six she sailed to America in 1871, the youngest member of the Iwakura Mission, and studied there '
               'until she was 18. In 1900 she founded a school for women in Tokyo: today\'s Tsuda University.', 'tsuda'),
    'kitasato': F('北里柴三郎  KITASATO SHIBASABURŌ · 1853–1931',
                  'In 1889 he was the first to grow the tetanus bacillus in pure culture; in 1890, with Emil von Behring, '
                  'he developed serum therapy. In 1894 in Hong Kong he identified the plague bacterium; Alexandre '
                  'Yersin found it days later, and the credit is still debated.', 'kitasato'),
    # Episode 10
    'yuki': F('雪女  YUKI-ONNA · the snow woman',
              'A woman all in white who appears on snowy nights. Lafcadio Hearn\'s book Kwaidan (1904) made her famous '
              'abroad; a tale from 1685 already describes skin "so white it seems transparent".', 'yuki', 'kwaidan'),
    'michizane': F('菅原道真  SUGAWARA NO MICHIZANE · 845–903',
                   'A great scholar, exiled to Dazaifu in 901. After his death he was honoured as Tenjin and became '
                   'the god of learning. Students still pray at his shrines before entrance exams.', 'michizane', 'dazaifu'),
    'tobiume': F('飛梅  THE FLYING PLUM',
                 'Michizane loved plum trees. Before leaving Kyoto he wrote a poem to his own: when the east wind blows, '
                 'send me your scent. Legend says the tree flew after him to Dazaifu.', 'michizane', 'dazaifu'),
    'common_test': F('共通テスト  THE COMMON TEST',
                     'Japan\'s national university entrance exam is held over a weekend every January. For many '
                     'students, autumn and winter are cram season.', 'commontest'),
    # Episode 11
    'baku': F('獏  BAKU · the dream eater',
              'It has an elephant\'s trunk, a rhinoceros\'s eyes, an ox\'s tail and a tiger\'s paws, and it eats bad '
              'dreams. People put pictures of the baku under their pillows, above all for the first dream of the New Year.',
              'baku'),
    'hanzo': F('服部半蔵  HATTORI HANZŌ · 1542–1596',
               'Pop culture made him the ultimate ninja. He was a samurai commander of Tokugawa Ieyasu, nicknamed '
               '"Demon Hanzō". Hanzōmon gate at the Imperial Palace and Tokyo\'s Hanzōmon subway line are named after him.',
               'hanzo'),
    # Episode 12
    'ronin': F('四十七士  THE 47 RŌNIN',
               'In 1703 (31 January by today\'s calendar) 47 masterless samurai led by Ōishi Kuranosuke avenged their '
               'lord. To fool spies, Ōishi had pretended to live a careless life. Japan remembers them every 14 December.',
               'ronin'),
    'chushingura': F('忠臣蔵  CHŪSHINGURA',
                     'Their story became Chūshingura, retold on stage and screen ever since. They are buried together at '
                     'Sengaku-ji temple in Tokyo, which holds a festival for them on 14 December.', 'ronin'),
    'okuni': F('出雲阿国  IZUMO NO OKUNI · kabuki begins',
               'In 1603 Okuni and her troupe began dancing a bold new kind of show on the dry riverbed of Kyoto\'s Kamo '
               'River. It became kabuki. In 1629 women were banned from the kabuki stage; it has been all-male since.',
               'kabuki'),
}

# ------------------------------------------------------------------ Season 2 · Snowy Nights (checked 7 Dec 2026)
# In Season 2 the facts go in the Shorts' descriptions only (the Shorts end on their last line).
S.update(
    fujin_kyohaku=('Kyoto National Museum: Wind God and Thunder God Screens',
                   'https://www.kyohaku.go.jp/eng/collection/meihin/kinsei/item10'),
    fujin_freer=('National Museum of Asian Art: The Gods of Wind and Thunder',
                 'https://www.freersackler.si.edu/exhibition/the-gods-of-wind-and-thunder/'),
    tempura_wiki=('Wikipedia: Tempura', 'https://en.wikipedia.org/wiki/Tempura'),
    tempura_brit=('Britannica: tempura', 'https://www.britannica.com/topic/tempura'),
    adams_brit=('Britannica: William Adams', 'https://www.britannica.com/print/article/5198'),
    adams_je=('Japan Experience: William Adams, the first Englishman to reach Japan',
              'https://japan-experience.com/plan-your-trip/to-know/japanese-history/williams-adams'),
    noppera_wiki=('Wikipedia: Noppera-bō', 'https://en.wikipedia.org/wiki/Noppera-b%C5%8D'),
    mujina=('Lafcadio Hearn, Kwaidan (1904): "Mujina"', 'https://sacred-texts.com/shi/kwaidan/kwai22.htm'),
    ando_nippon=('nippon.com: Andō Momofuku, an inventor who used his noodle',
                 'https://www.nippon.com/en/views/b07206/ando-momofuku-an-inventor-who-used-his-noodle-to-change-global-food-culture.html'),
    ando_nissin=('Nissin Foods: our founder', 'https://www.nissin.com/en_jp/about/founder/'),
    tengu_wiki=('Wikipedia: Tengu', 'https://en.wikipedia.org/wiki/Tengu'),
    tsukemen_wiki=('Wikipedia: Tsukemen', 'https://en.wikipedia.org/wiki/Tsukemen'),
    okiku_wiki=('Wikipedia: Banchō Sarayashiki', 'https://en.wikipedia.org/wiki/Banch%C5%8D_Sarayashiki'),
    cat_wiki=('Wikipedia: Cat (zodiac)', 'https://en.wikipedia.org/wiki/Cat_(zodiac)'),
    rat_postcard=('Old Tokyo: "Year of the Rat" New Year postcard, 1936',
                  'https://www.oldtokyo.com/year-of-the-rat-new-years-postcard-1936/'),
    nekomanma=('South China Morning Post: neko manma', 'https://www.scmp.com/lifestyle/food-wine/article/1034926/legends-neko-manma'),
    kibi=('Wikipedia: Kibi dango (millet dumpling)', 'https://en.wikipedia.org/wiki/Kibi_dango_(millet_dumpling)'),
    momotaro_hlj=('Highlighting Japan: Momotaro', 'https://gov-online.go.jp/eng/publicity/book/hlj/html/201406/201406_09_en.html'),
    amaterasu=('nippon.com: The Sun Goddess Amaterasu and the Cave of Heaven',
               'https://www.nippon.com/en/japan-topics/b11203/the-sun-goddess-amaterasu-and-the-cave-of-heaven.html'),
    toji=("nippon.com: Japan's 24 solar terms, Tōji", 'https://www.nippon.com/en/japan-topics/b09723/'),
    ieyasu_tw=('Tokyo Weekender: Tokugawa Ieyasu, rumours and legends',
               'https://www.tokyoweekender.com/art_and_culture/history/tokugawa-ieyasu-rumors-and-legends/'),
    ieyasu_brit=('Britannica: Tokugawa Ieyasu', 'https://www.britannica.com/biography/Tokugawa-Ieyasu'),
    kfc=('Smithsonian: Why Japan is obsessed with Kentucky Fried Chicken on Christmas',
         'https://www.smithsonianmag.com/arts-culture/why-japan-is-obsessed-with-kentucky-fried-chicken-on-christmas-1-161666960'),
    xmas_cake=('Time Out Tokyo: How does Japan celebrate Christmas?',
               'https://www.timeout.com/tokyo/things-to-do/tokyo-q-a-how-does-japan-celebrate-christmas'),
    raiden_wiki=('Wikipedia: Raiden Tameemon', 'https://en.wikipedia.org/wiki/Raiden_Tameemon'),
    raiden_gwr=('Guinness World Records: most bouts won, sumo (ōzeki)',
                'https://www.guinnessworldrecords.com/world-records/75233-most-bouts-won-sumo-wrestling-ozeki'),
    chanko=('Wikipedia: Chankonabe', 'https://en.wikipedia.org/wiki/Chankonabe'),
    tsuru_wiki=('Wikipedia: Tsuru no Ongaeshi', 'https://en.wikipedia.org/wiki/Tsuru_no_Ongaeshi'),
    tsuru_nippon=('nippon.com: The Grateful Crane', 'https://www.nippon.com/en/japan-topics/b09204/the-grateful-crane.html'),
    moon_rabbit=('nippon.com: Tsukimi, enjoying the autumn moon', 'https://www.nippon.com/en/articles/-/19547'),
    moon_jaxa=('JAXA ISAS: When did the Japanese moon rabbit begin to pound rice cake?',
               'https://www.isas.jaxa.jp/home/research-portal/en/gateway/2022/0203'),
    mochitsuki=('Kids Web Japan: Mochi-tsuki', 'https://web-japan.org/kidsweb/explore/calendar/december/mochitsuki.html'),
    hearn_brit=('Britannica: Lafcadio Hearn', 'https://www.britannica.com/biography/Lafcadio-Hearn'),
    hearn_nippon=('nippon.com: Lafcadio Hearn', 'https://www.nippon.com/en/articles/print/12693'),
    orochi_wiki=('Wikipedia: Yamata no Orochi', 'https://en.wikipedia.org/wiki/Yamata_no_Orochi'),
    orochi_eos=('Kokugakuin, Encyclopedia of Shinto: Yamata no orochi', 'https://d-museum.kokugakuin.ac.jp/eos/detail/?id=9729'),
    jizo=('Wikipedia: Kasa Jizō', 'https://en.wikipedia.org/wiki/Kasa_Jiz%C5%8D'),
    toshikoshi=('Wikipedia: Toshikoshi soba', 'https://en.wikipedia.org/wiki/Toshikoshi_soba'),
    toshigami=('Wikipedia: Toshigami', 'https://en.wikipedia.org/wiki/Toshigami'),
    toshigami_hlj=('Highlighting Japan: New Year decorations',
                   'https://gov-online.go.jp/eng/publicity/book/hlj/html/202302/202302_01_en.html'),
    hatsuyume=('Wikipedia: Hatsuyume', 'https://en.wikipedia.org/wiki/Hatsuyume'),
    yomeiri=('Wikipedia: Kitsune no yomeiri', 'https://en.wikipedia.org/wiki/Kitsune_no_yomeiri'),
    hachikazuki=('Wikipedia: Hachikazuki', 'https://en.wikipedia.org/wiki/Hachikazuki'),
    hachikazuki_hy=('Hyogo Prefectural Museum of History: Hachikazuki',
                    'https://www.hyogo-c.ed.jp/~rekihaku-bo/historystation/digital-exhibitions/ebanashi/ka0001_en.html'),
    masamune=('Wikipedia: Date Masamune', 'https://en.wikipedia.org/wiki/Date_Masamune'),
    konpeito=('Wikiwand: Konpeitō', 'https://www.wikiwand.com/en/articles/Konpeito'),
    frois=('Wikipedia: Luís Fróis', 'https://en.wikipedia.org/wiki/Lu%C3%ADs_Fr%C3%B3is'),
    nanakusa=('nippon.com: Seven herbs for the New Year', 'https://www.nippon.com/en/japan-data/h01205/'),
    hotei_brit=('Britannica: Hotei', 'https://www.britannica.com/topic/Hotei'),
    hotei_umma=('University of Michigan Museum of Art: Hotei', 'https://umma.umich.edu/objects/hotei-1965-1-157'),
    rokuro_wiki=('Wikipedia: Rokurokubi', 'https://en.wikipedia.org/wiki/Rokurokubi'),
    rokuro_nippon=('nippon.com: Rokurokubi, long necks and flying heads', 'https://www.nippon.com/en/articles/-/14020'),
    hanasaka=('Wikipedia: Hanasaka Jiisan', 'https://en.wikipedia.org/wiki/Hanasaka_Jiisan'),
    sakura_saku=('SoraNews24: "Sakura saku" and passing your exams',
                 'https://soranews24.com/2026/04/07/new-japanese-kitkats-come-in-sakura-flavour-with-poetic-symbolism-for-success/'),
    ebisu_nippon=('nippon.com: Tōka Ebisu', 'https://www.nippon.com/en/articles/-/14036'),
    ebisu_osaka=('Osaka Info: Tōka Ebisu at Imamiya Ebisu Shrine', 'https://osaka-info.jp/en/event/imamiyaebisu-tokaebisu/'),
)

FACTS.update({
    'fujin': F('風神  FŪJIN · god of wind',
               'Fūjin carries the winds in a bag over his shoulders, as Raijin carries his ring of drums. Their most famous '
               'portrait is a pair of folding screens by Tawaraya Sōtatsu (early 17th century), a National Treasure from '
               'Kennin-ji temple in Kyoto.', 'fujin_kyohaku', 'fujin_freer'),
    'adams': F('三浦按針  WILLIAM ADAMS · navigator, 1564–1620',
               'Adams reached Japan in April 1600 on the Dutch ship Liefde. Tokugawa Ieyasu made him a hatamoto, a '
               'bannerman, with an estate at Miura: hence his Japanese name, Miura Anjin, "the pilot of Miura". His life '
               'inspired James Clavell\'s novel Shōgun (1975).', 'adams_brit', 'adams_je'),
    'tempura_portugal': F('天ぷら  TEMPURA · from Portugal',
                          'Frying food in a batter of flour came to Japan with Portuguese missionaries and traders in the '
                          '16th century, first in Nagasaki. Later it became a street food of Edo (Tokyo).',
                          'tempura_wiki', 'tempura_brit'),
    'noppera': F('のっぺらぼう  NOPPERABŌ · the faceless ghost',
                 'In Lafcadio Hearn\'s "Mujina" (Kwaidan, 1904), a man meets a woman with no face on the Akasaka road at '
                 'night and runs to a soba seller\'s lantern for help. The soba seller wipes his own face blank.',
                 'noppera_wiki', 'mujina'),
    'ando': F('安藤百福  ANDŌ MOMOFUKU · inventor, 1910–2007',
              'Working in a shed behind his house in Ikeda, Osaka, Andō created Chicken Ramen, the first instant '
              'noodles, launched on 25 August 1958. Cup Noodle followed in 1971.', 'ando_nippon', 'ando_nissin'),
    'tengu': F('天狗  TENGU · mountain yōkai',
               'Tengu began as bird-like demons; the long nose seems to have appeared in the 14th century. They are shown '
               'with red faces, dressed as yamabushi mountain ascetics, holding a fan of feathers.', 'tengu_wiki'),
    'tsukemen': F('つけ麺  TSUKEMEN · dipping noodles',
                  'Yamagishi Kazuo put noodles with the soup on the side on the menu of his Tokyo ramen shop, Taishōken, '
                  'in 1961, as "special morisoba". Today it is called tsukemen.', 'tsukemen_wiki'),
    'okiku': F('お菊  OKIKU · Banchō Sarayashiki',
               'In the "Plate Mansion" ghost story, the maid Okiku is blamed for losing one of ten precious plates and ends '
               'up in a well. Every night her ghost counts the plates, one to nine, and shrieks at the missing tenth.',
               'okiku_wiki'),
    'zodiac_cat': F('猫  THE CAT · not in the zodiac',
                    'In the Japanese telling, the cat asked the rat which day to come to the god\'s New Year gathering, '
                    'and the rat gave the wrong day. The cat arrived a day late and missed the zodiac. That, the story '
                    'says, is why cats chase rats.', 'cat_wiki', 'rat_postcard'),
    'nekomanma': F('猫まんま  NEKO MANMA · cat rice',
                   'Rice topped with bonito flakes and a little soy sauce, named after the leftovers people once fed their '
                   'cats.', 'nekomanma'),
    'momotaro': F('桃太郎  MOMOTARŌ · the Peach Boy',
                  'On his way to fight the ogres of Onigashima, Momotarō wins over a dog, a monkey and a pheasant by '
                  'sharing his kibi dango, millet dumplings. Okayama, the old Kibi Province, claims him as its own.',
                  'kibi', 'momotaro_hlj'),
    'amaterasu': F('天照大神  AMATERASU · the sun goddess',
                   'In the Kojiki (712), Amaterasu shuts herself in the cave Ama-no-Iwato and heaven and earth go dark, '
                   'until the other gods lure her out with a party, a mirror and a dance.', 'amaterasu'),
    'toji': F('冬至  TŌJI · the winter solstice',
              'On the shortest day, around 22 December, many people in Japan eat kabocha squash and float whole yuzu '
              'fruit in the bath, to stay well through the winter.', 'toji'),
    'ieyasu_tempura': F('徳川家康  TOKUGAWA IEYASU · shōgun, 1543–1616',
                        'Ieyasu, the real man behind Toranaga in Shōgun, fell ill in early 1616 soon after a meal of sea '
                        'bream tempura, and died that June. Historians think a stomach illness was the true cause, but the '
                        'tempura legend stuck.', 'ieyasu_tw', 'ieyasu_brit'),
    'kfc_christmas': F('クリスマス  CHRISTMAS IN JAPAN · fried chicken',
                       'Since KFC\'s "Kentucky for Christmas!" campaign of 1974, fried chicken has been Japan\'s favourite '
                       'Christmas dinner, followed by a strawberry shortcake.', 'kfc', 'xmas_cake'),
    'space_ram': F('スペース・ラム  SPACE RAM · ramen in orbit',
                   'Instant ramen made for weightlessness, with a thickened soup that stays put, flew on the space shuttle '
                   'Discovery in July 2005 with the Japanese astronaut Noguchi Sōichi.', 'ando_nippon'),
    'raiden': F('雷電爲右衛門  RAIDEN TAMEEMON · sumo, 1767–1825',
                'In 21 years at the top, Raiden won 254 bouts and lost 10: about 96%, the best record in sumo history. He '
                'was never made yokozuna.', 'raiden_wiki', 'raiden_gwr'),
    'chanko': F('ちゃんこ鍋  CHANKO NABE · sumo stew',
                'The one-pot stew sumo wrestlers eat in large amounts, with plenty of rice, to put on weight.', 'chanko'),
    'tsuru': F('鶴の恩返し  THE GRATEFUL CRANE',
               'A crane saved by a poor man comes back as a young woman and weaves wonderful cloth, asking that no one '
               'ever watch her at the loom. When he looks, he sees a crane plucking its own feathers, and she flies away.',
               'tsuru_wiki', 'tsuru_nippon'),
    'moon_rabbit': F('月の兎  THE MOON RABBIT',
                     'Where others see a face in the Moon, Japan sees a rabbit pounding mochi; the full moon, mochizuki, '
                     'even sounds like mochi-tsuki, pounding rice cakes. New Year mochi is pounded at the end of December.',
                     'moon_rabbit', 'moon_jaxa', 'mochitsuki'),
    'hearn': F('小泉八雲  LAFCADIO HEARN · writer, 1850–1904',
               'Hearn arrived in Japan in 1890, taught in Matsue, married Koizumi Setsu and became a Japanese citizen as '
               'Koizumi Yakumo. His Kwaidan (1904) brought Yuki-onna and Mimi-nashi Hōichi to readers of English.',
               'hearn_brit', 'hearn_nippon'),
    'orochi': F('八岐大蛇  YAMATA NO OROCHI',
                'The eight-headed, eight-tailed serpent of the Kojiki. The god Susanoo set out eight vats of strong sake; '
                'each head drank one and the serpent fell asleep. In its tail he found the sword Kusanagi, one of Japan\'s '
                'three imperial treasures.', 'orochi_wiki', 'orochi_eos'),
    'kasa_jizo': F('笠地蔵  KASA JIZŌ · the straw-hat statues',
                   'On New Year\'s Eve a poor old man who could not sell his straw hats puts them on six snowy Jizō '
                   'statues by the road. That night the statues bring rice cakes and food to his door.', 'jizo'),
    'toshikoshi': F('年越しそば  TOSHIKOSHI SOBA · New Year\'s Eve noodles',
                    'Soba eaten on 31 December: the long noodles stand for a long life.', 'toshikoshi'),
    'toshigami': F('年神  TOSHIGAMI · the god of the New Year',
                   'Toshigami is believed to visit every home at the New Year. Kadomatsu pine decorations mark the door for '
                   'him, and kagami mochi rice cakes began as offerings to him.', 'toshigami', 'toshigami_hlj'),
    'hatsuyume': F('初夢  HATSUYUME · the first dream',
                   'The first dream of the year tells your luck. Best is Mount Fuji, then a hawk, then an eggplant: '
                   '"ichi Fuji, ni taka, san nasubi", a saying from the early Edo period.', 'hatsuyume'),
    'yomeiri': F('狐の嫁入り  KITSUNE NO YOMEIRI · the fox\'s wedding',
                 'Rain falling from a sunny sky is called a fox\'s wedding in much of Japan.', 'yomeiri'),
    'hachikazuki': F('鉢かづき  HACHIKAZUKI · the bowl-bearer princess',
                     'In this medieval tale a dying mother places a bowl on her daughter\'s head, and it will not come '
                     'off. It finally falls at her wedding, full of jewels and treasure.', 'hachikazuki', 'hachikazuki_hy'),
    'masamune': F('伊達政宗  DATE MASAMUNE · 1567–1636',
                  'The lord of Sendai lost an eye as a child and was called Dokuganryū, the One-Eyed Dragon. His helmet '
                  'carries a great golden crescent moon.', 'masamune'),
    'konpeito': F('金平糖  KONPEITŌ · from Portugal',
                  'In 1569 the Portuguese Jesuit Luís Fróis met Oda Nobunaga in Kyoto and gave him a glass flask of '
                  'confeitos, sugar sweets. That is where the name konpeitō comes from.', 'konpeito', 'frois'),
    'nanakusa': F('七草粥  NANAKUSA-GAYU · 7 January',
                  'On 7 January people eat rice porridge with the seven herbs of spring, for good health and to rest the '
                  'stomach after the New Year feasts.', 'nanakusa'),
    'hotei': F('布袋  HOTEI · one of the Seven Lucky Gods',
               'The laughing monk with the big belly and the big cloth sack is one of the Shichifukujin, the Seven Lucky '
               'Gods. His name means "cloth sack".', 'hotei_brit', 'hotei_umma'),
    'rokurokubi': F('ろくろ首  ROKUROKUBI · the long neck',
                    'A yōkai who looks like an ordinary woman, until her neck stretches and her head wanders off. Tales of '
                    'them became popular in the Edo period.', 'rokuro_wiki', 'rokuro_nippon'),
    'hanasaka': F('花咲か爺さん  HANASAKA JIISAN · the old man who made the trees bloom',
                  'In this folk tale a kind old man scatters ashes on withered cherry trees, and they burst into bloom in '
                  'the middle of winter.', 'hanasaka'),
    'sakura_saku': F('サクラサク  SAKURA SAKU · cherry blossoms bloom',
                     'Students far from their university once got their entrance exam results by telegram: "sakura saku", '
                     'the cherry blossoms bloom, meant they had passed.', 'sakura_saku'),
    'ebisu': F('恵比寿  EBISU · god of fishermen and shopkeepers',
               'One of the Seven Lucky Gods, Ebisu carries a fishing rod and a sea bream. His festival, Tōka Ebisu, runs '
               'from 9 to 11 January, when shopkeepers pray for a good year of business.', 'ebisu_nippon', 'ebisu_osaka'),
})
