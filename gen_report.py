# -*- coding: utf-8 -*-
import json, pathlib
B = pathlib.Path(r'C:\Users\wangxiang\WorkBuddy\2026-12-15-15-52-37')
r = json.loads((B/'result.json').read_text(encoding='utf-8'))

def bars(items, color, maxv=None):
    maxv = maxv or max(v for _, v in items)
    h = ''
    for k, v in items:
        pct = v/maxv*100
        h += f'<div class="br"><span class="bl">{k}</span><div class="bt"><div class="bf" style="width:{pct:.1f}%;background:{color}"></div></div><span class="bv">{v}</span></div>'
    return h

# 情感区间走势
zmax = max(1, max(abs(x) for x in r['zone']))
zone_bars = ''
for i, v in enumerate(r['zone']):
    hgt = abs(v)/zmax*70
    c = '#c0392b' if v>=0 else '#2e8b57'
    zone_bars += f'<div class="zcol"><div class="zbar" style="height:{hgt:.0f}px;background:{c}"></div><span class="zl">{i+1}</span></div>'

# 主题维度词
topic_html = ''
for dim, words in r['topics'].items():
    chips = ''.join(f'<span class="chip">{w}<b>{n}</b></span>' for w,n in words)
    topic_html += f'<div class="topic"><div class="tdim">{dim}</div><div class="tchips">{chips}</div></div>'

ed = r['emotion_detail']
pos_color, neg_color, neu_color = '#c0392b', '#2e8b57', '#9aa5b1'

