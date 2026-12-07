"""Season 2 · Snowy Nights (Mon 14 Dec 2026 - Sun 10 Jan 2027): 28 Shorts, no episodes.

Decided 7 Dec 2026 from the Season 1 numbers: the episodes got 0-10 views each and the "More in the full episode"
end card sent nobody to them, while the Kaguya-hime Short (a famous character, an impossible order, a real dish as
the answer, 21 s to its last line) got 650 views in 16 hours, 57.8% watched and 2 subscribers. So every Season 2
Short is one visitor with one impossible order, answered with a real dish (or a real tradition), and ends on its
payoff line under the end card "NEXT VISITOR · TOMORROW". Folklore leads (it drew about three times the views of
historical figures in Season 1); the historical visitors are ones viewers already know (Shōgun, instant ramen,
Nobunaga). Each Short is its own little script, content/scripts/s2/sNN.txt; the facts go in the description.
"""
import datetime as dt
import os

from engine.director import Timeline
from .cast import CAST, VISITORS
from .words import WORDS
from .facts import FACTS

HERE = os.path.dirname(os.path.abspath(__file__))
SEASON = 'Season 2 · Snowy Nights'
START = dt.date(2026, 12, 14)        # Monday
FIRST = 29                           # Short numbers go on from Season 1's 28

# n: (visitor, YouTube title, on-screen hook, folk|history, facts for the description, pinned comment, options)
SHORTS2 = [
    (29, 'fujin', "The wind god ordered ramen. Hold on to your bowls 🌬️🍜", "Hold on to your bowls", 'folk',
     ['fujin'], "Raijin's brother finally came in. Who should the gods send next? ⚡🌬️", {}),
    (30, 'adams', "The Englishman who inspired Shōgun asked for fried fish 🍤", "England's first samurai", 'history',
     ['adams', 'tempura_portugal'], "Will Adams never went home to England. What would YOU miss most? 🍤", {}),
    (31, 'noppera', "A faceless ghost came in for ramen. Haru gave him a face 👻🍜", "Don't look at my face", 'folk',
     ['noppera'], "In the old story the noodle seller had no face either. Would you have stayed for ramen? 👻", {}),
    (32, 'ando', "We told the inventor of instant ramen nobody would buy it 🍜⏱️", "Ramen in 3 minutes?", 'history',
     ['ando'], "Twelve-hour broth or three-minute cup? Pick a side 🍜", {}),
    (33, 'tengu', "A tengu tasted ramen soup for the first time. His nose always got there first 👺",
     "Nose first, again", 'folk', ['tengu', 'tsukemen'], "Tsukemen or regular ramen? The tengu has chosen 👺", {}),
    (34, 'okiku', "A ghost counted our bowls. One was missing 👻🍜", "One... two... three...", 'folk',
     ['okiku'], "Okiku has counted to nine every night for 300 years. What should Haru give her to count instead?", {}),
    (35, 'neko', "The cat who missed the zodiac race is still looking for the rat 🐈🐀", "Late for the zodiac", 'folk',
     ['zodiac_cat', 'nekomanma'], "There's no Year of the Cat in Japan. Which zodiac year are you? 🐈", {}),
    (36, 'momotaro', "Momotarō's team won't come in without dumplings 🍑🐕🐒", "A table for four", 'folk',
     ['momotaro'], "Dog, monkey or pheasant: who's the best teammate? 🍑", {}),
    (37, 'amaterasu', "The sun goddess sulked through the longest night. Then she tried the pumpkin ☀️🎃",
     "The longest night", 'folk', ['amaterasu', 'toji'],
     "Japan eats pumpkin on the winter solstice. What does your family eat on the longest night? 🎃", {}),
    (38, 'ieyasu', "The first Tokugawa shōgun refused the tempura. History says he was right 🍤", "Not the tempura",
     'history', ['ieyasu_tempura'], "Would you risk the tempura? 🍤", {}),
    (39, 'santa', "Santa finished Japan. Every house was eating fried chicken 🎅🍗", "Merry Christmas Eve", 'folk',
     ['kfc_christmas'], "What's on YOUR table on Christmas Eve? 🎄", {}),
    (40, 'kaguya', "The Moon Princess came back with another impossible order 🌕🍜", "She came back", 'folk',
     ['space_ram'], "She came back! Which visitor should come back next? 🌕", {}),
    (41, 'raiden', "The greatest sumo wrestler ever ordered a pot for eight. For one 🍲", "A pot for eight", 'history',
     ['raiden', 'chanko'], "254 wins, 10 losses. What's YOUR record at the dinner table? 🍲", {}),
    (42, 'tsuru', "She asked us not to watch her eat. Gen-san looked 🕊️", "Don't watch me eat", 'folk',
     ['tsuru'], "Would you have peeked? Be honest 🕊️", {}),
    (43, 'usagi', "The Moon rabbit has pounded mochi for 1,000 years. He wanted anything else 🐇🌕",
     "Anything but mochi", 'folk', ['moon_rabbit'], "Can you see the rabbit in the Moon? 🐇", {}),
    (44, 'hearn', "The man who collected Japan's ghost stories walked into the wrong shop 👻📖", "Any ghost stories?",
     'history', ['hearn'], "Hearn wrote down Yuki-onna's story. Which ghost story would you tell him? 👻", {}),
    (45, 'orochi', "An eight-headed serpent ordered eight bowls. We didn't serve sake 🐍", "Eight bowls, please",
     'folk', ['orochi'], "Susanoo beat Orochi with eight vats of sake. What would YOU have tried? 🐍", {}),
    (46, 'jizo', "Six stone statues came in from the snow on New Year's Eve ⛩️🍜", "Six bowls, please", 'folk',
     ['kasa_jizo', 'toshikoshi'], "Happy New Year's Eve! What are you eating tonight? 🍜", {}),
    (47, 'toshigami', "The New Year god visits every house in Japan. Nobody had ever made him dinner 🎍",
     "Happy New Year", 'folk', ['toshigami'], "Happy New Year 2027! 🎍 Who would you invite in first?", {}),
    (48, 'baku', "The dream eater came back for Mika's first dream of the year 💤🍆", "The first dream", 'folk',
     ['hatsuyume'], "What was YOUR first dream of 2027? 💤", {'cam': 150}),
    (49, 'hanayome', "When it rains in the sunshine, a fox is getting married 🦊🌦️", "Rain in the sunshine", 'folk',
     ['yomeiri', 'kitsune_udon'], "Has it ever rained on you in the sunshine? Now you know why 🦊", {}),
    (50, 'hachikazuki', "She had a bowl stuck on her head. It was full of gold 🥣✨", "She already has a bowl", 'folk',
     ['hachikazuki'], "What would YOU keep under a bowl? 🥣", {}),
    (51, 'masamune', "The One-Eyed Dragon met our one-eyed lantern 🐉🏮", "The One-Eyed Dragon", 'history',
     ['masamune'], "Chō can't wink either. Can you? 🏮", {'cam': 120}),
    (52, 'nobunaga', "Oda Nobunaga's favourite sweet came from Portugal 🍬", "Something sweet", 'history',
     ['konpeito'], "Nobunaga feared nothing, except running out of sweets. What's your weakness? 🍬", {}),
    (53, 'hotei', "The laughing god ate too much at New Year. Japan has a dish for that 🌿", "Too much New Year",
     'folk', ['nanakusa', 'hotei'], "Be honest: how much mochi did you eat this New Year? 🌿", {}),
    (54, 'rokuro', "She wasn't allowed in the kitchen. Her neck went anyway 🍜", "Staff only", 'folk',
     ['rokurokubi'], "What's YOUR secret ingredient? 🍜", {}),
    (55, 'hanasaka', "An old man made flowers bloom in our ramen shop. In January 🌸", "A little spring", 'folk',
     ['hanasaka', 'sakura_saku'], "Good luck to everyone with exams this month! 🌸 サクラサク", {}),
    (56, 'ebisu', "The god of luck brought his own fish to our ramen shop 🎣", "He brought his own fish", 'folk',
     ['ebisu'], "Season 2 is done! Who should walk in next? 🍜", {}),
]

