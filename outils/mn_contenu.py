# -*- coding: utf-8 -*-
"""Contenu de la « Mise à niveau collège-lycée » : chapitres M1, M2 (thèmes pilotes), animations, test de positionnement.
Utilisé par mise_a_niveau.py (injection dans index.html) et mn_graphe.py (constellation)."""
import random, math

# ---------------------------------------------------------------- aides
def mc(name, text, good, bads, gfb=""):
    """QCM à une bonne réponse. good = (texte, retour) ; bads = [(texte, retour), ...]"""
    ans = [{"f": 100.0, "t": good[0], "fb": good[1], "tol": 0.0}]
    ans += [{"f": 0.0, "t": t, "fb": fb, "tol": 0.0} for t, fb in bads]
    return {"type": "multichoice", "name": name, "text": text, "gfb": gfb, "hints": [], "answers": ans, "single": True}

def rappel(html):
    return {"type": "description", "name": "00 Rappel de cours", "text": "<div><b>Rappel de cours</b>" + html + "</div>"}

def calc(name, text, formula, data, gfb, hints):
    return {"type": "calculated", "name": name, "text": text + "<br><small>Réponse exacte : un entier ou une fraction (par exemple 5/3).</small>",
            "gfb": gfb, "hints": hints, "formula": formula, "tol": 1e-06, "toltype": 2, "data": data}

def cloze(name, text, gfb, hints):
    return {"type": "cloze", "name": name, "text": text, "gfb": gfb, "hints": hints}

def jeu(n, gen, seed):
    """n tirages distincts ; gen(rng) -> dict de valeurs ; renvoie {var: [valeurs]}"""
    rng = random.Random(seed); vus, out = set(), []
    essais = 0
    while len(out) < n and essais < 3000:
        essais += 1; d = gen(rng); k = tuple(sorted(d.items()))
        if k in vus: continue
        vus.add(k); out.append(d)
    return {v: [d[v] for d in out] for v in out[0]}

def cop(a, b): return math.gcd(a, b) == 1

# ---------------------------------------------------------------- animations
LESSONS = {
 "mn_frac": {"title": "Additionner deux fractions : le dénominateur commun", "steps": [
  {"lab": "Le calcul", "tex": r"\dfrac56+\dfrac34", "say": "Les dénominateurs sont différents : on ne peut pas encore additionner."},
  {"lab": "Dénominateur commun", "tex": r"\operatorname{PPCM}(6,4)=12", "say": "Multiples de 6 : 6, 12, 18… Multiples de 4 : 4, 8, 12… Le plus petit multiple commun est <b>12</b>."},
  {"lab": "Première fraction", "tex": r"\dfrac56=\dfrac{5\times2}{6\times2}=\dfrac{10}{12}", "say": "Comme \\(12=6\\times2\\), on multiplie le haut et le bas par <b>2</b>."},
  {"lab": "Seconde fraction", "tex": r"\dfrac34=\dfrac{3\times3}{4\times3}=\dfrac{9}{12}", "say": "Comme \\(12=4\\times3\\), on multiplie le haut et le bas par <b>3</b>."},
  {"lab": "Additionner", "tex": r"\dfrac{10}{12}+\dfrac{9}{12}=\dfrac{10+9}{12}=\dfrac{19}{12}", "say": "Même dénominateur : on additionne les numérateurs, le dénominateur ne change pas."},
  {"lab": "Simplifier ?", "tex": r"\boxed{\dfrac{19}{12}}", "say": "19 est un nombre premier : la fraction est déjà irréductible. On garde la fraction exacte, sans valeur décimale approchée."}]},
 "mn_eq": {"title": "Résoudre une équation avec des fractions", "steps": [
  {"lab": "L'équation", "tex": r"\dfrac{2x}{3}+1=\dfrac{x}{2}", "say": "On veut isoler \\(x\\). Les fractions gênent : on commence par les faire disparaître."},
  {"lab": "Multiplier par le PPCM", "tex": r"6\left(\dfrac{2x}{3}+1\right)=6\times\dfrac{x}{2}", "say": "Le PPCM de 3 et 2 est 6 : on multiplie <b>les deux côtés</b> par 6."},
  {"lab": "Développer", "tex": r"4x+6=3x", "say": "\\(6\\times\\frac{2x}{3}=4x\\), \\(6\\times1=6\\) et \\(6\\times\\frac{x}{2}=3x\\)."},
  {"lab": "Regrouper les x", "tex": r"4x-3x=-6", "say": "On met les \\(x\\) à gauche et les nombres à droite : on retire \\(3x\\) et \\(6\\) des deux côtés."},
  {"lab": "Conclure", "tex": r"\boxed{x=-6}", "say": "Le coefficient de \\(x\\) vaut 1 : la solution est lue directement."},
  {"lab": "Vérifier", "tex": r"\dfrac{2\times(-6)}{3}+1=-4+1=-3\qquad\dfrac{-6}{2}=-3", "say": "Les deux côtés valent \\(-3\\) : la solution est correcte."}]},
}