html = f'''<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>基于在线评论的R公司营销策略研究 — 文本分析报告</title>
<style>
*{{box-sizing:border-box;margin:0;padding:0}}
body{{font-family:-apple-system,"Segoe UI","Microsoft YaHei",sans-serif;background:#f5f6f8;color:#1f2933;line-height:1.6;padding:32px 20px}}
.wrap{{max-width:960px;margin:0 auto}}
header{{background:#fff;border:1px solid #e3e6ea;border-radius:14px;padding:28px 32px;margin-bottom:20px}}
h1{{font-size:22px;font-weight:600;color:#14212e;margin-bottom:8px}}
.sub{{color:#6b7785;font-size:14px}}
.tag{{display:inline-block;background:#eef3f9;color:#2f6fab;font-size:12px;padding:3px 10px;border-radius:20px;margin:8px 6px 0 0}}
section{{background:#fff;border:1px solid #e3e6ea;border-radius:14px;padding:24px 30px;margin-bottom:20px}}
h2{{font-size:17px;font-weight:600;color:#14212e;margin-bottom:4px;padding-left:11px;border-left:4px solid #2f6fab}}
.note{{color:#7b8794;font-size:13px;margin:8px 0 18px}}
.grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:12px;margin-top:16px}}
.card{{background:#f7f9fb;border-radius:10px;padding:16px}}
.card .n{{font-size:26px;font-weight:600;color:#2f6fab}}
.card .l{{font-size:12px;color:#7b8794;margin-top:2px}}
.br{{display:flex;align-items:center;gap:10px;margin:7px 0;font-size:13px}}
.bl{{width:84px;color:#45525f;flex-shrink:0;text-align:right}}
.bt{{flex:1;background:#eef1f4;border-radius:5px;height:16px;overflow:hidden}}
.bf{{height:100%;border-radius:5px}}
.bv{{width:58px;color:#7b8794;font-size:12px}}
.dual{{display:grid;grid-template-columns:1fr 1fr;gap:28px}}
@media(max-width:640px){{.dual{{grid-template-columns:1fr}}}}
.pbar{{display:flex;height:30px;border-radius:7px;overflow:hidden;margin:14px 0 8px;font-size:12px;color:#fff;font-weight:500}}
.pbar div{{display:flex;align-items:center;justify-content:center}}
.legend{{display:flex;gap:18px;font-size:13px;color:#45525f;flex-wrap:wrap}}
.legend i{{width:11px;height:11px;border-radius:3px;display:inline-block;margin-right:5px}}
.zones{{display:flex;gap:6px;align-items:flex-end;height:100px;margin-top:14px;padding-left:8px}}
.zcol{{flex:1;display:flex;flex-direction:column;align-items:center;justify-content:flex-end;height:100%}}
.zbar{{width:70%;border-radius:4px 4px 0 0}}
.zl{{font-size:11px;color:#9aa5b1;margin-top:4px}}
.topic{{margin-top:14px}}
.tdim{{font-size:13px;font-weight:600;color:#334155;margin-bottom:7px}}
.tchips{{display:flex;flex-wrap:wrap;gap:7px}}
.chip{{background:#f1f5f9;border:1px solid #e2e8f0;border-radius:7px;padding:4px 9px;font-size:12px;color:#475569}}
.chip b{{color:#2f6fab;margin-left:6px}}
table{{width:100%;border-collapse:collapse;margin-top:12px;font-size:13px}}
td,th{{padding:8px 10px;border-bottom:1px solid #eef1f4;text-align:left}}
th{{color:#7b8794;font-weight:500}}
.pos{{color:#c0392b}} .neg{{color:#2e8b57}} .mut{{color:#7b8794}}
.callout{{background:#fbf8ef;border:1px solid #f0e6c8;border-radius:9px;padding:13px 16px;font-size:13px;color:#7a6a3a;margin-top:16px}}
footer{{text-align:center;color:#a3acb5;font-size:12px;padding:10px}}
</style></head><body><div class="wrap">

<header>
<h1>基于在线评论的 R 公司营销策略研究 · 文本分析报告</h1>
<div class="sub">分析方法：情感词典匹配 + 描述性统计　|　数据源：鲁翼硕士论文（78 页，2026）</div>
<span class="tag">词典匹配</span><span class="tag">词频统计</span><span class="tag">情感倾向</span><span class="tag">描述性统计</span>
</header>

<section>
<h2>一、数据说明与分析对象</h2>
<p class="note">先说明数据边界，避免误读：PDF 是<strong>论文正文</strong>，其 4.3 节报告了用八爪鱼采集、ROST CM6.0 分析的 <strong>{r['reviews_n']:,} 条</strong>电动牙刷在线评论结果，但<strong>原始评论明细并未附在 PDF 中</strong>，只有汇总统计（高频词表、情感占比）。因此本报告分两层：</p>
<table>
<tr><th>层级</th><th>数据</th><th>方法</th></tr>
<tr><td><b>A. 论文文本</b></td><td>论文全文 {r['chars_han']:,} 个汉字</td><td>本次现场做词典匹配 + 词频 + 情感句统计</td></tr>
<tr><td><b>B. 评论结果</b></td><td>{r['reviews_n']:,} 条评论的汇总统计</td><td>复述论文已发表的描述性统计结果</td></tr>
</table>
</section>

<section>
<h2>二、描述性统计 · 论文文本规模</h2>
<div class="grid">
<div class="card"><div class="n">{r['pages']}</div><div class="l">文档页数</div></div>
<div class="card"><div class="n">{r['chars_han']:,}</div><div class="l">中文字符数</div></div>
<div class="card"><div class="n">{r['sentences']:,}</div><div class="l">有效句子数</div></div>
<div class="card"><div class="n">{r['vocab']:,}</div><div class="l">不同词汇数</div></div>
<div class="card"><div class="n">{r['paragraphs']:,}</div><div class="l">段落数</div></div>
</div>
<p class="note" style="margin-top:16px">词频 TOP 15（jieba 分词，去停用词）</p>
{bars(r['top_words'][:15], '#2f6fab')}
</section>

<section>
<h2>三、情感词典匹配 · 论文文本</h2>
<p class="note">用电商/口腔护理场景定制的正负情感词典逐句匹配。句子级结果：正向 {r['sent_pos']} 句、负向 {r['sent_neg']} 句、中性 {r['sent_neu']} 句。</p>
<div class="dual">
<div>
<p class="note">情感句分布</p>
<div class="pbar">
<div style="width:{r['sent_pos']/r['sentences']*100:.1f}%;background:{pos_color}">正 {r['sent_pos']/r['sentences']*100:.1f}%</div>
<div style="width:{r['sent_neu']/r['sentences']*100:.1f}%;background:{neu_color}"></div>
<div style="width:{r['sent_neg']/r['sentences']*100:.1f}%;background:{neg_color}">负 {r['sent_neg']/r['sentences']*100:.1f}%</div>
</div>
<div class="legend">
<span><i style="background:{pos_color}"></i>正向 {r['sent_pos']} 句</span>
<span><i style="background:{neu_color}"></i>中性 {r['sent_neu']} 句</span>
<span><i style="background:{neg_color}"></i>负向 {r['sent_neg']} 句</span>
</div>
<p class="note" style="margin-top:14px">情感词命中：正面词 {r['pos_hits']} 次 / 负面词 {r['neg_hits']} 次（全文整词匹配）</p>
</div>
<div>
<p class="note">情感倾向沿全文走势（按出现顺序分 10 段，净情感分）</p>
<div class="zones">{zone_bars}</div>
<p class="note" style="margin-top:6px">红色=偏正向，绿色=偏负向；横轴为文本位置 1→10</p>
</div>
</div>
<div class="callout">解读：论文为学术写作，中性陈述占约 {r['sent_neu']/r['sentences']*100:.0f}%，符合文体特征。带情感的句子中正向约为负向的 {r['sent_pos']/max(1,r['sent_neg']):.1f} 倍——这既反映作者对"市场机会"的正面判断，也包含对 R 公司现存问题的负面诊断，与论文"机遇—问题—优化"的结构一致。</div>
</section>

<section>
<h2>四、评论情感分析 · {r['reviews_n']:,} 条（论文已发表结果）</h2>
<p class="note">论文用 ROST CM6.0 对 {r['reviews_n']:,} 条电动牙刷评论做情感倾向分析：</p>
<div class="pbar">
<div style="width:{r['emotion']['积极']}%;background:{pos_color}">积极 {r['emotion']['积极']}%</div>
<div style="width:{r['emotion']['中性']}%;background:{neu_color}">中性 {r['emotion']['中性']}%</div>
<div style="width:{r['emotion']['消极']}%;background:{neg_color}">消极 {r['emotion']['消极']}%</div>
</div>
<div class="legend">
<span><i style="background:{pos_color}"></i>积极 {r['emotion']['积极']}%</span>
<span><i style="background:{neu_color}"></i>中性 {r['emotion']['中性']}%</span>
<span><i style="background:{neg_color}"></i>消极 {r['emotion']['消极']}%</span>
</div>
<p class="note" style="margin-top:18px">情感强度细分</p>
<div class="grid">
<div class="card"><div class="n pos">{ed['高度积极']}%</div><div class="l">高度积极</div></div>
<div class="card"><div class="n pos">{ed['一般积极']}%</div><div class="l">一般积极</div></div>
<div class="card"><div class="n mut">{ed['中性']}%</div><div class="l">中性</div></div>
<div class="card"><div class="n neg">{ed['一般消极']}%</div><div class="l">一般消极</div></div>
<div class="card"><div class="n neg">{ed['高度消极']}%</div><div class="l">高度消极</div></div>
</div>
<div class="callout">积极情感合计 {ed['高度积极']+ed['一般积极']:.2f}%，消极合计 {ed['一般消极']+ed['高度消极']:.2f}%。极端负面仅 {ed['高度消极']}%，但论文特别指出其对品牌声誉影响大，需重点对待。</div>
</section>

<section>
<h2>五、高频词 · 五大需求维度（{r['reviews_n']:,} 条评论）</h2>
<p class="note">论文从高频词归纳出消费者关注的五个维度，按维度整理核心词及频次：</p>
{topic_html}
<div class="callout">"干净"以 29,553 次高居首位，清洁能力是核心诉求；"包装"(15,613)与"礼物"(4,417)、"朋友"(7,016)共同印证外观的礼品/社交属性；"牙龈"(5,467)、"护龈"反映健康需求上升。这与情感分析的四大问题维度（功能体验、外观审美、硬件性能、口腔健康）相互印证。</div>
</section>

<section>
<h2>六、方法小结</h2>
<p class="note">本报告演示的"词典匹配 + 描述性统计"是一套<strong>低成本、可复刻</strong>的文本分析路径：</p>
<table>
<tr><th>步骤</th><th>操作</th><th>产出</th></tr>
<tr><td>1. 文本提取</td><td>PyMuPDF 逐页抽取 PDF 文本</td><td>{r['chars_all']:,} 字符</td></tr>
<tr><td>2. 描述性统计</td><td>字符/句子/段落/词数统计 + jieba 词频</td><td>规模指标 + TOP 词</td></tr>
<tr><td>3. 词典匹配</td><td>定制正负情感词典逐句打分</td><td>情感句分布 + 走势</td></tr>
<tr><td>4. 结果对照</td><td>与论文 ROST 统计结果交叉验证</td><td>方法一致性说明</td></tr>
</table>
<p class="note" style="margin-top:14px">这套流程无需 ROST/SPSS，纯 Python 即可完成，可作为你复刻文本分析方法的基线（baseline）。</p>
</section>

<footer>报告由词典匹配 + 描述性统计方法自动生成 · 数据源：鲁翼《基于在线评论的R公司营销策略优化研究》</footer>
</div></body></html>'''

(B/'文本分析报告.html').write_text(html, encoding='utf-8')
print('report written:', len(html), 'chars')