# a short line about each visitor for the description
VISITOR_LINES2 = {
    'fujin': "Fūjin, god of wind, Raijin's partner on the famous folding screens",
    'adams': "William Adams (1564–1620), the English pilot who became a samurai, the real man behind Shōgun's Blackthorne",
    'noppera': "a nopperabō, the faceless ghost of Lafcadio Hearn's \"Mujina\"",
    'ando': "Andō Momofuku (1910–2007), who invented instant ramen in 1958",
    'tengu': "a tengu, the long-nosed yōkai of the mountains",
    'okiku': "Okiku, the ghost who counts plates in Banchō Sarayashiki",
    'neko': "the Cat, who missed the zodiac race because the rat lied",
    'momotaro': "Momotarō, the Peach Boy, and (outside) his dog, monkey and pheasant",
    'amaterasu': "Amaterasu, the sun goddess, on the longest night of the year",
    'ieyasu': "Tokugawa Ieyasu (1543–1616), the first Tokugawa shōgun, the real man behind Shōgun's Toranaga",
    'santa': "Santa Claus, on his last stop of Christmas Eve",
    'kaguya': "Kaguya-hime, the princess from the Moon, back with another impossible order",
    'raiden': "Raiden Tameemon (1767–1825), the sumo wrestler with the best record in history",
    'tsuru': "the Crane Wife of Tsuru no Ongaeshi",
    'usagi': "the Moon Rabbit, who pounds mochi in the Moon",
    'hearn': "Lafcadio Hearn (1850–1904), Koizumi Yakumo, who wrote down Japan's ghost stories in Kwaidan",
    'orochi': "Yamata no Orochi, the eight-headed serpent of the Kojiki",
    'jizo': "the Kasa Jizō, six stone statues in straw hats",
    'toshigami': "Toshigami, the god of the New Year",
    'baku': "the baku, the dream eater, back for the first dream of the year",
    'hanayome': "a fox bride (Kon's cousin) on her wedding day",
    'hachikazuki': "Hachikazuki, the princess with a bowl on her head",
    'masamune': "Date Masamune (1567–1636), the One-Eyed Dragon",
    'nobunaga': "Oda Nobunaga (1534–1582), the warlord with a sweet tooth",
    'hotei': "Hotei, the laughing god of the Seven Lucky Gods",
    'rokuro': "a rokurokubi, the yōkai with the long neck",
    'hanasaka': "Hanasaka Jiisan, the old man who made the trees bloom",
    'ebisu': "Ebisu, god of fishermen and shopkeepers, on his festival",
}


def short_dates2():
    return [START + dt.timedelta(days=i) for i in range(len(SHORTS2))]


def load_short2(n):
    """The little script of Season 2 Short n: one visitor, the regulars on their stools, Season 1's 28 boards on the wall."""
    path = os.path.join(HERE, 'scripts', 's2', f's{n}.txt')
    with open(path, encoding='utf-8') as f:
        text = f.read()
    tl = Timeline(CAST, WORDS, FACTS, boards0=list(VISITORS), name=f's2-{n}')
    return tl.load(text)
