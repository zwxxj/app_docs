#!/usr/bin/env python3
"""将本仓库的中文文档生成不依赖第三方脚本的静态页面。"""
from html import escape
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
PAGES = [('privacy', '隐私政策'), ('support', '帮助与支持'), ('terms', '用户服务条款')]


def inline(text):
    # 先分离链接，再转义文字；不允许文档注入 HTML 或脚本协议。
    parts = []
    position = 0
    for match in re.finditer(r'\[([^\]\n]+)\]\(([^\s)]+)\)', text):
        parts.append(emphasis(text[position:match.start()]))
        label, href = match.groups()
        if not (href.startswith(('https://', 'mailto:', '../', './', '#'))):
            raise ValueError('文档出现不支持的链接：' + href)
        parts.append(f'<a href="{escape(href, quote=True)}">{emphasis(label)}</a>')
        position = match.end()
    parts.append(emphasis(text[position:]))
    return ''.join(parts)


def emphasis(text):
    result = escape(text)
    result = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', result)
    return result


def markdown(text):
    output, paragraph = [], []

    def flush():
        if paragraph:
            output.append('<p>' + '<br>\n'.join(inline(x.rstrip()) for x in paragraph) + '</p>')
            paragraph.clear()

    lines = text.splitlines()
    index = 0
    while index < len(lines):
        line = lines[index].strip()
        if not line:
            flush()
        elif line.startswith('# '):
            flush()  # 页面统一提供一级标题。
        elif line.startswith('## '):
            flush()
            output.append('<h2>' + inline(line[3:]) + '</h2>')
        elif line.startswith('|'):
            flush()
            rows = []
            while index < len(lines) and lines[index].strip().startswith('|'):
                row = [x.strip() for x in lines[index].strip().strip('|').split('|')]
                if not all(re.fullmatch(r':?-+:?', cell) for cell in row):
                    rows.append(row)
                index += 1
            if not rows or any(len(row) != len(rows[0]) for row in rows):
                raise ValueError('表格列数不一致')
            output.append('<div class="table-scroll" tabindex="0" aria-label="外部服务说明表"><table>')
            output.append('<thead><tr>' + ''.join('<th scope="col">' + inline(x) + '</th>' for x in rows[0]) + '</tr></thead>')
            output.append('<tbody>' + ''.join('<tr>' + ''.join('<td>' + inline(x) + '</td>' for x in row) + '</tr>' for row in rows[1:]) + '</tbody>')
            output.append('</table></div>')
            continue
        else:
            paragraph.append(line)
        index += 1
    flush()
    return '\n'.join(output)


def page(title, body, section=None):
    prefix = '../' if section else './'
    links = [(prefix, '文档首页')] + [(prefix + key + '/', name) for key, name in PAGES]
    navigation = ''.join(
        f'<a href="{href}"' + (' aria-current="page"' if (section == key or (section is None and key is None)) else '') + f'>{name}</a>'
        for (href, name), key in zip(links, [None] + [x[0] for x in PAGES])
    )
    return f'''<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="description" content="行测随行的隐私政策、使用条款与帮助说明。服务提供者及客服：zhuangwei。">
  <meta name="referrer" content="no-referrer">
  <title>{escape(title)} · 行测随行</title>
  <link rel="stylesheet" href="{prefix}assets/site.css">
</head>
<body>
  <a class="skip-link" href="#content">跳转到正文</a>
  <header><div class="brand">行测随行 <span>产品文档</span></div><nav aria-label="文档导航">{navigation}</nav></header>
  <main id="content"><h1>{escape(title)}</h1>{body}</main>
  <footer>服务提供者／客服：zhuangwei · <a href="mailto:zw.zhuangwei@gmail.com">zw.zhuangwei@gmail.com</a><br>文档更新：2026年11月7日</footer>
</body>
</html>
'''


def main():
    for key, title in PAGES:
        source = (ROOT / 'docs' / (key + '.zh-CN.md')).read_text(encoding='utf-8')
        if re.search(r'【[^】]*(待填|发布前|发布准备)[^】]*】|发布前候选草稿', source):
            raise ValueError('文档仍有发布占位项：' + key)
        target = ROOT / key / 'index.html'
        target.parent.mkdir(exist_ok=True)
        target.write_text(page(title, markdown(source), key), encoding='utf-8')
    home = '''<p class="lead">隐私、使用条款与帮助说明。</p>
<p>行测随行提供行政职业能力测验的学习练习工具。本网站只提供静态说明文档，没有网页购买、注册、上传或在线判题功能。</p>
<div class="cards"><a href="privacy/"><strong>隐私政策</strong><span>了解本机记录、Apple购买服务和外部页面的信息处理。</span></a><a href="support/"><strong>帮助与支持</strong><span>查阅恢复购买、订阅管理、备份和题目反馈方法。</span></a><a href="terms/"><strong>用户服务条款</strong><span>了解免费体验、订阅、买断和学习记录管理。</span></a></div>
<h2>联系与反馈</h2><p>服务提供者：zhuangwei<br>客服：zhuangwei<br>客服及隐私联系邮箱：<a href="mailto:zw.zhuangwei@gmail.com">zw.zhuangwei@gmail.com</a></p>
<p>题目反馈请提供试卷、题号或ID、题目版本和具体问题。请勿发送身份证件、支付密码、银行卡资料或不必要的完整学习备份。</p>
<h2>关于本网站</h2><p>页面由GitHub Pages提供托管。本页面未添加广告、统计脚本、表单或第三方字体。GitHub会为安全目的记录访客IP地址，详见<a href="https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages#data-collection">GitHub Pages数据说明</a>及<a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement">GitHub隐私声明</a>。</p>
<p>文档发布不代表应用、内购商品已在App Store可售；功能和商品以实际提供的版本及Apple显示为准。</p>'''
    (ROOT / 'index.html').write_text(page('行测随行文档', home), encoding='utf-8')
    (ROOT / '.nojekyll').write_text('', encoding='utf-8')
    print('已生成首页、隐私政策、支持说明和用户服务条款共4个静态页面。')


if __name__ == '__main__':
    main()
