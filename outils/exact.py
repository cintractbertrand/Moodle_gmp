# -*- coding: utf-8 -*-
"""Passe en réponse EXACTE les calculs N2 qui demandaient une valeur « à 0,01 près » (règle : jamais de valeur approchée).
Une question exacte porte « exact » : les fonctions que l'élève a le droit d'écrire (√, π, e et ^ sont toujours permis).
Idempotent. Usage (racine du dépôt) : python outils/exact.py"""
import json, os, re
SRC = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'index.html')
# (chapitre, code) : (fonctions permises, exemple d'écriture, valeur exacte du corrigé, options)
E = {
 ('01','A03'): ('', '√13', r'{=rac(sqrt({a}*{a}+{b}*{b}))}'),
 ('01','A06'): ('arctan', 'arctan(3/2)', r'{=atn({b}/{a})}'),
 ('01','A07'): ('arctan', 'π - arctan(3/2)', r'\pi-{=atn({b}/{a})}'),
 ('01','A08'): ('', '25 ou 13√13', r'{=rac(pow({a}*{a}+{b}*{b},{n}/2))}'),
 ('01','A09'): ('', '7π/12', r'{=pif(atan2(sin(-5*{n}*pi()/12),cos(-5*{n}*pi()/12)))}'),
 ('01','MA2'): ('', '-4√3', r'{=rac(pow(2,{n})*sin({n}*pi()/3))}'),
 ('01','MA3'): ('cos', '2cos(5π/12)', r'2\cos\dfrac{{=6-abs(6-abs({a}-{b}))}\pi}{12}'),
 ('01','MA4'): None,
 ('01','RA3'): ('', '√31/2', r'{=rac(sqrt(4*{c}-{b}*{b})/2)}'),
 ('01','NA1'): ('', '5^(1/3)', r'{R}^{1/{n}}'),
 ('01','NA2'): ('', '4π/5', r'{=pif(2*{k}*pi()/{n})}'),
 ('01','NA3'): ('', '13^(1/6)', r'{={a}*{a}+{b}*{b}}^{1/{=2*{n}}}'),
 ('07','FRA4'): ('', '√5/10', r'{=rac(1/(2*sqrt({a})))}'),
 ('07','FOA1'): ('', '6e', r'{=2*{a}}\,e'),
 ('08','TRA1'): ('', 'π - 1', r'\pi-{t}'),
 ('08','TRA2'): ('', '2π - 3', r'2\pi-{t}'),
 ('08','TRA3'): None,
 ('08','TRA4'): ('', '3π/5', r'{=pif(acos(cos({k}*pi()/5)))}'),
 ('08','TDA2'): ('', '10√91/91', r'{=rac(1/sqrt(1-{a}*{a}/100))}'),
 ('08','TDA4'): ('', '√91/10', r'{=rac(sqrt(1-{a}*{a}/100))}'),
 ('08','TSA1'): ('', '3√91/50', r'{=rac(2*{a}/10*sqrt(1-{a}*{a}/100))}'),
 ('11','INA2'): ('ln', 'ln(5/3)', r'\ln\left({=frac(({b}+{a})/{b})}\right)'),
 ('11','IPA1'): ('', '(e^2+1)/4', r'\dfrac{{=cf({a}-1)}e^{{a}}+1}{{={a}*{a}}}'),
 ('11','IPA3'): ('', 'π/4 ou -1/9', r'{=auto(sin({a}*pi()/2)/({a}*{a})-pi()*cos({a}*pi()/2)/(2*{a}))}'),
 ('11','IPA5'): ('', '(2e^3+1)/9', r'\dfrac{{=cf({n})}e^{{={n}+1}}+1}{{=({n}+1)*({n}+1)}}'),
 ('11','FTA1'): ('', 'π/12', r'{=pif(pi()/(4*{a}))}'),
 ('11','FTA2'): ('ln', 'ln(5/3)/4', r'{=cf(1/({b}-{a}))}\ln\left({=frac((1+{a})*{b}/((1+{b})*{a}))}\right)'),
 ('15','CPA3'): ('', '√15/3', r'{=rac(sqrt({a}/3))}'),
 ('15','PEA1'): ('', '5√3/2', r'{=rac({b}*sqrt(3)/2)}'),
 ('16','TPA3'): ('arctan', 'arctan(1/2)', r'{=atn(1/{a})}'),
 ('17','ORA1'): ('', '3e^-2', r'{=cf({a})}e^{-{b}}'),
 ('17','ORA3'): ('sin', 'sin(2)/2', r'{=cf(1/sqrt({w2}))}\sin {=sqrt({w2})}'),
 ('17','EDA1'): ('', '3e^-2', r'{=cf({c})}e^{-{a}}'),
 ('17','EDA2'): ('sin', 'sin(2)/2', r'{=cf(1/sqrt({w2}))}\sin {=sqrt({w2})}'),
}
def keep(q, f):
    ks = list(q['data']); rows = [r for r in zip(*(q['data'][k] for k in ks)) if f(dict(zip(ks, r)))]
    assert rows; q['data'] = {k: [r[i] for r in rows] for i, k in enumerate(ks)}