# ---------------------------------------------------------------- fiches
FICHE_FRAC = r'''
<p class="lede"><b>But :</b> calculer avec des fractions <b>sans calculatrice</b> et donner un résultat <b>exact</b>, simplifié. C'est le geste le plus fréquent du cours : fractions rationnelles, inverse d'une matrice, intégrales, équations différentielles.</p>
<div class="key"><b>À retenir</b>
<ul>
<li><b>Simplifier</b> : on divise le haut et le bas par un même nombre non nul, \(\dfrac{ka}{kb}=\dfrac ab\).</li>
<li><b>Additionner</b> : il faut le <b>même dénominateur</b>, \(\dfrac ab+\dfrac cb=\dfrac{a+c}{b}\).</li>
<li><b>Multiplier</b> : \(\dfrac ab\times\dfrac cd=\dfrac{ac}{bd}\).</li>
<li><b>Diviser</b> = multiplier par l'inverse : \(\dfrac ab\div\dfrac cd=\dfrac ab\times\dfrac dc\) (avec \(c\neq0\)).</li>
</ul></div>
<h4>Méthode 1 : additionner ou soustraire</h4>
<p>1. On cherche un <b>dénominateur commun</b> (le PPCM des dénominateurs). 2. On réécrit chaque fraction avec ce dénominateur. 3. On additionne les numérateurs. 4. On simplifie.</p>
<div class="ex"><b>Exemple.</b>
\[\begin{aligned}&\dfrac56-\dfrac14 \\&\quad=\dfrac{5\times2}{12}-\dfrac{1\times3}{12}\\&\quad=\dfrac{10-3}{12}=\boxed{\dfrac7{12}}\end{aligned}\]
</div>
<div class="lesson-mount" data-lesson="mn_frac"></div>
<h4>Méthode 2 : multiplier en simplifiant d'abord</h4>
<p>On décompose en facteurs, on barre les facteurs communs <b>en haut et en bas</b>, puis on multiplie.</p>
<div class="ex"><b>Exemple.</b>
\[\begin{aligned}&\dfrac{14}{15}\times\dfrac{25}{21} \\&\quad=\dfrac{2\times7}{3\times5}\times\dfrac{5\times5}{3\times7}\\&\quad=\dfrac{2\times5}{3\times3}=\boxed{\dfrac{10}{9}}\end{aligned}\]
</div>
<h4>Méthode 3 : fraction de fractions et entiers</h4>
<div class="ex"><b>Exemple.</b>
\[\begin{aligned}&\dfrac{\;\dfrac23\;}{\dfrac45} =\dfrac23\times\dfrac54 =\dfrac{10}{12}=\boxed{\dfrac56}\\[2mm]&2-\dfrac35=\dfrac{10}{5}-\dfrac35=\boxed{\dfrac75}\end{aligned}\]
</div>
<p>Un entier est une fraction de dénominateur 1 : \(2=\dfrac21=\dfrac{10}{5}\).</p>
<h4>Même méthode avec des lettres</h4>
<div class="ex"><b>Exemple.</b>
\[\begin{aligned}&\dfrac1x+\dfrac1{x+1} \\&\quad=\dfrac{x+1}{x(x+1)}+\dfrac{x}{x(x+1)}=\boxed{\dfrac{2x+1}{x(x+1)}}\end{aligned}\]
</div>
<p>Le dénominateur commun est \(x(x+1)\), avec \(x\neq0\) et \(x\neq-1\). C'est exactement le geste des <b>fractions rationnelles</b>.</p>
<h4>Pièges</h4>
<div class="trap"><ul>
<li>\(\dfrac ab+\dfrac cd\neq\dfrac{a+c}{b+d}\). Contre-exemple : \(\dfrac12+\dfrac12=1\), mais \(\dfrac{1+1}{2+2}=\dfrac12\).</li>
<li>On simplifie des <b>facteurs</b>, jamais des termes d'une somme : \(\dfrac{2+6}{2}=4\), et non \(1+6\).</li>
<li>\(\dfrac{1}{a+b}\neq\dfrac1a+\dfrac1b\). Contre-exemple : \(\dfrac1{1+1}=\dfrac12\), mais \(\dfrac11+\dfrac11=2\).</li>
<li>On écrit \(\dfrac13\), pas \(0{,}33\) : une valeur approchée ne se simplifie plus et fausse la suite du calcul.</li>
</ul></div>
'''

FICHE_EQ = r'''
<p class="lede"><b>But :</b> isoler l'inconnue sans se tromper, reconnaître une équation « produit nul », et savoir quand le sens d'une inégalité change. Ces gestes servent partout : systèmes, équation caractéristique, extrema, équations différentielles.</p>
<div class="key"><b>Règle d'or</b>
<p>On fait <b>la même opération des deux côtés</b> du signe \(=\). Pour \(a\neq0\) :</p>
<p>\[ax+b=c\iff x=\dfrac{c-b}{a}\]</p></div>
<h4>Méthode 1 : équation du premier degré</h4>
<p>1. On supprime les fractions (on multiplie par le PPCM). 2. On développe. 3. On met les \(x\) d'un côté, les nombres de l'autre. 4. On divise par le coefficient de \(x\). 5. On vérifie.</p>
<div class="ex"><b>Exemple.</b>
\[\begin{aligned}&3x-5=7+x \\&\quad\Longleftrightarrow 3x-x=7+5\\&\quad\Longleftrightarrow 2x=12\Longleftrightarrow\boxed{x=6}\end{aligned}\]
</div>
<div class="lesson-mount" data-lesson="mn_eq"></div>
<h4>Méthode 2 : équation « produit nul »</h4>
<p>Un produit est nul <b>si et seulement si</b> l'un des facteurs est nul :</p>
<p>\[A\times B=0\iff A=0\ \text{ou}\ B=0\]</p>
<div class="ex"><b>Exemple.</b>
\[\begin{aligned}&(x-2)(2x+1)=0 \\&\quad\Longleftrightarrow x=2\ \text{ou}\ x=-\dfrac12\end{aligned}\]
Pour \(x^2=3x\), on ne divise pas par \(x\) : on factorise, \(x(x-3)=0\), donc \(\boxed{x=0\ \text{ou}\ x=3}\).
</div>
<h4>Méthode 3 : inéquation du premier degré</h4>
<p>Même méthode, avec une seule règle en plus : <b>le sens change quand on multiplie ou divise par un nombre négatif</b>.</p>
<div class="ex"><b>Exemple.</b>
\[\begin{aligned}&-2x+3>7 \\&\quad\Longleftrightarrow -2x>4\\&\quad\Longleftrightarrow x<-2\end{aligned}\]
L'ensemble des solutions est \(S=\left]-\infty\,;-2\right[\). Contrôle : pour \(x=-3\), \(-2\times(-3)+3=9>7\).
</div>
<h4>Pièges</h4>
<div class="trap"><ul>
<li>Diviser par \(x\) <b>fait perdre la solution</b> \(x=0\) : \(x^2=3x\) n'est pas équivalent à \(x=3\).</li>
<li>Oublier de renverser le sens en divisant par un négatif : \(-3x\leq12\) donne \(x\geq-4\).</li>
<li>Avec un dénominateur contenant \(x\), on note d'abord les <b>valeurs interdites</b> : pour \(\dfrac{2}{x-1}=1\), on a \(x\neq1\), puis \(x=3\).</li>
<li>\(2x+1=2x+5\) n'a <b>aucune</b> solution (on obtient \(1=5\)) ; \(2x+1=2x+1\) en a une infinité.</li>
</ul></div>
'''

