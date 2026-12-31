# -*- coding: utf-8 -*-
"""
@author: SeeChen
"""
import jieba
import os
import sys
import random

# Choose a working folder. / 指定练习目录。
main_path = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
os.makedirs(os.path.join(main_path, "out"), exist_ok=True)
Role = open(main_path + '/Role.txt', 'r', encoding = 'UTF-8')
role = list(map(str.strip, Role.readlines()))
role.sort()
chapter_path = main_path + '/Chapter'
jieba.load_userdict(os.path.join(main_path + '/Role.txt'))
content = open(main_path + '/corpus.txt', 'r', encoding = 'UTF-8').read()
contentWord = jieba.lcut(content)
contentWord = [word for word in contentWord if len(word) > 1]
contentWord_ = jieba.tokenize(content)
roleLoc_Word    = [[] for i in range(20)]
roleLoc_Content = [[] for i in range(20)]
loc = list(enumerate(contentWord))
for i, x in loc:
    if x in role:
        roleLoc_Word[role.index(x)].append(i)
for x in contentWord_:
    if x[0] in role:
        roleLoc_Content[role.index(x[0])].append(x[1])
Location = [[[] for i in range(20)] for i in range(20)]
for x in range(0, 20):
    for i in range(0, 20):
        if x == i:
            continue
        for j in roleLoc_Word[i]:
            for k in roleLoc_Word[x]:
                away = j - k
                if away < -50:
                    break
                elif away > 50:
                    continue
                else:
                    Location[x][i].append(roleLoc_Word[x].index(k))
def find_co_occurrence(p1, p2, k):
    p1_  = roleLoc_Content[role.index(p1)][Location[role.index(p1)][role.index(p2)][k]]
    # Stop at a sentence boundary or the end of the text. / 以句末或文本边界为限。
    start, end = max(0, p1_ - 500), min(len(content), p1_ + 500)
    while start > 0 and content[start - 1] not in "。！”":
        start -= 1
    while end < len(content) and content[end - 1] not in "。！”":
        end += 1
    text = content[start:end]
    text = text.replace(p1, ' { ' + p1 + ' } ')
    text = text.replace(p2, ' 【 ' + p2 + ' 】 ')
    return text
pairs = [(x, y) for x in range(20) for y in range(20)
         if x != y and len(Location[x][y]) >= 3]
if not pairs:
    sys.exit("No pair occurs three times / 无共同出现三次的组合")
center, co = random.choice(pairs)
open(main_path + '/out/文本.txt', 'w', encoding = 'UTF-8-sig').write('')
k = list(random.sample(range(0, len(Location[center][co])), 3))
k.sort()
for i in range(3):
    text = find_co_occurrence(role[center], role[co], k[i])
    open(main_path + '/out/文本.txt', 'a+', encoding = 'UTF-8-sig').write('第 ' + str(i + 1) + ' 个,' + '第 ' + str(k[i] + 1) + ' 次共同出现片段:\n' + text + '\n')