# Exercices guidés : (chapitre, code) -> liste (ancienne réponse, réponse exacte, ce qu'on efface juste avant la case)
# None pour l'effacement : on remplace seulement « ≈ » par « = »
Z = '\u200b'
G3 = {
 ('01','G01'): [('-0.6','-3/5',None),('1.2','6/5',None)],
 ('04','MIG2'): [('-0.5','-1/2',None)],
 ('07','FRG1'): [('-0.87','-sqrt(3)/2',r'-\sin\frac\pi3\approx')],
 ('07','FOG2'): [('-0.85','-6sin(3)',r'-6\sin3\approx')],
 ('07','FEG1'): [('1.62','(1+sqrt(5))/2',r'\frac{1+\sqrt5}2\approx')],
 ('08','TRG1'): [('0.72','7-2pi',r'7-2\pi\approx')],
 ('08','TDG1'): [('1.57','pi/2',r'\frac\pi4+\frac\pi4\approx')],
 ('08','TSG2'): [('0.28','(-3+sqrt(17))/4',None)],
 ('08','TSG4'): [('3.1416','pi',None)],
 ('09','EQG1'): [('1.33','4/3',None)],
 ('09','DLG1'): [('0.5','1/2',None)],
 ('09','DLG2'): [('0.69','ln(2)',r' \(\ln2\approx\)'),('-0.25','-1/4',None)],
 ('09','DLG3'): [('0.5','1/2',None)],
 ('09','ADG1'): [('0.5','1/2',None),('-0.5','-1/2',None)],
 ('10','DSG1'): [('0.083','1/12',None),('-1.33','-4/3',None),('2.25','9/4',None)],
 ('10','DSG3'): [('0.5','1/2',None)],
 ('10','DRG1'): [('-0.33','-1/3',None),('-0.67','-2/3',None),('0.33','1/3',None)],
 ('10','DRG2'): [('-0.35','-sqrt(2)/4',r'-\frac{\sqrt2}4\approx')],
 ('10','DRG3'): [('0.25','1/4',None),('-0.5','-1/2',None)],
 ('11','ING1'): [('1.5','3/2',None),('0.33','1/3',None)],
 ('11','ING2'): [('0.79','pi/4',r'\frac\pi4\approx')],
 ('11','IPG1'): [('0.5','1/2',None)],
 ('11','IPG3'): [('-0.15','-2/13',r'-\frac2{13}\approx'),('0.23','3/13',r'\frac3{13}\approx')],
 ('11','FTG1'): [('2.83','2sqrt(2)',r' \(2\sqrt2\approx\)')],
 ('11','FTG3'): [('0.19','ln(2)-1/2',r'\ln2-\frac12\approx')],
 ('12','EDG1'): [('-0.5','-1/2',None)],
 ('12','EHG1'): [('0.5','1/2',None),('2.125','17/8',None)],
 ('12','SPG3'): [('0.5','1/2',None),('-0.17','-1/6',None)],
 ('13','DPG1'): [('8.39','1+e^2',r'1+1\times e^{2}\approx')],
 ('13','CVG3'): [('0.5','1/2',None)],
 ('14','IDG1'): [('0.19','ln(2)-1/2',r'\ln2-\frac12\approx'),('0.5','1/2',None)],
 ('14','IDG2'): [('0.42','sin(1)/2',r'\frac{\sin1}2\approx')],
 ('14','IDG3'): [('0.33','1/3',None)],
 ('14','IDG4'): [('0.57','(e-1)/3',None)],
 ('14','POG1'): [('1.57','pi/2',None),('0.33','1/3',None)],
 ('14','POG2'): [('6.4','32/5',None),('0.67','2/3',None)],
 ('14','POG3'): [('0.785','pi/4',None),('2.54','26/3*(1-sqrt(2)/2)',None)],
 ('14','ITG1'): [('0.5','1/2',None)],
 ('14','ITG2'): [('0.33','1/3',None),('0.42','2pi/15',None)],
 ('14','ITG3'): [('1.33','4/3',None),('0.67','2/3',None)],
 ('14','APG1'): [('0.39','pi/8',r'\frac\pi8\approx'),('0.60','4sqrt(2)/(3pi)',None),('0.20','pi/16',None)],
 ('15','BIG1'): [('0.37','1/e',r' e^{-1}\approx')],
 ('15','BIG2'): [('0.5','1/2',None)],
 ('16','PLG1'): [('2.09','2pi/3',None),('3.14','pi',r' \(\pi\approx\)')],
 ('16','PLG2'): [('0.33','1/3',None)],
 ('16','PLG3'): [('0.785','pi/4',r'\frac\pi4\approx')],
 ('16','BPG1'): [('0.79','pi/4',r'\frac\pi4\approx'),('0.5','1/2',None)],
 ('17','PRG2'): [('0.13','17/130',None)],
 ('17','PRG3'): [('1.84','5/e',None)],
 ('17','EDG4'): [('0.43','(1-e^-2)/2',None)],
}
def guides(C):
    n = 0
    for c in C:
        for t in c['themes']:
            for q in t['q']['n3']:
                k = (c['n'], q['name'].split(' ')[0])
                if q['type'] != 'cloze': continue
                x = q['text']
                if k == ('01','G01'): x = x.replace('(valeurs décimales)', '(entiers ou fractions)')
                if k == ('01','G03'): x = re.sub(r' Valeur décimale de la partie réelle : ?\{1:NUMERICAL:=1\.366[^}]*\}\.?', '', x)
                if k == ('01','MG1'): x = re.sub(r'\\sqrt\{X\}\\approx\\\) ?\{1:NUMERICAL:=0\.951[^}]*\}', lambda m: '\\\\sqrt{X}\\\\).'.replace('\\\\', '\\'), x)
                if k == ('08','TSG3'): x = re.sub(r'\s*<p>4\. Valeur approchée(?:(?!</p>).)*</p>', '', x, flags=re.S)
                if k == ('17','PRG3'): x = x.replace('cela vaut environ', 'cela vaut')
                for old, new, cut in G3.get(k, []):
                    while True:
                        m = re.search(r'\{1:NUMERICAL:=' + re.escape(old) + r':[\d.]+', x)
                        if not m: break
                        av = x[:m.start()]; sp = av[len(av.rstrip()):]; av = av.rstrip()
                        if cut:
                            z = av.rfind(cut); assert z >= 0 and len(av) - z < len(cut) + 6, (k, cut, av[-90:])
                            av = av[:z] + av[z + len(cut):]
                        else: av = re.sub(r'\\approx(\\\))$', r'=\1', av)
                        if k == ('16','PLG3') or k == ('16','BPG1') or k == ('11','ING2'): pass
                        x = av + (sp or ' ') + '{1:NUMERICAL:=' + new + x[m.end():]; n += 1
                q['text'] = x
    return n
