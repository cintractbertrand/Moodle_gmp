# -*- coding: utf-8 -*-
"""Injecte la « Mise à niveau » (chapitres M1.., animations, test, prérequis) dans index.html, puis régénère graphe.json.
Idempotent : relancer remplace les chapitres M* et la ligne MN_DATA.
Usage (racine du dépôt) :  python outils/mise_a_niveau.py"""
import json, os, re, sys, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mn_contenu as C, mn_graphe as G

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, 'index.html')
js = lambda o: json.dumps(o, ensure_ascii=False).replace('</', '<\\/')

def main():
    s = open(SRC, encoding='utf8').read()
    # chapitres
    i = s.index('const CHAPTERS=') + len('const CHAPTERS='); j = s.index('\n', i)
    chs = [c for c in json.loads(s[i:j].rstrip(';')) if not c['n'].startswith('M')]
    mn = C.chapitres()
    lib = {'c%s' % c['n'] + 't%d' % (k + 1): '%s · %s › %s' % (c['n'], c['t'], t['title']) for c in chs for k, t in enumerate(c['themes'])}
    s = s[:i] + js(mn + chs) + ';' + s[j:]
    # animations
    i = s.index('const LESSONS=') + len('const LESSONS='); j = s.index('\n', i)
    L = json.loads(s[i:j].rstrip(';')); L.update(C.LESSONS); L.update(__import__('mn_contenu2').LESSONS2); L.update(__import__('mn_anim').LESSONS5)
    s = s[:i] + js(L) + ';' + s[j:]
    # données de la mise à niveau
    mnlab = {'cM%st%d' % (c['n'][1:], k + 1): t['title'] for c in mn for k, t in enumerate(c['themes'])}
    nom = {nid: lab for _, _, _, ns in G.CHAPS for nid, lab in ns}
    notions = {nid: [lab, ('#c' + G.CONSTRUIT[nid]) if nid in G.CONSTRUIT else None] for nid, lab in nom.items()}
    pre, sert = {}, {}
    for a, b, typ, why in G.SITE:
        th = G.CONSTRUIT.get(a)
        if not th or b not in lib: continue
        if not any(x[0] == '#c' + th for x in pre.get(b, [])): pre.setdefault(b, []).append(['#c' + th, mnlab['c' + th], why])
        if not any(x[0] == '#' + b for x in sert.get('c' + th, [])): sert.setdefault('c' + th, []).append(['#' + b, lib[b], why])
    data = {'test': C.TEST, 'th': C.TH, 'not': notions, 'pre': pre, 'sert': sert, 'err': {'c' + k: v for k, v in __import__('mn_erreurs').ERR.items()}}
    ligne = 'const MN_DATA=' + js(data) + ';'
    if re.search(r'^const MN_DATA=.*$', s, re.M): s = re.sub(r'^const MN_DATA=.*$', lambda m: ligne, s, count=1, flags=re.M)
    else:
        k = s.index('\n', s.index('const LESSONS=')); s = s[:k + 1] + ligne + '\n' + s[k + 1:]
    open(SRC, 'w', encoding='utf8').write(s)
    print('M1..%s injectés, %d questions de test, prérequis pour %d thèmes du cours' % (mn[-1]['n'], len(C.TEST), len(pre)))
    subprocess.run([sys.executable, os.path.join(ROOT, 'outils', 'graphe_json.py')], check=True)

if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf8')
    main()