# ---------------------------------------------------------------- questions : fractions
def q_frac():
    n1 = [
     mc("EF01 Somme", r"\(\dfrac25+\dfrac13=\)", (r"\(\dfrac{11}{15}\)", "Oui : \\(\\dfrac{2\\times3}{15}+\\dfrac{1\\times5}{15}=\\dfrac{11}{15}\\)."),
        [(r"\(\dfrac38\)", "On n'additionne pas les numérateurs entre eux et les dénominateurs entre eux."), (r"\(\dfrac2{15}\)", "C'est le produit, pas la somme."),
         (r"\(\dfrac5{15}\)", "Il faut d'abord réduire au même dénominateur : \\(\\frac25=\\frac6{15}\\) et \\(\\frac13=\\frac5{15}\\).")]),
     mc("EF02 Produit", r"\(\dfrac34\times\dfrac89=\)", (r"\(\dfrac23\)", "Oui : \\(\\dfrac{3\\times8}{4\\times9}=\\dfrac{24}{36}=\\dfrac23\\)."),
        [(r"\(\dfrac{27}{32}\)", "C'est l'inverse du résultat : \\(\\dfrac{3\\times 9}{4\\times 8}\\) correspond à une division."), (r"\(\dfrac{11}{13}\)", "Ce serait une somme des numérateurs et des dénominateurs : pas une opération de fractions."),
         (r"\(\dfrac{32}{27}\)", "Attention au sens : le numérateur est \\(3\\times8=24\\) avant simplification.")]),
     mc("EF03 Fraction de fractions", r"\(\dfrac{\;\dfrac23\;}{\dfrac45}=\)", (r"\(\dfrac56\)", "Oui : \\(\\dfrac23\\times\\dfrac54=\\dfrac{10}{12}=\\dfrac56\\)."),
        [(r"\(\dfrac8{15}\)", "C'est le produit \\(\\frac23\\times\\frac45\\) : il faut multiplier par l'<b>inverse</b> de \\(\\frac45\\)."), (r"\(\dfrac65\)", "C'est l'inverse du bon résultat."),
         (r"\(\dfrac{10}{3}\)", "On a multiplié par 5 sans diviser par 4.")]),
     mc("EF04 Une égalité vraie", r"Pour \(a,b,c\) réels, avec les dénominateurs non nuls, laquelle de ces égalités est vraie ?",
        (r"\(\dfrac{a+b}{b}=\dfrac ab+1\)", "Oui : \\(\\dfrac{a+b}{b}=\\dfrac ab+\\dfrac bb=\\dfrac ab+1\\)."),
        [(r"\(\dfrac{1}{a+b}=\dfrac1a+\dfrac1b\)", "Faux : avec \\(a=b=1\\), \\(\\frac12\\neq2\\)."), (r"\(\dfrac{a+c}{b+c}=\dfrac ab\)", "Faux : on ne simplifie que des facteurs. Avec \\(a=1,b=2,c=1\\) : \\(\\frac23\\neq\\frac12\\)."),
         (r"\(\dfrac ab+\dfrac cd=\dfrac{a+c}{b+d}\)", "Faux : \\(\\frac12+\\frac12=1\\) mais \\(\\frac{2}{4}=\\frac12\\).")]),
     mc("EF05 Entier moins fraction", r"\(3-\dfrac27=\)", (r"\(\dfrac{19}{7}\)", "Oui : \\(3=\\dfrac{21}{7}\\), donc \\(\\dfrac{21-2}{7}=\\dfrac{19}{7}\\)."),
        [(r"\(\dfrac17\)", "On a calculé \\(3-2\\) sur 7 : l'entier 3 vaut \\(\\frac{21}{7}\\)."), (r"\(\dfrac{23}{7}\)", "Signe : on soustrait, \\(21-2\\), pas \\(21+2\\)."), (r"\(\dfrac{6}{7}\)", "On a multiplié 3 par 2 au lieu de le mettre sur 7.")]),
     mc("EF06 Forme irréductible", r"La forme irréductible de \(\dfrac{84}{126}\) est :", (r"\(\dfrac23\)", "Oui : \\(84=42\\times2\\) et \\(126=42\\times3\\)."),
        [(r"\(\dfrac{42}{63}\)", "Égal, mais pas fini : 42 et 63 sont encore divisibles par 21."), (r"\(\dfrac{14}{21}\)", "Égal, mais pas fini : 14 et 21 sont encore divisibles par 7."), (r"\(\dfrac{3}{2}\)", "C'est l'inverse.")]),
     mc("EF07 Avec un signe moins", r"\(-\dfrac34+\dfrac16=\)", (r"\(-\dfrac7{12}\)", "Oui : \\(-\\dfrac9{12}+\\dfrac2{12}=-\\dfrac7{12}\\)."),
        [(r"\(-\dfrac5{12}\)", "On a calculé \\(-9+4\\) : \\(\\frac16=\\frac2{12}\\), pas \\(\\frac4{12}\\)."), (r"\(\dfrac7{12}\)", "Il manque le signe : \\(-9+2=-7\\)."), (r"\(-\dfrac1{2}\)", "On a simplifié trop vite : revenez au dénominateur 12.")]),
    ]
    n2 = [rappel(r"<ul><li>Somme : même dénominateur, on additionne les numérateurs.</li><li>Produit : haut × haut, bas × bas. Quotient : on multiplie par l'inverse.</li><li>On donne toujours la fraction <b>irréductible</b>.</li></ul>")]
    def g1(r):
        while True:
            b, d = r.randint(2, 9), r.randint(2, 9)
            a, c = r.randint(1, b - 1), r.randint(1, d - 1)
            if b != d and cop(a, b) and cop(c, d): return dict(a=a, b=b, c=c, d=d)
    n2.append(calc("EFA1 Somme de deux fractions", r"Calculer \(\dfrac{{a}}{{b}}+\dfrac{{c}}{{d}}\).", "({a}*{d}+{c}*{b})/({b}*{d})", jeu(40, g1, 11),
        r"Dénominateur commun \({b}\times{d}\) : \(\dfrac{{a}\times{d}+{c}\times{b}}{{b}\times{d}}=\boxed{{=frac(({a}*{d}+{c}*{b})/({b}*{d}))}}\) (après simplification).",
        ["Cherche un multiple commun de \\({b}\\) et \\({d}\\), puis réécris chaque fraction."]))
    def g2(r):
        while True:
            a, b, c, d = (r.randint(1, 9) for _ in range(4))
            if cop(a, b) and cop(c, d) and (math.gcd(a, d) > 1 or math.gcd(c, b) > 1): return dict(a=a, b=b, c=c, d=d)
    n2.append(calc("EFA2 Produit de deux fractions", r"Calculer \(\dfrac{{a}}{{b}}\times\dfrac{{c}}{{d}}\).", "({a}*{c})/({b}*{d})", jeu(40, g2, 12),
        r"\(\dfrac{{a}\times{c}}{{b}\times{d}}=\boxed{{=frac(({a}*{c})/({b}*{d}))}}\) après simplification.", ["Simplifie les facteurs communs avant de multiplier."]))
    def g3(r):
        while True:
            a, b, c, d = (r.randint(1, 9) for _ in range(4))
            if cop(a, b) and cop(c, d) and a != c * 0: return dict(a=a, b=b, c=c, d=d)
    n2.append(calc("EFA3 Quotient de deux fractions", r"Calculer \(\dfrac{{a}}{{b}}\div\dfrac{{c}}{{d}}\).", "({a}*{d})/({b}*{c})", jeu(40, g3, 13),
        r"On multiplie par l'inverse : \(\dfrac{{a}}{{b}}\times\dfrac{{d}}{{c}}=\boxed{{=frac(({a}*{d})/({b}*{c}))}}\).", ["Diviser par \\(\\frac{{c}}{{d}}\\), c'est multiplier par \\(\\frac{{d}}{{c}}\\)."]))
    def g4(r):
        while True:
            n, b = r.randint(2, 6), r.randint(2, 9); a = r.randint(1, b - 1)
            if cop(a, b): return dict(n=n, a=a, b=b)
    n2.append(calc("EFA4 Entier moins fraction", r"Calculer \({n}-\dfrac{{a}}{{b}}\).", "({n}*{b}-{a})/{b}", jeu(40, g4, 14),
        r"\({n}=\dfrac{{n}\times{b}}{{b}}\), donc \(\dfrac{{n}\times{b}-{a}}{{b}}=\boxed{{=frac(({n}*{b}-{a})/{b})}}\).", ["Écris l'entier comme une fraction de dénominateur \\({b}\\)."]))
    n3 = [rappel(r"<ul><li>PPCM des dénominateurs, puis réécriture de chaque fraction.</li><li>Diviser par une fraction : multiplier par son inverse.</li></ul>"),
     cloze("EFG1 Somme de trois fractions (TD)",
        r"<p>On veut simplifier \(A=\dfrac56-\dfrac34+\dfrac13\).</p>"
        r"<p>1. Le PPCM de 6, 4 et 3 est {1:NUMERICAL:=12#Oui~%0%*#Cherche le plus petit nombre divisible par 6, par 4 et par 3}.</p>"
        r"<p>2. Avec ce dénominateur, \(A=\dfrac{10-9+4}{12}=\dfrac{N}{12}\) avec \(N=\) {1:NUMERICAL:=5#Oui : 10 − 9 + 4~%0%*#5/6 = 10/12, 3/4 = 9/12 et 1/3 = 4/12}.</p>"
        r"<p>3. La fraction irréductible est \(A=\) {1:NUMERICAL:=5/12#Oui : 5 et 12 n'ont aucun diviseur commun~%0%*#Écris le résultat sous la forme a/b}.</p>",
        r"<p><b>Corrigé.</b> \(A=\dfrac{10}{12}-\dfrac{9}{12}+\dfrac{4}{12}=\boxed{\dfrac{5}{12}}\).</p>", ["Réécris chaque fraction sur 12."]),
     cloze("EFG2 Fraction à étages (TD)",
        r"<p>On veut simplifier \(B=\dfrac{\;\dfrac12+\dfrac13\;}{\dfrac53}\).</p>"
        r"<p>1. Le numérateur vaut \(\dfrac12+\dfrac13=\) {1:NUMERICAL:=5/6#Oui : \(\frac36+\frac26\)~%0%*#Dénominateur commun 6}.</p>"
        r"<p>2. Diviser par \(\dfrac53\), c'est multiplier par {1:NUMERICAL:=3/5#Oui : l'inverse de \(\frac53\)~%0%*#L'inverse de a/b est b/a}.</p>"
        r"<p>3. Donc \(B=\dfrac56\times\dfrac35=\) {1:NUMERICAL:=1/2#Oui : 15/30 = 1/2~%0%*#Simplifie 5 × 3 sur 6 × 5}.</p>",
        r"<p><b>Corrigé.</b> \(B=\dfrac56\times\dfrac35=\dfrac{5\times3}{6\times5}=\boxed{\dfrac12}\).</p>", ["Calcule d'abord le numérateur."]),
    ]
    return {"n1": n1, "n2": n2, "n3": n3}

