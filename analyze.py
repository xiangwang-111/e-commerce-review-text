# -*- coding: utf-8 -*-
import re, json, pathlib, collections
import jieba
import pymupdf

BASE = pathlib.Path(r'C:\Users\wangxiang\WorkBuddy\2026-12-15-15-52-37')
pdf = r'D:\AI课\基于在线评论的R公司营销策略优化研究_鲁翼.pdf'

doc = pymupdf.open(pdf)
full = '\n'.join(p.get_text() for p in doc)

# ---------- 1. 描述性统计：文本规模 ----------
clean = re.sub(r'\s+', '', full)
han = re.findall(r'[\u4e00-\u9fff]', full)
sents = [s for s in re.split(r'[。！？；\n]', full) if len(re.findall(r'[\u4e00-\u9fff]', s)) >= 4]
paras = [p for p in full.split('\n') if len(p.strip()) >= 10]
main = re.sub(r'[\u4e00-\u9fff]', '', full)

# ---------- 2. 情感词典（电商/口腔护理场景定制）----------
POS = set('''好 不错 喜欢 满意 舒服 舒适 方便 干净 清洁 智能 好看 颜值 实用 推荐 值得 好评 好用
适合 温和 护龈 划算 精致 漂亮 省心 给力 惊喜 优秀 出色 高效 便捷 美观 健康 柔软 细腻 稳定 耐用
贴心 人性化 性价比 强大 满意 赞 快 静音 轻柔 全面 到位 可靠 放心 安心 愉悦 惊喜 惊喜 高端
时尚 简约 大方 清爽 洁白 亮白 护理 保护 缓解 改善 提升 满足'''.split())
NEG = set('''差 不好 难用 失望 后悔 问题 粗糙 噪音 吵 刺激 不适 过敏 坏 故障 慢 差评 坑 垃圾
不满 缺陷 瑕疵 短 太强 复杂 不便 麻烦 贵 漏水 松动 卡顿 失灵 发热 异味 发霉 划痕 破损 缺货
迟 Delay 糟糕 一般 普通 鸡肋 鸡肋 无用 浪费 忽悠 敷衍 冷漠 拖延 顽固 敏感 酸痛 出血 红肿'''.split())
POS |= {'质量好','性价比高','续航长','震动适中','力度合适','颜值高','适合送礼','操作便捷','功能实用','清洁干净','护龈温和','敏感可用','使用舒适','续航长','效果好'}
NEG |= {'噪音大','震感太强','续航短','做工粗糙','质感一般','功能复杂','模式切换不便','实用性不足','刺激牙龈','舒适度不足','续航衰减','售后慢','响应慢','低于预期'}

# ---------- 3. 词典匹配情感打分 ----------
def hit(text, dic):
    return sum(1 for w in dic if w in text)

pos_hits, neg_hits = hit(full, POS), hit(full, NEG)
sent_pos = sent_neg = sent_neu = 0
sent_scores = []
for s in sents:
    p, n = hit(s, POS), hit(s, NEG)
    sent_scores.append(p - n)
    if p > n: sent_pos += 1
    elif n > p: sent_neg += 1
    else: sent_neu += 1
total_sent = len(sents)

# 情感词密度沿文本分布（10段）
seg = 10
zone = [0]*seg
for i, sc in enumerate(sent_scores):
    zone[min(seg-1, i*seg//max(1,total_sent))] += sc

# ---------- 4. 词频统计（jieba，去停用词）----------
STOP = set('''的 了 和 是 我 在 有 也 就 不 人 都 一 一个 上 中 大 为 以 及 与 对 而 其 这 那 之
或 但 并 等 更 很 从 到 说 要 会 可 能 通过 进行 采用 分析 研究 本文 可以 主要 方面 相关 基于
其中 认为 表明 显示 结果 数据 方法 情况 问题 影响 方面 以及 对于 由于 因此 但是 同时 并且
一定 比较 更加 一些 这种 那个 目前 已经 还是 这样 如此 包括 提出 得到 进行 使用'''.split())
words = [w for w in jieba.lcut(clean) if len(w) >= 2 and w not in STOP and re.match(r'[\u4e00-\u9fff]+', w)]
cnt = collections.Counter(words)
top_words = cnt.most_common(40)

# ---------- 5. 整合论文现成的评论统计（38768条）----------
topics = {
    '清洁效果': [('干净',29553),('牙齿',13929),('清洁',10695),('牙龈',5467)],
    '功能体验': [('智能',13727),('功能',13571),('模式',12153),('语音',11590),('提醒',10978),('震动',4970),('续航',4880)],
    '外观设计': [('包装',15613),('外观',10447),('颜色',8445),('好看',8295),('颜值',7462),('设计',5051),('质感',4915)],
    '使用体验': [('使用',21163),('刷牙',19566),('体验',9537),('方便',5482),('舒服',5159),('舒适',2991)],
    '社会属性': [('朋友',6716),('礼物',4417),('孩子',1989)],
}
emotion = {'积极':67.16,'中性':17.23,'消极':15.61}
emotion_detail = {'高度积极':24.23,'一般积极':26.92,'一般消极':10.90,'高度消极':0.13,'中性':17.23}

res = {
    'pages': len(doc), 'chars_all': len(full), 'chars_han': len(han), 'sentences': total_sent,
    'paragraphs': len(paras), 'vocab': len(cnt), 'tokens': len(words),
    'pos_hits': pos_hits, 'neg_hits': neg_hits,
    'sent_pos': sent_pos, 'sent_neg': sent_neg, 'sent_neu': sent_neu,
    'zone': zone, 'top_words': top_words, 'topics': topics,
    'emotion': emotion, 'emotion_detail': emotion_detail,
    'reviews_n': 38768,
}
pathlib.Path(BASE/'result.json').write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding='utf-8')
print(json.dumps({k:res[k] for k in ['pages','chars_han','sentences','paragraphs','vocab','pos_hits','neg_hits','sent_pos','sent_neg','sent_neu']}, ensure_ascii=False))
print('TOPWORDS', top_words[:15])
