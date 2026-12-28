import json
import os
import re

ROOT = os.path.dirname(os.path.abspath(__file__))
DEFAULT_OG_IMAGE = 'og-preview.png'
DEFAULT_OG_DESC = (
    'Free, local-first wellness tools and encrypted peer circles in your browser '
    '— no sign-up, no tracking, no central database.'
)


def load_config():
    with open(os.path.join(ROOT, 'pages.json'), 'r', encoding='utf-8') as f:
        return json.load(f)


def _expand_isextrapage(html):
    out = []
    pos = 0
    open_tag = '[c:isextrapage]'
    close_tag = '[/]'
    while True:
        idx = html.find(open_tag, pos)
        if idx == -1:
            out.append(html[pos:])
            break
        out.append(html[pos:idx])
        depth = 1
        scan = idx + len(open_tag)
        while depth > 0:
            next_open = html.find('[c:', scan)
            next_loop = html.find('[l:', scan)
            next_close = html.find(close_tag, scan)
            candidates = [x for x in (next_open, next_loop) if x != -1]
            earliest_open = min(candidates) if candidates else -1
            if next_close == -1:
                raise ValueError('Unclosed [c:isextrapage] tag in layout')
            if earliest_open != -1 and earliest_open < next_close:
                depth += 1
                scan = earliest_open + 3
            else:
                depth -= 1
                if depth == 0:
                    out.append(html[idx + len(open_tag):next_close])
                    pos = next_close + len(close_tag)
                else:
                    scan = next_close + len(close_tag)
    return ''.join(out)


def _expand_extrapages_loop(html, pages):
    pattern = re.compile(r'\[l:extrapages\](.*?)\[/\]', re.DOTALL)

    def repl(match):
        block = match.group(1)
        rendered = []
        for p in pages:
            link = '/' + p['slug'].strip('/') + '/'
            item = block.replace('[v:l.link]', link).replace('[v:l.title]', p['title'])
            rendered.append(item)
        return ''.join(rendered)

    return pattern.sub(repl, html)


def _esc_attr(val):
    return (
        str(val)
        .replace('&', '&amp;')
        .replace('"', '&quot;')
        .replace('<', '&lt;')
        .replace('>', '&gt;')
    )


def _apply_page_og(html, target, cfg):
    base_url = cfg.get('siteUrl', '').rstrip('/')
    if not base_url:
        m = re.search(r'property="og:image"\s+content="(https?://[^/]+)/', html)
        base_url = m.group(1) if m else ''
    og_img_file = target.get('ogImage') or DEFAULT_OG_IMAGE
    if og_img_file.startswith(('http://', 'https://')) or not base_url:
        og_img_url = og_img_file
    else:
        og_img_url = f"{base_url}/files/{og_img_file.lstrip('/')}"
    og_desc = target.get('ogDescription') or DEFAULT_OG_DESC
    page_url = f"{base_url}/{target['slug'].strip('/')}/" if base_url else f"/{target['slug'].strip('/')}/"

    html = re.sub(
        r'(<meta\s+name="description"\s+content=")[^"]*(")',
        rf'\g<1>{_esc_attr(og_desc)}\g<2>',
        html,
    )
    html = re.sub(
        r'(<meta\s+property="og:description"\s+content=")[^"]*(")',
        rf'\g<1>{_esc_attr(og_desc)}\g<2>',
        html,
    )
    html = re.sub(
        r'(<meta\s+name="twitter:description"\s+content=")[^"]*(")',
        rf'\g<1>{_esc_attr(og_desc)}\g<2>',
        html,
    )
    html = re.sub(
        r'(<meta\s+property="og:image"\s+content=")[^"]*(")',
        rf'\g<1>{_esc_attr(og_img_url)}\g<2>',
        html,
    )
    html = re.sub(
        r'(<meta\s+name="twitter:image"\s+content=")[^"]*(")',
        rf'\g<1>{_esc_attr(og_img_url)}\g<2>',
        html,
    )
    if 'property="og:url"' not in html:
        html = html.replace(
            '<meta property="og:type" content="website" />',
            f'<meta property="og:type" content="website" />\n  <meta property="og:url" content="{_esc_attr(page_url)}" />',
            1,
        )
    return html


def render_page(slug=None, cfg=None):
    if cfg is None:
        cfg = load_config()
    pages = cfg['pages']
    target = None
    if slug:
        norm = slug.strip('/').lower()
        for p in pages:
            if p['slug'].lower() == norm:
                target = p
                break
    if target is None:
        for p in pages:
            if p.get('default'):
                target = p
                break
    if target is None:
        target = pages[0]

    with open(os.path.join(ROOT, cfg['layoutHtml']), 'r', encoding='utf-8') as f:
        layout = f.read()
    with open(os.path.join(ROOT, cfg['layoutCss']), 'r', encoding='utf-8') as f:
        css = f.read()
    with open(os.path.join(ROOT, target['file']), 'r', encoding='utf-8') as f:
        content = f.read()

    html = layout
    html = html.replace('[v:pagetitle]', target['title'])
    html = html.replace('[v:webcomicname]', cfg.get('siteName', 'Frontline'))
    html = html.replace('[v:cfscriptcode]', '')
    html = _expand_extrapages_loop(html, pages)
    html = _expand_isextrapage(html)
    html = _apply_page_og(html, target, cfg)
    html = html.replace('<!--layout:[css]-->', css)
    html = html.replace('<!--layout:[content]-->', content)
    return html
