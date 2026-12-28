import os
import shutil
from render_site import load_config, render_page

ROOT = os.path.dirname(os.path.abspath(__file__))
DIST = os.path.join(ROOT, 'dist')


def main():
    cfg = load_config()
    if os.path.exists(DIST):
        shutil.rmtree(DIST)
    os.makedirs(DIST, exist_ok=True)

    root_html = render_page(None, cfg)
    with open(os.path.join(DIST, 'index.html'), 'w', encoding='utf-8') as f:
        f.write(root_html)

    for p in cfg['pages']:
        page_dir = os.path.join(DIST, p['slug'])
        os.makedirs(page_dir, exist_ok=True)
        html = render_page(p['slug'], cfg)
        with open(os.path.join(page_dir, 'index.html'), 'w', encoding='utf-8') as f:
            f.write(html)

    fav_dir = os.path.join(ROOT, 'favicons')
    if os.path.isdir(fav_dir):
        for fn in os.listdir(fav_dir):
            src_f = os.path.join(fav_dir, fn)
            if os.path.isfile(src_f):
                shutil.copy2(src_f, os.path.join(DIST, fn))


    files_dir = os.path.join(ROOT, 'files')
    if os.path.isdir(files_dir):
        dist_files = os.path.join(DIST, 'files')
        os.makedirs(dist_files, exist_ok=True)
        for fn in os.listdir(files_dir):
            src_f = os.path.join(files_dir, fn)
            if os.path.isfile(src_f):
                shutil.copy2(src_f, os.path.join(dist_files, fn))

    print(f"Built {len(cfg['pages']) + 1} pages into {DIST}")


if __name__ == '__main__':
    main()