CONS = lambda ex: '<br><small>Valeur exacte, par exemple %s.</small>' % ex
def main():
    s = open(SRC, encoding='utf8').read()
    i = s.index('const CHAPTERS=') + 15; j = s.index('\n', i)
    C = json.loads(s[i:j].rstrip(';')); n = 0
    for c in C:
        for t in c['themes']:
            for q in t['q']['n2']:
                k = (c['n'], q['name'].split(' ')[0])
                if k not in E or q['type'] != 'calculated' or 'à 0,01 près' not in q['text'] + q['gfb'] and 'à 1 % près' not in q['text'] and '\\approx' not in q['gfb']: continue
                n += 1
                txt = re.sub(r'<br><small>.*?</small>', '', q['text'])
                if k == ('01', 'MA4'):
                    keep(q, lambda r: r['k'] < 4)
                    q['text'] = txt + '<br><small>Réponse exacte : un entier ou une fraction (par exemple 5/3).</small>'
                    q['gfb'] = re.sub(r'\\approx\\boxed\{\{=round\((.*),2\)\}\}', lambda m: '=\\boxed{{=frac(%s)}}' % m[1], q['gfb'])
                    q['tol'] = 1e-6; continue
                if k == ('08', 'TRA3'):
                    q.update(name='TRA3 arcsin(sin) avec un angle en fraction de π', exact='', tol=1e-6, toltype=2,
                        text='Calculer \\(\\arcsin\\left(\\sin\\dfrac{{k}\\pi}{{n}}\\right)\\) (en radians).' + CONS('2π/7'),
                        formula='pi()-{k}*pi()/{n}',
                        gfb='\\(\\dfrac{{k}\\pi}{{n}}\\) est entre \\(\\frac\\pi2\\) et \\(\\pi\\) : il n\'est pas dans \\(\\left[-\\frac\\pi2;\\frac\\pi2\\right]\\). <br>On utilise \\(\\sin(\\pi-\\theta)=\\sin\\theta\\) : \\(\\pi-\\dfrac{{k}\\pi}{{n}}=\\dfrac{{={n}-{k}}\\pi}{{n}}\\) est dans l\'intervalle, donc la réponse est \\(\\boxed{{=pif(pi()-{k}*pi()/{n})}}\\).',
                        hints=['\\(\\arcsin\\) donne toujours un angle de \\(\\left[-\\frac\\pi2;\\frac\\pi2\\right]\\).', 'Cherche un angle de cet intervalle qui a le même sinus : \\(\\sin(\\pi-\\theta)=\\sin\\theta\\).'],
                        data={'k': [2, 3, 3, 4, 4, 5, 5, 6, 5, 7, 5, 7, 8], 'n': [3, 4, 5, 5, 7, 6, 7, 7, 8, 8, 9, 9, 9]}); continue
                al, ex, box = E[k]
                if k[1] in ('ORA3', 'EDA2'): keep(q, lambda r: r['w2'] in (1, 4, 9))
                if k == ('11', 'IPA1'): keep(q, lambda r: r['a'] > 1)
                q['text'] = txt + CONS(ex); q['exact'] = al; q['tol'] = 1e-9 if k[1] == 'A08' else 1e-6; q['toltype'] = 1 if k[1] == 'A08' else 2
                g = q['gfb']
                if k[1] == 'TRA4': g = re.sub(r'\\boxed\{.*$', lambda m: '\\boxed{' + box + '}\\).', g)
                else:
                    if k[1] == 'A09': g = g.replace(r'\approx{=round(-5*{n}*pi()/12,2)}', '')
                    g, m = re.subn(r'(\\approx)?\s*\\boxed\{\{=round\(.*?,2\)\}\}', lambda m: ('=' if m[1] else '') + '\\boxed{' + box + '}', g); assert m == 1, (k, g)
                    if k[1] == 'A06' or k == ('16', 'TPA3') or k[1] == 'TRA1' or k[1] == 'TRA2': g = re.sub(r'=(\\arctan\\d?frac\{.*?\}\{.*?\}\}?|\\arctan\\frac1\{\{a\}\}|2?\\pi-\{t\})=\\boxed', r'=\\boxed', g)
                if k == ('01', 'NA1'): g = g.replace('\\({}={R}^{1/{n}}=\\boxed', '\\({}=\\boxed')
                if k == ('08', 'TSA1'): g = g.replace(': \\(=\\boxed', ', donc le résultat est \\(\\boxed')
                q['gfb'] = g
    print(guides(C), 'cases d\'exercices guidés passées en valeur exacte')
    s = s[:i] + json.dumps(C, ensure_ascii=False).replace('</', '<\\/') + ';' + s[j:]
    open(SRC, 'w', encoding='utf8').write(s); print(n, 'questions passées en réponse exacte')
if __name__ == '__main__': main()