# ---------------------------------------------------------------- questions : équations
def q_eq():
    n1 = [
     mc("EE01 Équation du 1er degré", r"La solution de \(5x-3=2x+9\) est :", (r"\(x=4\)", "Oui : \\(3x=12\\), donc \\(x=4\\)."),
        [(r"\(x=2\)", "On a soustrait 3 au lieu de l'ajouter : \\(5x-2x=9+3\\)."), (r"\(x=\dfrac{12}{7}\)", "On a additionné \\(5x\\) et \\(2x\\) : il faut les <b>soustraire</b> pour regrouper."), (r"\(x=-4\)", "Erreur de signe en passant le 3 de l'autre côté.")]),
     mc("EE02 Produit nul", r"L'ensemble des solutions de \((x+3)(x-5)=0\) est :", (r"\(\{-3\,;\,5\}\)", "Oui : \\(x+3=0\\) ou \\(x-5=0\\)."),
        [(r"\(\{3\,;\,-5\}\)", "Signes inversés : \\(x+3=0\\) donne \\(x=-3\\)."), (r"\(\{-15\}\)", "Le produit des facteurs n'est pas la solution : on annule <b>chaque</b> facteur."), (r"\(\{2\}\)", "On ne regroupe pas les nombres : un produit est nul si <b>un</b> facteur est nul.")]),
     mc("EE03 Ne pas diviser par x", r"L'ensemble des solutions de \(x^2=4x\) est :", (r"\(\{0\,;\,4\}\)", "Oui : \\(x(x-4)=0\\)."),
        [(r"\(\{4\}\)", "On a divisé par \\(x\\) et perdu la solution \\(x=0\\)."), (r"\(\{2\}\)", "On a pris la « racine » de chaque côté sans justification."), (r"\(\{0\,;\,2\}\)", "Après factorisation, \\(x-4=0\\) donne 4.")]),
     mc("EE04 Sens d'une inégalité", r"L'inéquation \(-3x\leq12\) équivaut à :", (r"\(x\geq-4\)", "Oui : on divise par \\(-3\\), nombre négatif, donc le sens change."),
        [(r"\(x\leq-4\)", "On a divisé par un nombre négatif sans changer le sens."), (r"\(x\geq4\)", "Erreur de signe sur le résultat."), (r"\(x\leq4\)", "Deux erreurs : le signe et le sens.")]),
     mc("EE05 Avec des fractions", r"La solution de \(\dfrac x2+\dfrac13=1\) est :", (r"\(x=\dfrac43\)", "Oui : \\(\\dfrac x2=\\dfrac23\\), donc \\(x=\\dfrac43\\)."),
        [(r"\(x=\dfrac23\)", "C'est la valeur de \\(\\frac x2\\), pas de \\(x\\)."), (r"\(x=2\)", "On a oublié le \\(\\frac13\\)."), (r"\(x=\dfrac83\)", "On a multiplié par 4 au lieu de 2.")]),
     mc("EE06 Valeur interdite", r"La solution de \(\dfrac{3}{x-2}=1\) est :", (r"\(x=5\)", "Oui : \\(3=x-2\\), donc \\(x=5\\) (et \\(5\\neq2\\))."),
        [(r"\(x=-1\)", "On a calculé \\(3=1-2\\)... : \\(x-2=3\\) donne \\(x=5\\)."), (r"\(x=1\)", "Il faut isoler \\(x-2\\), puis ajouter 2."), (r"aucune solution", "Si : \\(x=5\\) convient, et ce n'est pas la valeur interdite 2.")]),
     mc("EE07 Nombre de solutions", r"L'équation \(2x+1=2x+5\) a :", (r"aucune solution", "Oui : en retirant \\(2x\\), on obtient \\(1=5\\), impossible."),
        [(r"une solution : \(x=2\)", "Les termes en \\(x\\) disparaissent des deux côtés."), (r"une infinité de solutions", "Ce serait le cas pour \\(2x+1=2x+1\\)."), (r"une solution : \(x=-2\)", "Les termes en \\(x\\) disparaissent des deux côtés.")]),
     mc("EE08 Écrire un intervalle", r"L'ensemble des solutions de \(2x-1>3\) est :", (r"\(\left]2\,;+\infty\right[\)", "Oui : \\(2x>4\\), donc \\(x>2\\), inégalité stricte : 2 est exclu."),
        [(r"\(\left[2\,;+\infty\right[\)", "L'inégalité est stricte : le crochet est ouvert en 2."), (r"\(\left]-\infty\,;2\right[\)", "Le sens est inversé."), (r"\(\left]1\,;+\infty\right[\)", "On a oublié d'ajouter 1 avant de diviser par 2.")]),
    ]
    n2 = [rappel(r"<ul><li>Même opération des deux côtés ; fractions : on multiplie par le PPCM.</li><li>Produit nul : un facteur nul suffit.</li><li>Diviser ou multiplier une inégalité par un nombre négatif change son sens.</li></ul>")]
    def g1(r): return dict(a=r.randint(2, 9), b=r.randint(1, 9), c=r.randint(1, 30))
    n2.append(calc("EEA1 Équation simple", r"Résoudre \({a}x-{b}={c}\).", "({c}+{b})/{a}", jeu(40, g1, 21),
        r"\({a}x={c}+{b}\), donc \(x=\dfrac{{c}+{b}}{{a}}=\boxed{{=frac(({c}+{b})/{a})}}\).", ["Ajoute \\({b}\\) des deux côtés, puis divise par \\({a}\\)."]))
    def g2(r):
        a = r.randint(3, 9); return dict(a=a, b=r.randint(1, 9), c=r.randint(1, a - 1), d=r.randint(1, 9))
    n2.append(calc("EEA2 x des deux côtés", r"Résoudre \({a}x-{b}={c}x+{d}\).", "({d}+{b})/({a}-{c})", jeu(40, g2, 22),
        r"\(({a}-{c})x={d}+{b}\), donc \(x=\dfrac{{d}+{b}}{{a}-{c}}=\boxed{{=frac(({d}+{b})/({a}-{c}))}}\).", ["Regroupe les \\(x\\) à gauche et les nombres à droite."]))
    def g3(r): return dict(a=r.randint(1, 6), b=r.randint(2, 5), c=r.randint(1, 9))
    n2.append(calc("EEA3 Produit nul", r"Résoudre \((x-{a})({b}x+{c})=0\). Quelle est la solution <b>négative</b> ?", "-({c})/({b})", jeu(40, g3, 23),
        r"\(x-{a}=0\) donne \(x={a}\) ; \({b}x+{c}=0\) donne \(x=\boxed{{=frac(-{c}/{b})}}\), la solution négative.", ["Annule chaque facteur séparément."]))
    def g4(r):
        b = r.randint(5, 15); return dict(a=r.randint(2, 9), b=b, c=r.randint(0, b - 1))
    n2.append(calc("EEA4 Inéquation", r"L'inéquation \(-{a}x+{b}>{c}\) a pour solutions \(\left]-\infty\,;m\right[\). Donner \(m\).", "({b}-{c})/{a}", jeu(40, g4, 24),
        r"\(-{a}x>{c}-{b}\). On divise par \(-{a}\), <b>négatif</b> : le sens change, \(x<\dfrac{{c}-{b}}{-{a}}=\boxed{{=frac(({b}-{c})/{a})}}\).", ["Isole \\(-{a}x\\), puis divise par \\(-{a}\\) : que devient le sens ?"]))
    n3 = [rappel(r"<ul><li>On multiplie par le PPCM pour supprimer les fractions.</li><li>On ne divise jamais par une expression qui peut être nulle : on factorise.</li></ul>"),
     cloze("EEG1 Équation avec fractions (TD)",
        r"<p>On résout \(\dfrac{2x}{3}+1=\dfrac x2\).</p>"
        r"<p>1. On multiplie par le PPCM de 3 et 2, c'est-à-dire par {1:NUMERICAL:=6#Oui~%0%*#Le plus petit nombre divisible par 3 et par 2}.</p>"
        r"<p>2. On obtient \(ax+6=3x\) avec \(a=\) {1:NUMERICAL:=4#Oui : 6 × 2/3 = 4~%0%*#Calcule 6 × 2/3}.</p>"
        r"<p>3. La solution est \(x=\) {1:NUMERICAL:=-6#Oui : \(4x-3x=-6\)~%0%*#Regroupe les x à gauche : \(4x-3x=-6\)}.</p>",
        r"<p><b>Corrigé.</b> \(4x+6=3x\Longleftrightarrow x=-6\). Contrôle : \(\dfrac{-12}{3}+1=-3=\dfrac{-6}{2}\). \(\boxed{x=-6}\)</p>", ["Multiplie chaque terme par 6."]),
     cloze("EEG2 Ne pas simplifier par un facteur (TD)",
        r"<p>On résout \((2x-1)(x+4)=3(2x-1)\).</p>"
        r"<p>1. On passe tout à gauche et on factorise \(2x-1\) : \((2x-1)(x+k)=0\) avec \(k=\) {1:NUMERICAL:=1#Oui : \(x+4-3\)~%0%*#On soustrait 3 au deuxième facteur : \(x+4-3\)}.</p>"
        r"<p>2. La plus grande solution est {1:NUMERICAL:=1/2#Oui : \(2x-1=0\)~%0%*#Annule \(2x-1\)}.</p>"
        r"<p>3. L'autre solution est {1:NUMERICAL:=-1#Oui : \(x+1=0\)~%0%*#Annule \(x+1\)}.</p>",
        r"<p><b>Corrigé.</b> \((2x-1)(x+4)-3(2x-1)=(2x-1)(x+1)=0\), donc \(\boxed{x=\dfrac12\ \text{ou}\ x=-1}\). Diviser par \(2x-1\) aurait fait perdre \(\dfrac12\).</p>", ["Ne divise pas par \\(2x-1\\) : factorise."]),
     cloze("EEG3 Inéquation (TD)",
        r"<p>On résout \(3-2x\leq5x+10\).</p>"
        r"<p>1. On regroupe : \(3-10\leq7x\), soit \(7x\geq\) {1:NUMERICAL:=-7#Oui : \(3-10=-7\)~%0%*#Passe 10 à gauche et 2x à droite}.</p>"
        r"<p>2. On divise par 7. Le sens change-t-il ? {1:MULTICHOICE:=Non, on divise par 7 > 0#Oui~Oui, il change#On ne change le sens que pour une division par un nombre négatif}</p>"
        r"<p>3. Donc \(x\geq\) {1:NUMERICAL:=-1#Oui~%0%*#\(-7\div7\)}.</p>",
        r"<p><b>Corrigé.</b> \(3-2x\leq5x+10\Longleftrightarrow-7\leq7x\Longleftrightarrow\boxed{x\geq-1}\). Contrôle : \(x=0\) donne \(3\leq10\).</p>", ["Regroupe les x du même côté que les nombres positifs pour éviter un coefficient négatif."]),
    ]
    return {"n1": n1, "n2": n2, "n3": n3}

