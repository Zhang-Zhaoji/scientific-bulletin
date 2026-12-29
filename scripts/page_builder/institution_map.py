"""Institution counts for the fixed, non-excluded weekly cohort."""
from collections import Counter, defaultdict
import re
from html import escape


def geography(results, markdown):
    countries, counts = Counter(), Counter()
    locations = defaultdict(set)
    located = total = 0
    for item in results:
        if item.get('domain') == '域外局限':
            continue
        total += 1
        paper = item.get('paper', {}).get('raw_data') or {}
        regions = set(paper.get('countries') or [])
        units = set()
        for author in paper.get('author_details') or []:
            values = author.get('ror_country') or []
            regions.update([values] if isinstance(values, str) else values)
            for resolution in author.get('affiliation_resolution') or []:
                for row in resolution.get('institutions') or []:
                    name, country = row['name'], row.get('country')
                    if country:
                        if row.get('ambiguous_display_name_resolved'):
                            name += ' (' + country + ')'
                        locations[name].add(country)
                    units.add(name)
        counts.update(units)
        countries.update(regions)
        located += bool(regions)
    # Reuse the published order for ties only.
    block = markdown.partition('### 🏢 研究机构 TOP 10')[2].split('\n#')[0]
    order = {name.strip(): int(rank) for rank, name in re.findall(r'^\| *(\d+) *\| *([^|]+)\|', block, re.M)}
    ranked = sorted(counts, key=lambda n: (-counts[n], order.get(n, 999), n))
    units = [[n, counts[n], next(iter(locations[n])) if len(locations[n]) == 1 else '']
             for n in ranked]
    return dict(total=total, located=located, regions=dict(countries.most_common()), units=units)


def replace_tables(text):
    text = re.sub(
        r'(?m)^## 📈 各领域文章分布 *\n(?:\s*\|[^\n]*\n)+'
        r'(?:\s*\*\*合计\*\*[:：].*)?(?:\s*^--- *$)?', '', text)
    text = re.sub(r'(?m)^### 📊 评分分布 *\n(?:\s*\|[^\n]*\n)+(?:\s*\*\*总计\*\*:.*)?', '', text)
    text = re.sub(r'(?m)^### (?:🌍 国家/地区分布|🏢 研究机构) TOP 10 *\n(?:\s*\|[^\n]*\n)+', '', text)
    text = re.sub(r'(?m)^\*\*地区计次合计\*\*:.*$', '', text)
    return (text.replace('地区地图和下方地区表', '机构地图').replace('地区图、地区表和', '机构地图和')
            .replace('地区表和地图', '机构地图').replace('地区表、地图', '机构地图'))


def country_distribution(geo):
    regions = geo['regions']
    total = sum(regions.values())
    if not total:
        return ''
    colors = ['#145778','#26968c','#dd8846','#7460a0','#bc5157','#6a9445','#428cc0',
              '#986442','#c39622','#ab6593']
    segments, labels = [], []
    for i, (name, count) in enumerate(regions.items()):
        color = colors[i] if i < len(colors) else f'hsl({i*137%360},42%,{48+i%3*9}%)'
        share = 100 * count / total
        label = f'{share:.1f}%' if share >= .05 else '&lt;0.1%'
        region = escape(name)
        title = f'{region} · {count} 篇 · {label}'
        segments.append(f'<button type="button" class="country-segment" data-region="{region}" '
                        f'title="{title}" aria-label="{title}" style="flex:{count};background-color:{color}">'
                        f'{label if share >= 9 else ""}</button>')
        labels.append(f'<button type="button" class="country-bar" data-region="{region}">'
                      f'<i style="background-color:{color}"></i><span>{region}</span>'
                      f'<span>{count} 篇</span><b>{label}</b></button>')
    more = ''
    if len(labels) > 10:
        more = (f'<details><summary>其余 {len(labels)-10} 个国家和地区</summary>'
                f'<div class="country-key">{"".join(labels[10:])}</div></details>')
    return f"""<div class="country-distribution"><h3>国家与地区分布</h3>
<p>按地区计次占比 · {geo['located']} 篇可定位论文共计 {total} 次。同一篇论文在每个署名地区各计一次。</p>
<div class="country-stack">{''.join(segments)}</div>
<div class="country-key">{''.join(labels[:10])}</div>{more}</div>"""


def render_geography(geo):
    return f"""<section class="atlas" aria-label="全球研究机构分布">
<div class="atlas-map-panel"><div class="atlas-head"><div><h2>全球研究机构分布</h2>
<div class="atlas-meta">本期 {geo['total']} 篇 · {geo['located']} 篇可定位 · {len(geo['regions'])} 个国家和地区</div></div>
<label>机构排名范围 <select id="atlas-select"><option value="">全球前 10</option></select></label></div>
<div class="atlas-plot"><div id="atlas-west"></div><div id="atlas-map" role="img" aria-label="国家和地区发文量世界地图"></div><div id="atlas-east"></div><svg id="atlas-lines" aria-hidden="true"></svg></div>
<div class="atlas-foot"><span>少 <i></i> 多</span> 地图颜色表示论文篇数。点击地图或选择国家和地区，查看当地前十机构。</div>
</div>
{country_distribution(geo)}
<details><summary>统计口径</summary>固定统计本期排除“域外局限”后的论文，不随阅读筛选变化。每篇论文在同一地区、同一机构各计一次。仅统计可识别的机构，连线指向机构所在国家或地区，不代表具体地址。小区域可从菜单选择。未纳入卡片单独注明的补充资料。</details>
<noscript>启用 JavaScript 后可查看地图和机构排名。</noscript></section>"""
