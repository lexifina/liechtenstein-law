"""LGBl amendment notes of the Verfassung des Fürstentums Liechtenstein (LGBl. 1921 Nr. 15): lv/notes.json.

    python tools/constitution/append.py --src DIR [--commit]

Reads the official consolidation's HTML view (gesetze.li, Rechtsdienst der Regierung,
https://www.gesetze.li/konso/html/1921015000?version=45, Fassung 01.01.2026; downloaded into DIR if missing) and
copies every footnote (div.fntext: number and text, e.g. "Art. 1 abgeändert durch LGBl. 2003 Nr. 186.") into
lv/notes.json as {"provision", "note", "source"}; the provision is the footnote's words before "abgeändert",
"eingefügt", "aufgehoben" etc. Adds one line about the file to lv/README.md. Standard library only.
"""
import html, json, os, re, subprocess, sys, urllib.request

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
URL = 'https://www.gesetze.li/konso/html/1921015000?version=45'
LINE = 'LGBl-Änderungsnachweise (Fussnoten der Konsolidierung, Fassung 01.01.2026): [notes.json](notes.json).'


def main():
    src = sys.argv[sys.argv.index('--src') + 1]
    path = os.path.join(src, 'lv-1921015000-v45.html')
    if not os.path.exists(path):
        with urllib.request.urlopen(urllib.request.Request(URL, headers={'User-Agent': 'Mozilla/5.0'}), timeout=60) as r:
            open(path, 'wb').write(r.read())
    t = open(path, encoding='utf-8').read()
    notes = []
    for m in re.finditer(r'<div class="fntext">\s*<a href="#fr(\d+)" name="fn\d+">\d+</a>(.*?)</div>', t, re.S):
        txt = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', m.group(2)))).strip()
        prov = re.split(r' (?=(?:abgeändert|eingefügt|aufgehoben|eingefuegt|durch|Authentische)\b)', txt)[0]
        if prov == txt or txt.startswith(('Authentische', 'Inkrafttreten')):
            prov = 'Fussnote %s' % m.group(1)
        notes.append({'provision': prov, 'note': '[%s] %s' % (m.group(1), txt), 'source': URL})
    with open(os.path.join(ROOT, 'landesrecht', '1', 'lv', 'notes.json'), 'w', encoding='utf-8', newline='\n') as f:
        f.write(json.dumps({'status': [], 'notes': notes}, ensure_ascii=False, indent=2) + '\n')
    r = os.path.join(ROOT, 'landesrecht', '1', 'lv', 'README.md')
    s = open(r, encoding='utf-8').read()
    if LINE not in s:
        with open(r, 'w', encoding='utf-8', newline='\n') as f:
            f.write(s.rstrip('\n') + '\n\n' + LINE + '\n')
    print(len(notes), 'notes')
    if '--commit' in sys.argv:
        env = dict(os.environ, GIT_AUTHOR_NAME='LGBl. 2025 Nr. 15', GIT_AUTHOR_EMAIL='lgbl-2025-15@gesetze.li.invalid',
                   GIT_AUTHOR_DATE='2026-01-01T12:00:00+0100', GIT_COMMITTER_NAME='Lexifina',
                   GIT_COMMITTER_EMAIL='liechtenstein-law@lexifina.com')
        env.pop('GIT_COMMITTER_DATE', None)
        msg = ('LV: LGBl-Änderungsnachweise (notes.json)\n\nDie %d Fussnoten der amtlichen Konsolidierung (Fassung '
               '01.01.2026) als Notizen je Bestimmung.\n\nIn-force: 2026-01-01\nSource: %s\nKind: documentation\n' % (len(notes), URL))
        git = ['git', '-C', ROOT, '-c', 'user.name=Lexifina', '-c', 'user.email=liechtenstein-law@lexifina.com']
        subprocess.run(git + ['add', '--sparse', 'landesrecht/1/lv/notes.json', 'landesrecht/1/lv/README.md', 'tools/constitution/append.py'], check=True)
        subprocess.run(git + ['commit', '-q', '-m', msg], check=True, env=env)


if __name__ == '__main__':
    main()