# ---------------------------------------------------------------- chapitres du site (seuls les thèmes construits)
def chapitres():
    return avec_animations(_chapitres())

def _chapitres():
    import mn_contenu2 as D, mn_contenu3 as E, mn_contenu4 as F, mn_contenu5 as G
    return [
     {"n": "M1", "t": "Calcul algébrique", "themes": [
        {"title": "Fractions : simplifier, additionner, multiplier, diviser", "html": FICHE_FRAC, "q": q_frac()},
        {"title": "Puissances et racines carrées", "html": D.FICHE_POW, "q": D.q_pow()},
        {"title": "Identités remarquables : développer et factoriser", "html": D.FICHE_ID, "q": D.q_id()}]},
     {"n": "M2", "t": "Équations et inéquations", "themes": [
        {"title": "Équations et inéquations du premier degré", "html": FICHE_EQ, "q": q_eq()},
        {"title": "Équation du second degré", "html": D.FICHE_SD, "q": D.q_sd()},
        {"title": "Signe d'une expression et inéquations", "html": D.FICHE_SG, "q": D.q_sg()},
        {"title": "Systèmes de deux équations", "html": D.FICHE_SY, "q": D.q_sy()}]},
     {"n": "M3", "t": "Fonctions et dérivées", "themes": [
        {"title": "Fonctions de référence, droites et domaines", "html": E.FICHE_FR, "q": E.q_fr()},
        {"title": "Dériver : formules, règles et tangente", "html": E.FICHE_DER, "q": E.q_der()},
        {"title": "Variations et lecture de courbe", "html": E.FICHE_VAR, "q": E.q_var()}]},
     {"n": "M4", "t": "Trigonométrie", "themes": [
        {"title": "Cercle trigonométrique, radians et valeurs remarquables", "html": E.FICHE_TRI, "q": E.q_tri()},
        {"title": "Formules d'addition, de duplication et de linéarisation", "html": E.FICHE_FOR, "q": E.q_for()}]},
     {"n": "M5", "t": "Vecteurs et géométrie repérée", "themes": [
        {"title": "Vecteurs, coordonnées, normes et colinéarité", "html": F.FICHE_VEC, "q": F.q_vec()},
        {"title": "Droites : équations, parallélisme, intersection", "html": F.FICHE_DRO, "q": F.q_dro()},
        {"title": "Produit scalaire et orthogonalité", "html": F.FICHE_PS, "q": F.q_ps()}]},
     {"n": "M6", "t": "Exponentielle, logarithme, primitives", "themes": [
        {"title": "Fonction exponentielle", "html": F.FICHE_EXP, "q": F.q_exp()},
        {"title": "Logarithme népérien", "html": F.FICHE_LN, "q": F.q_ln()},
        {"title": "Primitives et intégrales simples", "html": F.FICHE_PRIM, "q": F.q_prim()}]},
     {"n": "M7", "t": "Compléments du collège", "themes": [
        {"title": "Proportionnalité et pourcentages", "html": G.FICHE_PROP, "q": G.q_prop()},
        {"title": "Mettre un problème en équation", "html": G.FICHE_MEQ, "q": G.q_meq()},
        {"title": "Fractions avec des lettres", "html": G.FICHE_FL, "q": G.q_fl()},
        {"title": "Pythagore et Thalès", "html": G.FICHE_PT, "q": G.q_pt()},
        {"title": "Aires et volumes", "html": G.FICHE_AV, "q": G.q_av()}]},
    ]

