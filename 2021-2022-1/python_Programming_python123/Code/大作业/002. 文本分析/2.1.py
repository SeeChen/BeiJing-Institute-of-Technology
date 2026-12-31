# -*- coding: utf-8 -*-
"""
@author: SeeChen
"""
import sys
import os
import jieba
import pandas as pd

# Choose a working folder. / 指定练习目录。
main_path = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
os.makedirs(os.path.join(main_path, "out"), exist_ok=True)
Role = open(main_path + '/Role.txt', 'r', encoding = 'UTF-8').readlines()
role = list(map(str.strip, Role))
role.sort()
chapter_path = main_path + '/Chapter'
jieba.load_userdict(os.path.join(main_path + '/Role.txt'))
counts = dict(map(reversed, enumerate(role)))
counts = counts.fromkeys(counts, 0)
columns = {'人物': role}
for i in range(1, 213):
    counts = counts.fromkeys(counts, 0)
    content = open(chapter_path + '/第' + str("%03d" % i) + '章.txt', 'r', encoding = 'UTF-8').read()
    content = jieba.lcut(content)
    for word in content:
        if word in role:
            counts[word] = counts.get(word, 0) + 1
    chapterCurrent = str('第' + str(i) + '章')
    columns[chapterCurrent] = list(counts.values())
output = pd.DataFrame(columns)
output.to_csv(main_path + '/out/showRoleByTimes.csv', encoding = 'UTF-8-sig', index = False)