def avec_animations(chs):
    import mn_anim as A
    for c in chs:
        for k, t in enumerate(c["themes"]):
            a = A.ANIM.get((c["n"], k + 1))
            if a and "data-lesson" not in t["html"]:
                m = '<div class="lesson-mount" data-lesson="%s"></div>\n' % a
                t["html"] = t["html"].replace("<h4>", m + "<h4>", 1)
    return chs

# ---------------------------------------------------------------- test de positionnement (th = thème, to = notion de la constellation)
TH = {1: "Calcul", 2: "Équations et inéquations", 3: "Fonctions et dérivées", 4: "Trigonométrie", 5: "Vecteurs et géométrie repérée", 6: "Exponentielle, logarithme, primitives"}
def T(th, to, q, good, bads, e): return {"th": th, "to": to, "q": q, "o": [good] + bads, "e": e}
TEST = [
 T(1, "mC1a", r"\(\dfrac12+\dfrac13=\)", r"\(\dfrac56\)", [r"\(\dfrac25\)", r"\(\dfrac16\)", r"\(\dfrac26\)"], r"On réduit au même dénominateur : \(\dfrac36+\dfrac26=\dfrac56\)."),
 T(1, "mL1a", r"\((x+3)^2=\)", r"\(x^2+6x+9\)", [r"\(x^2+9\)", r"\(x^2+3x+9\)", r"\(x^2+6x+6\)"], r"Identité remarquable : \((a+b)^2=a^2+2ab+b^2\), ici \(2\times x\times3=6x\)."),
 T(1, "mL1b", r"\(\sqrt{18}=\)", r"\(3\sqrt2\)", [r"\(2\sqrt3\)", r"\(9\)", r"\(6\sqrt3\)"], r"\(18=9\times2\), donc \(\sqrt{18}=\sqrt9\times\sqrt2=3\sqrt2\)."),
 T(2, "mC2b", r"La solution de \(3x-7=11\) est :", r"\(x=6\)", [r"\(x=\dfrac43\)", r"\(x=-6\)", r"\(x=18\)"], r"\(3x=11+7=18\), donc \(x=6\)."),
 T(2, "mL2a", r"Les solutions de \(x^2-5x+6=0\) sont :", r"\(2\) et \(3\)", [r"\(-2\) et \(-3\)", r"\(1\) et \(6\)", r"\(-1\) et \(-6\)"], r"\(x^2-5x+6=(x-2)(x-3)\) : somme 5 et produit 6."),
 T(2, "mL2b", r"\((x-1)(x+2)>0\) pour :", r"\(x\in\left]-\infty\,;-2\right[\cup\left]1\,;+\infty\right[\)", [r"\(x\in\left]-2\,;1\right[\)", r"\(x\in\left]1\,;+\infty\right[\)", r"\(x\in\left]-\infty\,;1\right[\)"], r"Un trinôme de coefficient dominant positif est positif à l'extérieur des racines \(-2\) et \(1\)."),
 T(3, "mL3b", r"La dérivée de \(f(x)=x^3-2x\) est :", r"\(3x^2-2\)", [r"\(3x^2-2x\)", r"\(x^2-2\)", r"\(3x^3-2\)"], r"\((x^n)'=nx^{n-1}\) et \((2x)'=2\)."),
 T(3, "mL3b", r"La dérivée de \(\dfrac1x\) sur \(\mathbb R^*\) est :", r"\(-\dfrac1{x^2}\)", [r"\(\dfrac1{x^2}\)", r"\(\ln x\)", r"\(-\dfrac1x\)"], r"\(\dfrac1x=x^{-1}\), dont la dérivée est \(-x^{-2}\)."),
 T(3, "mL3c", r"La fonction \(f(x)=x^2-4x\) est décroissante sur :", r"\(\left]-\infty\,;2\right]\)", [r"\(\left[2\,;+\infty\right[\)", r"\(\left]-\infty\,;4\right]\)", r"\(\left[0\,;4\right]\)"], r"\(f'(x)=2x-4\), négatif pour \(x<2\)."),
 T(4, "mL4b", r"\(\cos\dfrac\pi3=\)", r"\(\dfrac12\)", [r"\(\dfrac{\sqrt3}2\)", r"\(\dfrac{\sqrt2}2\)", r"\(1\)"], r"Valeur remarquable : \(\cos\dfrac\pi3=\dfrac12\) et \(\sin\dfrac\pi3=\dfrac{\sqrt3}2\)."),
 T(4, "mL4a", r"\(30^\circ\) vaut, en radians :", r"\(\dfrac\pi6\)", [r"\(\dfrac\pi3\)", r"\(\dfrac\pi4\)", r"\(\dfrac\pi{12}\)"], r"\(180^\circ=\pi\) donc \(30^\circ=\dfrac\pi6\)."),
 T(4, "mL4c", r"\(\cos(2x)=\)", r"\(2\cos^2x-1\)", [r"\(2\cos x\)", r"\(2\sin x\cos x\)", r"\(\cos^2x+\sin^2x\)"], r"\(\cos(2x)=\cos^2x-\sin^2x=2\cos^2x-1\) ; \(2\sin x\cos x\) est \(\sin(2x)\)."),
 T(5, "mL5a", r"Avec \(A(1,2)\) et \(B(4,-1)\), \(\overrightarrow{AB}=\)", r"\(\begin{pmatrix}3\\-3\end{pmatrix}\)", [r"\(\begin{pmatrix}5\\1\end{pmatrix}\)", r"\(\begin{pmatrix}-3\\3\end{pmatrix}\)", r"\(\begin{pmatrix}3\\3\end{pmatrix}\)"], r"On fait « arrivée moins départ » : \((4-1\,;\,-1-2)\)."),
 T(5, "mL5c", r"Le produit scalaire de \(\begin{pmatrix}1\\2\end{pmatrix}\) et \(\begin{pmatrix}3\\-1\end{pmatrix}\) vaut :", r"\(1\)", [r"\(5\)", r"\(-1\)", r"\(3\)"], r"\(1\times3+2\times(-1)=1\)."),
 T(5, "mL5b", r"La droite de pente \(2\) passant par \((0,1)\) a pour équation :", r"\(y=2x+1\)", [r"\(y=x+2\)", r"\(y=-2x+1\)", r"\(y=2x-1\)"], r"\(y=mx+p\) avec \(m=2\) la pente et \(p=1\) l'ordonnée à l'origine."),
 T(6, "mL6a", r"\(e^2\times e^3=\)", r"\(e^5\)", [r"\(e^6\)", r"\(e^{23}\)", r"\(2e^3\)"], r"\(e^a\times e^b=e^{a+b}\)."),
 T(6, "mL6b", r"\(\ln 6-\ln 2=\)", r"\(\ln 3\)", [r"\(\ln 4\)", r"\(\ln 12\)", r"\(\dfrac{\ln 6}{\ln 2}\)"], r"\(\ln a-\ln b=\ln\dfrac ab\)."),
 T(6, "mL6c", r"Une primitive de \(2x+1\) est :", r"\(x^2+x\)", [r"\(2x^2+x\)", r"\(x^2+1\)", r"\(2\)"], r"On dérive \(x^2+x\) : on retrouve \(2x+1\)."),
]
