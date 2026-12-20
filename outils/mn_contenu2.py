# -*- coding: utf-8 -*-
"""Lot 2 de la mise à niveau : puissances/racines, identités remarquables, second degré, signe, systèmes."""
import math
from mn_contenu import mc, rappel, calc, cloze, jeu, cop

def M(name, text, good, bads, fb=""):
    """QCM : good = texte, bads = [(texte, retour)] ; fb = explication de la bonne réponse."""
    return mc(name, text, (good, "Oui : " + fb if fb else "Oui."), bads)

# ================================================================ M1t2 : puissances et racines carrées
LESSONS2 = {
 "mn_delta": {"title": "Résoudre une équation du second degré", "steps": [
  {"lab": "L'équation", "tex": r"2x^2-3x-2=0", "say": "On repère les coefficients de \\(ax^2+bx+c=0\\)."},
  {"lab": "Les coefficients", "tex": r"a=2\qquad b=-3\qquad c=-2", "say": "Attention au signe de \\(b\\) et de \\(c\\)."},
  {"lab": "Le discriminant", "tex": r"\Delta=b^2-4ac=(-3)^2-4\times2\times(-2)=9+16=25", "say": "\\((-3)^2=9\\) : le carré d'un nombre négatif est positif. Ici \\(\\Delta>0\\) : deux solutions."},
  {"lab": "La racine", "tex": r"\sqrt\Delta=5", "say": "\\(25=5^2\\), donc \\(\\sqrt{25}=5\\)."},
  {"lab": "Les solutions", "tex": r"x=\dfrac{-b\pm\sqrt\Delta}{2a}=\dfrac{3\pm5}{4}", "say": "On n'oublie pas le \\(2a\\) au dénominateur, et \\(-b=3\\)."},
  {"lab": "Conclusion", "tex": r"x_1=\dfrac{3+5}{4}=2\qquad x_2=\dfrac{3-5}{4}=-\dfrac12", "say": "Contrôle : \\(2\\times4-6-2=0\\) et \\(2\\times\\frac14+\\frac32-2=0\\)."}]},
}

FICHE_POW = r'''
<p class="lede"><b>But :</b> manipuler puissances et racines carrées sans erreur, et donner un résultat <b>exact</b> (\(3\sqrt2\), pas \(4{,}24\)).</p>
<div class="key"><b>Puissances</b>
<ul>
<li>\(a^m\times a^n=a^{m+n}\) et \(\dfrac{a^m}{a^n}=a^{m-n}\) ; \((a^m)^n=a^{mn}\) ; \((ab)^n=a^nb^n\).</li>
<li>\(a^0=1\) et \(a^{-n}=\dfrac1{a^n}\) (pour \(a\neq0\)).</li>
</ul></div>
<div class="key"><b>Racines carrées</b> (\(a\geq0\), \(b\geq0\))
<ul>
<li>\(\sqrt{ab}=\sqrt a\times\sqrt b\) et \(\sqrt{\dfrac ab}=\dfrac{\sqrt a}{\sqrt b}\) (avec \(b>0\)).</li>
<li>\((\sqrt a)^2=a\) et, pour tout réel \(a\), \(\sqrt{a^2}=|a|\).</li>
</ul></div>
<h4>Méthode 1 : simplifier un quotient de puissances</h4>
<p>On regroupe les puissances <b>de même base</b> et on soustrait les exposants.</p>
<div class="ex"><b>Exemple.</b>
\[\begin{aligned}&\dfrac{2^5\times3^{-2}}{2^3\times3} \\&\quad=2^{5-3}\times3^{-2-1}\\&\quad=2^2\times3^{-3}=\boxed{\dfrac4{27}}\end{aligned}\]
</div>
<h4>Méthode 2 : simplifier une racine</h4>
<p>On cherche le plus grand <b>carré parfait</b> qui divise le nombre sous la racine.</p>
<div class="ex"><b>Exemple.</b>
\[\begin{aligned}&\sqrt{72}=\sqrt{36\times2}=\boxed{6\sqrt2}\\[2mm]&\sqrt{50}+\sqrt{18}=5\sqrt2+3\sqrt2=\boxed{8\sqrt2}\end{aligned}\]
</div>
<h4>Méthode 3 : supprimer une racine du dénominateur</h4>
<p>On multiplie en haut et en bas par la racine, ou par la <b>quantité conjuguée</b> (même idée que le conjugué d'un complexe).</p>
<div class="ex"><b>Exemple.</b>
\[\begin{aligned}&\dfrac1{\sqrt3}=\dfrac{\sqrt3}{3}\\[2mm]&\dfrac2{3-\sqrt5}=\dfrac{2(3+\sqrt5)}{(3-\sqrt5)(3+\sqrt5)}\\&\quad=\dfrac{2(3+\sqrt5)}{9-5}=\boxed{\dfrac{3+\sqrt5}{2}}\end{aligned}\]
</div>
<h4>Pièges</h4>
<div class="trap"><ul>
<li>\(\sqrt{a+b}\neq\sqrt a+\sqrt b\). Contre-exemple : \(\sqrt{9+16}=5\), mais \(\sqrt9+\sqrt{16}=7\).</li>
<li>\(\sqrt{a^2}=|a|\) : \(\sqrt{(-3)^2}=3\), et non \(-3\).</li>
<li>\(-2^2=-4\) (on élève 2 au carré, puis on prend l'opposé), alors que \((-2)^2=4\).</li>
<li>\(a^m+a^n\) ne se simplifie pas en \(a^{m+n}\) : \(2^3+2^2=12\), et non \(2^5=32\).</li>
</ul></div>
'''

def q_pow():
    n1 = [
     M("EP01 Produit de puissances", r"\(2^3\times2^4=\)", r"\(2^7\)", [(r"\(4^7\)", "On ne change pas la base."), (r"\(2^{12}\)", "On additionne les exposants, on ne les multiplie pas."), (r"\(2^{34}\)", "Les exposants s'additionnent : \\(3+4=7\\).")], "\\(a^m\\times a^n=a^{m+n}\\)."),
     M("EP02 Quotient de puissances", r"\(\dfrac{3^5}{3^2}=\)", r"\(27\)", [(r"\(9\)", "\\(3^{5-2}=3^3=27\\), pas \\(3^2\\)."), (r"\(3^{10}\)", "On soustrait les exposants dans un quotient."), (r"\(1\)", "Les bases ne s'annulent pas : \\(3^5\\neq3^2\\).")], "\\(3^{5-2}=3^3=27\\)."),
     M("EP03 Signe et puissance", r"\(-2^2=\)", r"\(-4\)", [(r"\(4\)", "Le carré ne porte que sur 2 : c'est \\((-2)^2\\) qui vaut 4."), (r"\(-\dfrac14\)", "L'exposant est positif : pas d'inverse."), (r"\(\dfrac14\)", "L'exposant est positif : pas d'inverse.")], "le carré porte sur 2, puis on prend l'opposé."),
     M("EP04 Exposant négatif", r"\(2^{-3}=\)", r"\(\dfrac18\)", [(r"\(-8\)", "Un exposant négatif donne un inverse, pas un opposé."), (r"\(-6\)", "On ne multiplie pas 2 par \\(-3\\)."), (r"\(\dfrac16\)", "\\(2^{-3}=\\frac1{2^3}=\\frac18\\).")], "\\(2^{-3}=\\dfrac1{2^3}\\)."),
     M("EP05 Simplifier une racine", r"\(\sqrt{72}=\)", r"\(6\sqrt2\)", [(r"\(36\sqrt2\)", "\\(\\sqrt{36}=6\\) : on sort la racine du carré parfait."), (r"\(8\sqrt3\)", "\\(72=36\\times2\\), pas \\(64\\times3\\)."), (r"\(9\sqrt2\)", "\\(9^2\\times2=162\\neq72\\).")], "\\(72=36\\times2\\)."),
     M("EP06 Racine d'une somme", r"\(\sqrt{9+16}=\)", r"\(5\)", [(r"\(7\)", "\\(\\sqrt{a+b}\\neq\\sqrt a+\\sqrt b\\)."), (r"\(25\)", "\\(\\sqrt{25}=5\\)."), (r"\(\sqrt7\)", "On calcule d'abord la somme : \\(9+16=25\\).")], "\\(\\sqrt{25}=5\\)."),
     M("EP07 Racine d'un carré", r"\(\sqrt{(-3)^2}=\)", r"\(3\)", [(r"\(-3\)", "Une racine carrée est toujours positive."), (r"\(\pm3\)", "La racine carrée désigne le nombre positif."), (r"\(9\)", "\\(\\sqrt{9}=3\\).")], "\\(\\sqrt{a^2}=|a|\\)."),
     M("EP08 Rationaliser", r"\(\dfrac1{\sqrt2}=\)", r"\(\dfrac{\sqrt2}{2}\)", [(r"\(\dfrac12\)", "\\(\\sqrt2\\) n'est pas égal à 2."), (r"\(\sqrt2\)", "On a oublié de diviser par 2 : \\(\\frac{\\sqrt2}{\\sqrt2\\times\\sqrt2}\\)."), (r"\(\dfrac{\sqrt2}{4}\)", "\\(\\sqrt2\\times\\sqrt2=2\\), pas 4.")], "on multiplie haut et bas par \\(\\sqrt2\\)."),
    ]
    n2 = [rappel(r"<ul><li>Même base : on additionne les exposants dans un produit, on les soustrait dans un quotient.</li><li>\(\sqrt{k^2m}=k\sqrt m\) ; \((\sqrt a+\sqrt b)(\sqrt a-\sqrt b)=a-b\).</li></ul>")]
    def g1(r):
        a, b, c = r.randint(1, 6), r.randint(1, 6), r.randint(2, 9); return dict(a=a, b=b, c=c)
    n2.append(calc("EPA1 Puissances de 2", r"Calculer \(2^{{a}}\times2^{{b}}\div2^{{c}}\).", "pow(2,{a}+{b}-{c})", jeu(40, g1, 31),
        r"\(2^{{a}+{b}-{c}}=\boxed{{=frac(pow(2,{a}+{b}-{c}))}}\).", ["Additionne les exposants du produit, puis soustrais celui du quotient."]))
    def g2(r):
        k, m = r.randint(2, 7), r.choice([2, 3, 5, 6, 7]); return dict(k=k, m=m, n=k * k * m)
    n2.append(calc("EPA2 Sortir un carré", r"On écrit \(\sqrt{{n}}=k\sqrt{{m}}\) avec \(k\) entier. Donner \(k\).", "{k}", jeu(40, g2, 32),
        r"\({n}={k}^2\times{m}\), donc \(\sqrt{{n}}=\boxed{{k}}\sqrt{{m}}\) avec \(k={k}\).".replace(r"\boxed{{k}}", "{k}"), ["Cherche un carré parfait qui divise \\({n}\\)."]))
    def g3(r):
        b = r.randint(1, 8); return dict(a=b + r.randint(1, 9), b=b)
    n2.append(calc("EPA3 Quantité conjuguée", r"Calculer \(\left(\sqrt{{a}}+\sqrt{{b}}\right)\left(\sqrt{{a}}-\sqrt{{b}}\right)\).", "{a}-{b}", jeu(40, g3, 33),
        r"Identité \((x+y)(x-y)=x^2-y^2\) : \({a}-{b}=\boxed{{=frac({a}-{b})}}\).", ["Pense à \\((x+y)(x-y)\\)."]))
    n3 = [rappel(r"<ul><li>On décompose en facteurs premiers pour regrouper les bases.</li><li>Pour rationaliser, on multiplie par la quantité conjuguée.</li></ul>"),
     cloze("EPG1 Quotient de puissances (TD)",
        r"<p>On simplifie \(A=\dfrac{2^4\times6^2}{3^3\times2^3}\).</p>"
        r"<p>1. Comme \(6^2=2^2\times3^2\), l'exposant de 2 au numérateur devient {1:NUMERICAL:=6#Oui : 4 + 2~%0%*#Additionne l'exposant 4 et l'exposant 2 venu de 6^2}.</p>"
        r"<p>2. Après simplification, l'exposant de 3 dans \(A\) est {1:NUMERICAL:=-1#Oui : 2 − 3~%0%*#Numérateur : 2, dénominateur : 3}.</p>"
        r"<p>3. Donc \(A=2^3\times3^{-1}=\) {1:NUMERICAL:=8/3#Oui~%0%*#Calcule 8 fois l'inverse de 3}.</p>",
        r"<p><b>Corrigé.</b> \(A=\dfrac{2^{6}\times3^{2}}{3^{3}\times2^{3}}=2^3\times3^{-1}=\boxed{\dfrac83}\).</p>", ["Décompose \\(6^2\\) en puissances de 2 et de 3."]),
     cloze("EPG2 Rationaliser (TD)",
        r"<p>On écrit \(\dfrac{2}{3-\sqrt5}\) sans racine au dénominateur.</p>"
        r"<p>1. On multiplie par \(3+\sqrt5\). Le dénominateur devient \((3-\sqrt5)(3+\sqrt5)=\) {1:NUMERICAL:=4#Oui : 9 − 5~%0%*#Identité (a − b)(a + b) = a² − b²}.</p>"
        r"<p>2. Le numérateur est \(2(3+\sqrt5)=6+2\sqrt5\). Après simplification par 2, le coefficient de \(\sqrt5\) est {1:NUMERICAL:=1/2#Oui : 2 sur 4~%0%*#Divise 2 par le dénominateur}.</p>",
        r"<p><b>Corrigé.</b> \(\dfrac{2(3+\sqrt5)}{9-5}=\boxed{\dfrac{3+\sqrt5}{2}}\).</p>", ["Multiplie en haut et en bas par la quantité conjuguée."]),
    ]
    return {"n1": n1, "n2": n2, "n3": n3}

# ================================================================ M1t3 : identités remarquables
FICHE_ID = r'''
<p class="lede"><b>But :</b> développer et factoriser vite et sans erreur de signe. C'est le geste de base des polynômes, du second degré et des fractions rationnelles.</p>
<div class="key"><b>Les trois identités</b>
<ul>
<li>\((a+b)^2=a^2+2ab+b^2\)</li>
<li>\((a-b)^2=a^2-2ab+b^2\)</li>
<li>\((a-b)(a+b)=a^2-b^2\)</li>
</ul></div>
<h4>Méthode 1 : développer</h4>
<p>On multiplie chaque terme de la première parenthèse par chaque terme de la seconde, puis on regroupe.</p>
<div class="ex"><b>Exemple.</b>
\[\begin{aligned}&(2x-3)(x+4) \\&\quad=2x^2+8x-3x-12\\&\quad=\boxed{2x^2+5x-12}\end{aligned}\]
</div>
<h4>Méthode 2 : factoriser</h4>
<p>On cherche d'abord un <b>facteur commun</b>, puis une identité remarquable à reconnaître dans l'expression.</p>
<div class="ex"><b>Exemple.</b>
\[\begin{aligned}&6x^2-9x=\boxed{3x(2x-3)}\\[2mm]&x^2-6x+9=\boxed{(x-3)^2}\\[2mm]&4x^2-25=\boxed{(2x-5)(2x+5)}\end{aligned}\]
</div>
<h4>Méthode 3 : forme canonique</h4>
<p>On reconnaît le début d'un carré : \(x^2+2px\) est le début de \((x+p)^2=x^2+2px+p^2\).</p>
<div class="ex"><b>Exemple.</b>
\[\begin{aligned}&x^2+6x+5 \\&\quad=(x+3)^2-9+5\\&\quad=\boxed{(x+3)^2-4}\end{aligned}\]
</div>
<p>Cette écriture résout aussi l'équation : \((x+3)^2=4\) donne \(x=-1\) ou \(x=-5\). C'est le point de départ du second degré.</p>
<h4>Pièges</h4>
<div class="trap"><ul>
<li>\((a+b)^2\neq a^2+b^2\) : il manque le double produit \(2ab\). Contre-exemple : \((1+2)^2=9\), mais \(1+4=5\).</li>
<li>Dans \((a-b)^2\), le double produit est négatif, le dernier terme \(b^2\) reste positif.</li>
<li>\(x^2+9\) ne se factorise pas dans \(\mathbb R\) ; \(x^2-9=(x-3)(x+3)\).</li>
<li>Une factorisation doit être <b>complète</b> : \(6x^2-9x=3x(2x-3)\), pas \(3(2x^2-3x)\).</li>
</ul></div>
'''

def q_id():
    n1 = [
     M("EI01 Carré d'une somme", r"\((x+3)^2=\)", r"\(x^2+6x+9\)", [(r"\(x^2+9\)", "Il manque le double produit \\(2\\times x\\times3=6x\\)."), (r"\(x^2+3x+9\)", "Le double produit vaut \\(6x\\), pas \\(3x\\)."), (r"\(x^2+6x+6\)", "Le dernier terme est \\(3^2=9\\).")], "\\(x^2+2\\times3x+3^2\\)."),
     M("EI02 Carré d'une différence", r"\((2x-1)^2=\)", r"\(4x^2-4x+1\)", [(r"\(4x^2-1\)", "Il manque le double produit \\(-2\\times2x\\times1\\)."), (r"\(2x^2-4x+1\)", "\\((2x)^2=4x^2\\)."), (r"\(4x^2+1\)", "Il manque le double produit.")], "\\((2x)^2-2\\times2x\\times1+1^2\\)."),
     M("EI03 Produit conjugué", r"\((x-4)(x+4)=\)", r"\(x^2-16\)", [(r"\(x^2+16\)", "Les termes en \\(x\\) s'annulent, et \\(-4\\times4=-16\\)."), (r"\(x^2-8x+16\)", "C'est \\((x-4)^2\\)."), (r"\(x^2-8\)", "\\(4^2=16\\).")], "\\(a^2-b^2\\) avec \\(a=x\\) et \\(b=4\\)."),
     M("EI04 Factoriser une différence de carrés", r"\(x^2-25=\)", r"\((x-5)(x+5)\)", [(r"\((x-5)^2\)", "Le double produit \\(-10x\\) n'existe pas ici."), (r"\((x+5)^2\)", "Ce carré donne \\(x^2+10x+25\\)."), (r"\((x-25)(x+1)\)", "Ce produit donne \\(x^2-24x-25\\).")], "\\(a^2-b^2=(a-b)(a+b)\\)."),
     M("EI05 Reconnaître un carré", r"\(9x^2-12x+4=\)", r"\((3x-2)^2\)", [(r"\((3x+2)^2\)", "Le double produit est négatif."), (r"\((9x-4)^2\)", "\\((9x-4)^2=81x^2-72x+16\\)."), (r"\((3x-4)^2\)", "\\(4=2^2\\), donc \\(b=2\\).")], "\\(9x^2=(3x)^2\\), \\(4=2^2\\) et \\(2\\times3x\\times2=12x\\)."),
     M("EI06 Forme canonique", r"\(x^2+6x+5=\)", r"\((x+3)^2-4\)", [(r"\((x+3)^2+5\)", "\\((x+3)^2\\) contient déjà un 9."), (r"\((x+6)^2-31\)", "Le double produit \\(2px=6x\\) donne \\(p=3\\)."), (r"\((x+3)^2+4\)", "\\(5-9=-4\\).")], "\\((x+3)^2=x^2+6x+9\\), donc il faut retirer 4."),
     M("EI07 Facteur commun", r"\(6x^2-9x=\)", r"\(3x(2x-3)\)", [(r"\(3(2x^2-3x)\)", "Factorisation incomplète : \\(x\\) est aussi commun."), (r"\(x(6x-9)\)", "Factorisation incomplète : 3 est aussi commun."), (r"\(3x(2x+3)\)", "Erreur de signe : \\(3x\\times(-3)=-9x\\).")], "le plus grand facteur commun est \\(3x\\)."),
    ]
    n2 = [rappel(r"<ul><li>\((a\pm b)^2=a^2\pm2ab+b^2\) ; \((a-b)(a+b)=a^2-b^2\).</li><li>Forme canonique : \(x^2+2px+q=(x+p)^2-p^2+q\).</li></ul>")]
    def g1(r): return dict(a=r.randint(1, 9), b=r.randint(1, 9))
    n2.append(calc("EIA1 Coefficient de x", r"Quel est le coefficient de \(x\) dans \((x+{a})(x+{b})\) développé ?", "{a}+{b}", jeu(40, g1, 41),
        r"\((x+{a})(x+{b})=x^2+({a}+{b})x+{a}\times{b}\) : le coefficient est \(\boxed{{=frac({a}+{b})}}\).", ["Développe, puis regroupe les termes en \\(x\\)."]))
    def g2(r): return dict(a=r.randint(2, 7), b=r.randint(1, 9))
    n2.append(calc("EIA2 Carré d'une différence", r"Quel est le coefficient de \(x\) dans \(({a}x-{b})^2\) développé ?", "-2*{a}*{b}", jeu(40, g2, 42),
        r"\(({a}x-{b})^2=({a}x)^2-2\times{a}x\times{b}+{b}^2\) : le coefficient est \(\boxed{{=frac(-2*{a}*{b})}}\).", ["C'est le double produit, avec son signe."]))
    def g3(r): k = r.randint(2, 12); return dict(k=k, n=k * k)
    n2.append(calc("EIA3 Différence de carrés", r"On factorise \(x^2-{n}=(x-k)(x+k)\). Donner \(k\).", "{k}", jeu(11, g3, 43),
        r"\({n}={k}^2\), donc \(x^2-{n}=(x-{k})(x+{k})\) : \(k={k}\).", ["Cherche le nombre dont le carré est \\({n}\\)."]))
    def g4(r): p = r.randint(1, 6); return dict(s=2 * p, q=r.randint(1, 20))
    n2.append(calc("EIA4 Forme canonique", r"On écrit \(x^2+{s}x+{q}=(x+p)^2-r\). Donner \(r\).", "({s}/2)*({s}/2)-{q}", jeu(40, g4, 44),
        r"\(p=\dfrac{{s}}{2}\), donc \((x+p)^2=x^2+{s}x+p^2\) et \(r=p^2-{q}=\boxed{{=frac(({s}/2)*({s}/2)-{q})}}\).", ["\\(p\\) est la moitié du coefficient de \\(x\\)."]))
    n3 = [rappel(r"<ul><li>Facteur commun d'abord, puis identité remarquable.</li><li>\(x^2+2px=(x+p)^2-p^2\).</li></ul>"),
     cloze("EIG1 Résoudre avec une identité (TD)",
        r"<p>On résout \(4x^2-12x+9=0\).</p>"
        r"<p>1. On a \(4x^2=(2x)^2\) et \(9=3^2\). Le double produit \(2\times2x\times3\) vaut {1:NUMERICAL:=12#Oui : 2 × 2 × 3~%0%*#Multiplie 2, 2 et 3}\(\,x\).</p>"
        r"<p>2. Donc \(4x^2-12x+9=(2x-k)^2\) avec \(k=\) {1:NUMERICAL:=3#Oui~%0%*#9 est le carré de k}.</p>"
        r"<p>3. La solution est \(x=\) {1:NUMERICAL:=3/2#Oui : 2x − 3 = 0~%0%*#Résous 2x − 3 = 0}.</p>",
        r"<p><b>Corrigé.</b> \((2x-3)^2=0\Longleftrightarrow\boxed{x=\dfrac32}\).</p>", ["Reconnais le carré d'une différence."]),
     cloze("EIG2 Forme canonique et équation (TD)",
        r"<p>On résout \(x^2+4x-5=0\).</p>"
        r"<p>1. On écrit \(x^2+4x=(x+p)^2-p^2\) avec \(p=\) {1:NUMERICAL:=2#Oui : la moitié de 4~%0%*#La moitié du coefficient de x}.</p>"
        r"<p>2. Alors \(x^2+4x-5=(x+2)^2-r\) avec \(r=\) {1:NUMERICAL:=9#Oui : 4 + 5~%0%*#p² + 5}.</p>"
        r"<p>3. L'équation \((x+2)^2=9\) a pour plus petite solution {1:NUMERICAL:=-5#Oui : x + 2 = −3~%0%*#x + 2 = −3 ou x + 2 = 3}.</p>",
        r"<p><b>Corrigé.</b> \((x+2)^2=9\Longleftrightarrow x+2=\pm3\), donc \(\boxed{x=-5\ \text{ou}\ x=1}\).</p>", ["Complète le carré."]),
    ]
    return {"n1": n1, "n2": n2, "n3": n3}

# ================================================================ M2t2 : second degré
FICHE_SD = r'''
<p class="lede"><b>But :</b> résoudre \(ax^2+bx+c=0\) avec méthode, et reconnaître les cas qui se traitent sans discriminant. Les mêmes calculs servent pour les complexes, les polynômes et l'équation caractéristique des équations différentielles.</p>
<div class="key"><b>Discriminant</b> \(\Delta=b^2-4ac\)
<ul>
<li>\(\Delta>0\) : deux solutions \(x=\dfrac{-b\pm\sqrt\Delta}{2a}\).</li>
<li>\(\Delta=0\) : une solution double \(x=-\dfrac b{2a}\).</li>
<li>\(\Delta<0\) : aucune solution réelle (mais deux solutions complexes conjuguées, voir chapitre 01).</li>
</ul>
<p>Somme et produit des solutions : \(x_1+x_2=-\dfrac ba\) et \(x_1x_2=\dfrac ca\).</p></div>
<h4>Méthode 1 : par le discriminant</h4>
<div class="ex"><b>Exemple.</b> \(2x^2-3x-2=0\).
\[\begin{aligned}&\Delta=(-3)^2-4\times2\times(-2)=25\\&x=\dfrac{3\pm5}{4}\Longrightarrow\boxed{x=2\ \text{ou}\ x=-\dfrac12}\end{aligned}\]
</div>
<div class="lesson-mount" data-lesson="mn_delta"></div>
<h4>Méthode 2 : somme et produit</h4>
<p>Si les coefficients sont petits, on cherche deux nombres de somme \(-\dfrac ba\) et de produit \(\dfrac ca\).</p>
<div class="ex"><b>Exemple.</b> \(x^2-5x+6=0\) : somme 5, produit 6, donc \(\boxed{x=2\ \text{ou}\ x=3}\).</div>
<h4>Méthode 3 : cas particuliers, sans discriminant</h4>
<div class="ex"><b>Exemple.</b>
\[\begin{aligned}&x^2-9=0\Longleftrightarrow x=3\ \text{ou}\ x=-3\\[2mm]&3x^2-6x=0\Longleftrightarrow3x(x-2)=0\Longleftrightarrow x=0\ \text{ou}\ x=2\end{aligned}\]
</div>
<h4>Quand \(\Delta<0\)</h4>
<div class="ex"><b>Exemple.</b> \(x^2+x+1=0\) : \(\Delta=1-4=-3<0\). Pas de solution réelle ; dans \(\mathbb C\) : \(x=\dfrac{-1\pm i\sqrt3}{2}\).</div>
<h4>Pièges</h4>
<div class="trap"><ul>
<li>On oublie le \(2a\) au dénominateur, ou on divise seulement \(\sqrt\Delta\) par \(2a\).</li>
<li>\(b^2\) est toujours positif : si \(b=-3\), \(b^2=9\) et non \(-9\).</li>
<li>Pour \(3x^2-6x=0\), on ne divise pas par \(x\) : on factorise.</li>
<li>Le signe de \(-b\) : pour \(b=-3\), \(-b=3\).</li>
</ul></div>
'''

def q_sd():
    n1 = [
     M("ES01 Discriminant", r"Le discriminant de \(x^2-3x+2\) est :", r"\(1\)", [(r"\(17\)", "\\(\\Delta=b^2-4ac\\) : le terme \\(4ac\\) se soustrait."), (r"\(5\)", "\\((-3)^2=9\\), puis \\(9-8=1\\)."), (r"\(-1\)", "\\(9-8=1\\), positif.")], "\\((-3)^2-4\\times1\\times2=1\\)."),
     M("ES02 Solutions", r"Les solutions de \(x^2-3x+2=0\) sont :", r"\(1\) et \(2\)", [(r"\(-1\) et \(-2\)", "Somme des solutions : \\(-\\frac ba=3\\), positive."), (r"\(3\) et \(2\)", "Produit des solutions : \\(\\frac ca=2\\)."), (r"\(1\) et \(-2\)", "Le produit vaut \\(+2\\).")], "\\(\\Delta=1\\) donc \\(x=\\dfrac{3\\pm1}{2}\\)."),
     M("ES03 Avec un coefficient dominant", r"Les solutions de \(2x^2-3x-2=0\) sont :", r"\(2\) et \(-\dfrac12\)", [(r"\(-2\) et \(\dfrac12\)", "Erreur de signe sur \\(-b\\)."), (r"\(2\) et \(\dfrac12\)", "Le produit \\(\\frac ca=-1\\) est négatif."), (r"\(1\) et \(-2\)", "Vérifie : \\(2\\times1-3-2\\neq0\\).")], "\\(\\Delta=25\\), \\(x=\\dfrac{3\\pm5}4\\)."),
     M("ES04 Pas de solution réelle", r"Dans \(\mathbb R\), l'équation \(x^2+x+1=0\) a :", r"aucune solution", [(r"deux solutions", "\\(\\Delta=1-4=-3<0\\)."), (r"une solution double", "Il faudrait \\(\\Delta=0\\)."), (r"une solution : \(x=-1\)", "Vérifie : \\(1-1+1=1\\neq0\\).")], "\\(\\Delta=-3<0\\)."),
     M("ES05 Solution double", r"L'équation \(x^2-4x+4=0\) a :", r"une solution double : \(x=2\)", [(r"deux solutions : \(2\) et \(-2\)", "C'est \\(x^2-4=0\\)."), (r"aucune solution", "\\(\\Delta=16-16=0\\)."), (r"une solution : \(x=4\)", "\\(x=-\\frac b{2a}=2\\).")], "\\(x^2-4x+4=(x-2)^2\\)."),
     M("ES06 Sans discriminant", r"Les solutions de \(3x^2-6x=0\) sont :", r"\(0\) et \(2\)", [(r"\(2\) seulement", "Diviser par \\(x\\) fait perdre la solution \\(x=0\\)."), (r"\(0\) et \(-2\)", "\\(3x-6=0\\) donne \\(x=2\\)."), (r"\(0\) et \(6\)", "\\(3x-6=0\\) donne \\(x=2\\).")], "\\(3x(x-2)=0\\)."),
     M("ES07 Somme et produit", r"Les solutions de \(x^2-7x+10=0\) sont :", r"\(2\) et \(5\)", [(r"\(-2\) et \(-5\)", "Leur somme doit valoir \\(+7\\)."), (r"\(1\) et \(10\)", "Somme 11 : il faut 7."), (r"\(3\) et \(4\)", "Produit 12 : il faut 10.")], "somme 7 et produit 10."),
    ]
    n2 = [rappel(r"<ul><li>\(\Delta=b^2-4ac\) ; \(x=\dfrac{-b\pm\sqrt\Delta}{2a}\).</li><li>Somme \(-\dfrac ba\), produit \(\dfrac ca\).</li></ul>")]
    def g1(r): return dict(a=r.randint(1, 4), b=r.randint(1, 9), c=r.randint(1, 6))
    n2.append(calc("ESA1 Discriminant", r"Calculer le discriminant de \({a}x^2-{b}x+{c}\).", "{b}*{b}-4*{a}*{c}", jeu(40, g1, 51),
        r"\(\Delta=(-{b})^2-4\times{a}\times{c}=\boxed{{=frac({b}*{b}-4*{a}*{c})}}\).", ["\\(\\Delta=b^2-4ac\\) avec \\(b=-{b}\\)."]))
    def g2(r):
        r1 = r.randint(1, 5); r2 = r1 + r.randint(1, 5); return dict(S=r1 + r2, P=r1 * r2, r1=r1, r2=r2)
    n2.append(calc("ESA2 Plus grande solution", r"Résoudre \(x^2-{S}x+{P}=0\). Donner la plus grande solution.", "{r2}", jeu(40, g2, 52),
        r"Somme \({S}\) et produit \({P}\) : les solutions sont \({r1}\) et \({r2}\). La plus grande est \({r2}\).", ["Cherche deux nombres de somme \\({S}\\) et de produit \\({P}\\)."]))
    def g3(r): return dict(a=r.randint(2, 7), b=r.randint(1, 9))
    n2.append(calc("ESA3 Solution non nulle", r"Résoudre \({a}x^2-{b}x=0\). Donner la solution non nulle.", "{b}/{a}", jeu(40, g3, 53),
        r"\(x({a}x-{b})=0\) : \(x=0\) ou \(x=\boxed{{=frac({b}/{a})}}\).", ["Factorise par \\(x\\)."]))
    def g4(r):
        a, c = r.randint(1, 4), r.randint(1, 3)
        while True:
            b = r.randint(5, 12)
            if b * b >= 4 * a * c: return dict(a=a, b=b, c=c)
    n2.append(calc("ESA4 Somme des solutions", r"Quelle est la somme des solutions de \({a}x^2-{b}x+{c}=0\) ?", "{b}/{a}", jeu(40, g4, 54),
        r"La somme vaut \(-\dfrac ba=\boxed{{=frac({b}/{a})}}\).", ["Utilise \\(x_1+x_2=-\\frac ba\\)."]))
    n3 = [rappel(r"<ul><li>Calculer \(\Delta\), puis \(\sqrt\Delta\), puis \(\dfrac{-b\pm\sqrt\Delta}{2a}\).</li></ul>"),
     cloze("ESG1 Résolution complète (TD)",
        r"<p>On résout \(2x^2-3x-2=0\).</p>"
        r"<p>1. Le discriminant vaut {1:NUMERICAL:=25#Oui : 9 + 16~%0%*#b² − 4ac avec b = −3, a = 2 et c = −2}.</p>"
        r"<p>2. La plus grande solution est {1:NUMERICAL:=2#Oui : (3 + 5) / 4~%0%*#(3 + 5) divisé par 4}.</p>"
        r"<p>3. La plus petite solution est {1:NUMERICAL:=-1/2#Oui : (3 − 5) / 4~%0%*#(3 − 5) divisé par 4}.</p>",
        r"<p><b>Corrigé.</b> \(\Delta=9+16=25\) et \(x=\dfrac{3\pm5}{4}\) : \(\boxed{x=2\ \text{ou}\ x=-\dfrac12}\).</p>", ["Pense à \\(-b=3\\) et à \\(2a=4\\)."]),
     cloze("ESG2 Somme et produit (TD)",
        r"<p>On résout \(x^2-x-6=0\) sans discriminant.</p>"
        r"<p>1. La somme des solutions vaut {1:NUMERICAL:=1#Oui : −b/a~%0%*#−b/a avec b = −1}.</p>"
        r"<p>2. Leur produit vaut {1:NUMERICAL:=-6#Oui : c/a~%0%*#c/a}.</p>"
        r"<p>3. La solution négative est {1:NUMERICAL:=-2#Oui : −2 + 3 = 1 et −2 × 3 = −6~%0%*#Cherche deux nombres de somme 1 et de produit −6}.</p>",
        r"<p><b>Corrigé.</b> Somme 1, produit \(-6\) : \(\boxed{x=-2\ \text{ou}\ x=3}\).</p>", ["Le produit est négatif : les deux solutions sont de signes contraires."]),
    ]
    return {"n1": n1, "n2": n2, "n3": n3}

# ================================================================ M2t3 : signe et inéquations
FICHE_SG = r'''
<p class="lede"><b>But :</b> déterminer le signe d'une expression et résoudre une inéquation avec un <b>tableau de signes</b>. Indispensable pour les variations, les domaines d'intégration et les extrema.</p>
<div class="key"><b>À retenir</b>
<ul>
<li>\(ax+b\) a le signe de \(a\) <b>à droite</b> de sa racine \(-\dfrac ba\), le signe contraire à gauche.</li>
<li>Un trinôme \(ax^2+bx+c\) (avec \(\Delta>0\)) a le signe de \(a\) à l'<b>extérieur</b> des racines, le signe contraire entre elles.</li>
<li>Produit et quotient : on multiplie les signes ligne par ligne. Un dénominateur ne s'annule jamais : valeur interdite, crochet ouvert.</li>
</ul></div>
<h4>Méthode 1 : signe d'une expression affine</h4>
<div class="ex"><b>Exemple.</b> \(-2x+6\) s'annule en \(x=3\) ; son coefficient \(-2\) est négatif.
\[-2x+6>0\iff x<3\]
</div>
<h4>Méthode 2 : tableau de signes d'un quotient</h4>
<p>On place les valeurs qui annulent chaque facteur, puis on applique la règle des signes.</p>
<div class="ex"><b>Exemple.</b> \(\dfrac{x-1}{x+2}\geq0\).
\[\begin{array}{c|ccccccc}x&-\infty&&-2&&1&&+\infty\\\hline x-1&&-&&-&0&+&\\x+2&&-&0&+&&+&\\\hline\dfrac{x-1}{x+2}&&+&\|&-&0&+&\end{array}\]
Le quotient est positif ou nul sur \(\boxed{\left]-\infty\,;-2\right[\,\cup\,\left[1\,;+\infty\right[}\) : \(-2\) est exclu (valeur interdite), \(1\) est inclus.
</div>
<h4>Méthode 3 : signe d'un trinôme</h4>
<div class="ex"><b>Exemple.</b> \(x^2-x-6\leq0\). Les racines sont \(-2\) et \(3\) ; le coefficient dominant est positif, donc le trinôme est négatif <b>entre</b> les racines :
\[S=\boxed{\left[-2\,;3\right]}\]
</div>
<h4>Pièges</h4>
<div class="trap"><ul>
<li>On ne multiplie jamais une inéquation par une expression dont on ne connaît pas le signe : \(\dfrac1x\leq1\) n'équivaut <b>pas</b> à \(1\leq x\). Les solutions sont \(\left]-\infty\,;0\right[\cup\left[1\,;+\infty\right[\).</li>
<li>Les valeurs interdites ont toujours un crochet ouvert.</li>
<li>Pour \(\leq\) ou \(\geq\), on inclut les racines du numérateur, mais pas celles du dénominateur.</li>
<li>Un trinôme avec \(\Delta<0\) a le signe de \(a\) partout : \(x^2+1>0\) pour tout réel \(x\).</li>
</ul></div>
'''

def q_sg():
    n1 = [
     M("EG01 Signe d'une expression affine", r"\(-2x+6>0\) pour :", r"\(x<3\)", [(r"\(x>3\)", "Le coefficient \\(-2\\) est négatif : l'expression est positive à gauche de la racine."), (r"\(x<-3\)", "La racine est \\(3\\) : \\(-2x+6=0\\)."), (r"\(x>-3\)", "La racine est \\(3\\).")], "\\(-2x>-6\\) donne \\(x<3\\) (le sens change)."),
     M("EG02 Différence de carrés", r"\(x^2-4>0\) pour :", r"\(x\in\left]-\infty\,;-2\right[\cup\left]2\,;+\infty\right[\)", [(r"\(x\in\left]-2\,;2\right[\)", "Le trinôme est négatif entre les racines."), (r"\(x>2\)", "Il y a aussi \\(x<-2\\)."), (r"\(x\in\left[-2\,;2\right]\)", "Inégalité stricte, et le trinôme est positif à l'extérieur.")], "positif à l'extérieur des racines \\(-2\\) et \\(2\\)."),
     M("EG03 Quotient", r"\(\dfrac{x-1}{x+2}\geq0\) pour :", r"\(x\in\left]-\infty\,;-2\right[\cup\left[1\,;+\infty\right[\)", [(r"\(x\in\left]-\infty\,;-2\right]\cup\left[1\,;+\infty\right[\)", "\\(-2\\) est une valeur interdite : crochet ouvert."), (r"\(x\in\left[-2\,;1\right]\)", "Le quotient est négatif entre \\(-2\\) et \\(1\\)."), (r"\(x\geq1\)", "Le quotient est aussi positif pour \\(x<-2\\).")], "tableau de signes : \\(+\\) puis \\(-\\) puis \\(+\\)."),
     M("EG04 Trinôme négatif", r"\(x^2-x-6\leq0\) pour :", r"\(x\in\left[-2\,;3\right]\)", [(r"\(x\in\left]-\infty\,;-2\right]\cup\left[3\,;+\infty\right[\)", "Le trinôme est négatif entre les racines."), (r"\(x\in\left]-2\,;3\right[\)", "Inégalité large : les racines sont incluses."), (r"\(x\in\left[-3\,;2\right]\)", "Les racines sont \\(-2\\) et \\(3\\).")], "racines \\(-2\\) et \\(3\\), coefficient dominant positif."),
     M("EG05 Coefficient dominant négatif", r"\((x-1)(3-x)>0\) pour :", r"\(x\in\left]1\,;3\right[\)", [(r"\(x\in\left]-\infty\,;1\right[\cup\left]3\,;+\infty\right[\)", "Ici le coefficient dominant est \\(-1\\) : positif entre les racines."), (r"\(x>3\)", "Pour \\(x=4\\), \\((3)(-1)<0\\)."), (r"\(x<1\)", "Pour \\(x=0\\), \\((-1)(3)<0\\).")], "le développement est \\(-x^2+4x-3\\)."),
     M("EG06 Ne pas multiplier par x", r"\(\dfrac1x\leq1\) pour :", r"\(x\in\left]-\infty\,;0\right[\cup\left[1\,;+\infty\right[\)", [(r"\(x\geq1\)", "Si \\(x<0\\), \\(\\frac1x<0\\leq1\\) : tous les négatifs conviennent."), (r"\(x\in\left]0\,;1\right]\)", "Pour \\(x=\\frac12\\), \\(\\frac1x=2>1\\)."), (r"tout réel", "\\(x=0\\) est interdit, et \\(x=\\frac12\\) ne convient pas.")], "on étudie \\(\\dfrac{1-x}{x}\\leq0\\)."),
     M("EG07 Trinôme sans racine", r"\(x^2+1>0\) pour :", r"tout réel \(x\)", [(r"aucun réel", "\\(x^2\\geq0\\) donc \\(x^2+1\\geq1\\)."), (r"\(x>0\) seulement", "Pour \\(x=-3\\), \\(x^2+1=10>0\\)."), (r"\(x\neq0\)", "Pour \\(x=0\\), \\(x^2+1=1>0\\).")], "un carré est positif ou nul."),
    ]
    n2 = [rappel(r"<ul><li>\(ax+b\) change de signe en \(-\dfrac ba\).</li><li>Trinôme : signe de \(a\) à l'extérieur des racines.</li><li>Valeur interdite : crochet ouvert.</li></ul>")]
    def g1(r): return dict(a=r.randint(2, 9), b=r.randint(1, 20))
    n2.append(calc("EGA1 Inéquation affine", r"L'inéquation \({a}x-{b}>0\) a pour solutions \(x>m\). Donner \(m\).", "{b}/{a}", jeu(40, g1, 61),
        r"\({a}x>{b}\), on divise par \({a}>0\) : \(x>\boxed{{=frac({b}/{a})}}\).", ["Isole \\(x\\) ; le sens change-t-il ?"]))
    def g2(r):
        r1 = r.randint(1, 6); return dict(r1=r1, r2=r1 + r.randint(1, 7))
    n2.append(calc("EGA2 Entiers solutions", r"Combien d'entiers vérifient \((x-{r1})(x-{r2})\leq0\) ?", "{r2}-{r1}+1", jeu(40, g2, 62),
        r"Le produit est négatif entre les racines, bornes incluses : \([{r1}\,;{r2}]\), soit \({r2}-{r1}+1=\boxed{{=frac({r2}-{r1}+1)}}\) entiers.", ["Le trinôme est négatif entre ses racines."]))
    def g3(r): return dict(a=r.randint(2, 9), b=r.randint(1, 20))
    n2.append(calc("EGA3 Sens de l'inégalité", r"L'inéquation \(-{a}x+{b}\geq0\) a pour solutions \(x\leq m\). Donner \(m\).", "{b}/{a}", jeu(40, g3, 63),
        r"\(-{a}x\geq-{b}\). On divise par \(-{a}<0\) : le sens change, \(x\leq\boxed{{=frac({b}/{a})}}\).", ["Divise par un nombre négatif."]))
    n3 = [rappel(r"<ul><li>Valeur interdite : crochet ouvert. Racine du numérateur : crochet fermé si l'inégalité est large.</li></ul>"),
     cloze("EGG1 Quotient (TD)",
        r"<p>On résout \(\dfrac{2x-1}{x+3}\geq0\).</p>"
        r"<p>1. La valeur interdite est \(x=\) {1:NUMERICAL:=-3#Oui~%0%*#Le dénominateur ne doit pas s'annuler}.</p>"
        r"<p>2. Le numérateur s'annule en \(x=\) {1:NUMERICAL:=1/2#Oui~%0%*#Résous 2x − 1 = 0}.</p>"
        r"<p>3. Pour \(x=0\), le quotient vaut \(-\dfrac13\). Il est donc {1:MULTICHOICE:=négatif entre les deux valeurs#Oui~positif entre les deux valeurs#Calcule le signe du quotient pour x = 0}.</p>"
        r"<p>4. Le nombre \(-3\) est-il solution ? {1:MULTICHOICE:=Non : c'est une valeur interdite#Oui~Oui, car le numérateur est négatif#On ne peut pas diviser par zéro}</p>",
        r"<p><b>Corrigé.</b> Tableau de signes : \(S=\boxed{\left]-\infty\,;-3\right[\cup\left[\dfrac12\,;+\infty\right[}\).</p>", ["Fais un tableau de signes."]),
     cloze("EGG2 Trinôme (TD)",
        r"<p>On résout \(x^2-2x-3>0\).</p>"
        r"<p>1. La plus petite racine est {1:NUMERICAL:=-1#Oui~%0%*#Somme 2 et produit −3}.</p>"
        r"<p>2. La plus grande racine est {1:NUMERICAL:=3#Oui~%0%*#Somme 2 et produit −3}.</p>"
        r"<p>3. Le trinôme est positif {1:MULTICHOICE:=à l'extérieur des racines#Oui : le coefficient dominant 1 est positif~entre les racines#Le coefficient dominant est positif : le trinôme est positif à l'extérieur}.</p>",
        r"<p><b>Corrigé.</b> \(S=\boxed{\left]-\infty\,;-1\right[\cup\left]3\,;+\infty\right[}\).</p>", ["Cherche les racines d'abord."]),
    ]
    return {"n1": n1, "n2": n2, "n3": n3}

# ================================================================ M2t4 : systèmes
FICHE_SY = r'''
<p class="lede"><b>But :</b> résoudre un système de deux équations à deux inconnues par <b>substitution</b> ou par <b>combinaison</b>, et savoir quand il n'a pas de solution unique. C'est la version « petite taille » du chapitre sur les systèmes linéaires.</p>
<div class="key"><b>Deux méthodes</b>
<ul>
<li><b>Substitution</b> : on exprime une inconnue avec l'autre, puis on la remplace.</li>
<li><b>Combinaison</b> : on additionne ou on soustrait les équations (après les avoir multipliées) pour éliminer une inconnue.</li>
</ul></div>
<h4>Méthode 1 : substitution</h4>
<div class="ex"><b>Exemple.</b>
\[\begin{cases}x+y=5\\2x-y=1\end{cases}\]
De la première, \(y=5-x\). Dans la seconde : \(2x-(5-x)=1\), soit \(3x=6\), donc \(x=2\) et \(y=3\).
\[S=\boxed{\{(2\,;3)\}}\]
</div>
<h4>Méthode 2 : combinaison</h4>
<div class="ex"><b>Exemple.</b>
\[\begin{cases}2x+3y=7\\4x-3y=5\end{cases}\]
On additionne : \(6x=12\), donc \(x=2\) ; puis \(3y=7-4=3\), donc \(y=1\).
\[S=\boxed{\{(2\,;1)\}}\]
</div>
<h4>Méthode 3 : un système sans solution unique</h4>
<p>Pour \(\begin{cases}ax+by=e\\cx+dy=f\end{cases}\), le système a une <b>unique solution</b> exactement quand \(ad-bc\neq0\) (c'est le déterminant du chapitre 05).</p>
<div class="ex"><b>Exemple.</b>
\[\begin{cases}x+y=1\\2x+2y=3\end{cases}\]
Ici \(ad-bc=2-2=0\). Les équations sont incompatibles (\(2x+2y=2\) et \(=3\)) : <b>aucune solution</b>. Pour \(2x+2y=2\), il y aurait une <b>infinité</b> de solutions.
</div>
<h4>Pièges</h4>
<div class="trap"><ul>
<li>On multiplie <b>toute</b> l'équation, les deux côtés.</li>
<li>Après une soustraction, attention aux signes : \(5y-(-3y)=8y\).</li>
<li>On vérifie dans <b>les deux</b> équations d'origine.</li>
<li>Une solution est un <b>couple</b> \((x\,;y)\), pas deux réponses séparées.</li>
</ul></div>
'''

def q_sy():
    n1 = [
     M("EY01 Somme et différence", r"La solution de \(\begin{cases}x+y=5\\x-y=1\end{cases}\) est :", r"\((3\,;2)\)", [(r"\((2\,;3)\)", "Les rôles de \\(x\\) et \\(y\\) sont inversés : \\(x-y=1\\)."), (r"\((4\,;1)\)", "\\(4-1=3\\neq1\\)."), (r"\((1\,;4)\)", "\\(1-4\\neq1\\).")], "en additionnant, \\(2x=6\\)."),
     M("EY02 Combinaison", r"La solution de \(\begin{cases}2x+3y=7\\4x-3y=5\end{cases}\) est :", r"\((2\,;1)\)", [(r"\((1\,;2)\)", "\\(4\\times1-3\\times2=-2\\neq5\\)."), (r"\((3\,;\tfrac13)\)", "On additionne : \\(6x=12\\)."), (r"\((2\,;-1)\)", "\\(2\\times2+3\\times(-1)=1\\neq7\\).")], "\\(6x=12\\), puis \\(3y=3\\)."),
     M("EY03 Sans solution", r"Le système \(\begin{cases}x+y=1\\2x+2y=3\end{cases}\) a :", r"aucune solution", [(r"une unique solution", "\\(ad-bc=2-2=0\\)."), (r"une infinité de solutions", "\\(2x+2y=2\\) contredit \\(2x+2y=3\\)."), (r"deux solutions", "Un système linéaire a 0, 1 ou une infinité de solutions.")], "les deux équations sont incompatibles."),
     M("EY04 Infinité de solutions", r"Le système \(\begin{cases}x+y=1\\2x+2y=2\end{cases}\) a :", r"une infinité de solutions", [(r"aucune solution", "La seconde équation est le double de la première."), (r"une unique solution", "\\(ad-bc=0\\)."), (r"la solution \((1\,;1)\)", "\\(1+1=2\\neq1\\).")], "la seconde équation est le double de la première."),
     M("EY05 Unique solution", r"Le système \(\begin{cases}ax+by=e\\cx+dy=f\end{cases}\) a une unique solution quand :", r"\(ad-bc\neq0\)", [(r"\(ad+bc\neq0\)", "C'est le déterminant \\(ad-bc\\)."), (r"\(ad-bc=0\)", "Dans ce cas, aucune solution ou une infinité."), (r"\(e\neq f\)", "Les seconds membres ne décident pas du nombre de solutions unique.")], "le déterminant est non nul."),
     M("EY06 Substitution", r"La solution de \(\begin{cases}y=2x\\x+y=9\end{cases}\) est :", r"\((3\,;6)\)", [(r"\((6\,;3)\)", "\\(y=2x\\) donne \\(y=6\\) pour \\(x=3\\)."), (r"\((4\,;5)\)", "\\(5\\neq2\\times4\\)."), (r"\((9\,;0)\)", "\\(0\\neq2\\times9\\).")], "\\(x+2x=9\\) donc \\(x=3\\)."),
    ]
    n2 = [rappel(r"<ul><li>Substitution : on isole une inconnue. Combinaison : on élimine une inconnue.</li><li>Toujours vérifier dans les deux équations.</li></ul>")]
    def g1(r): return dict(S=r.randint(2, 15), D=r.randint(1, 9))
    n2.append(calc("EYA1 Somme et différence", r"Résoudre \(\begin{cases}x+y={S}\\x-y={D}\end{cases}\). Donner \(x\).", "({S}+{D})/2", jeu(40, g1, 71),
        r"En additionnant : \(2x={S}+{D}\), donc \(x=\boxed{{=frac(({S}+{D})/2)}}\).", ["Additionne les deux équations."]))
    def g2(r): return dict(a=r.randint(2, 6), S=r.randint(2, 20))
    n2.append(calc("EYA2 Substitution", r"Résoudre \(\begin{cases}y={a}x\\x+y={S}\end{cases}\). Donner \(x\).", "{S}/(1+{a})", jeu(40, g2, 72),
        r"\(x+{a}x={S}\), donc \(x=\dfrac{{S}}{1+{a}}=\boxed{{=frac({S}/(1+{a}))}}\).", ["Remplace \\(y\\) par \\({a}x\\)."]))
    def g3(r): return dict(p=r.randint(2, 15), q=r.randint(2, 15))
    n2.append(calc("EYA3 Combinaison", r"Résoudre \(\begin{cases}2x+3y={p}\\4x-3y={q}\end{cases}\). Donner \(x\).", "({p}+{q})/6", jeu(40, g3, 73),
        r"On additionne : \(6x={p}+{q}\), donc \(x=\boxed{{=frac(({p}+{q})/6)}}\).", ["Les termes en \\(y\\) s'annulent quand on additionne."]))
    n3 = [rappel(r"<ul><li>On additionne pour éliminer une inconnue de coefficients opposés.</li></ul>"),
     cloze("EYG1 Combinaison (TD)",
        r"<p>On résout \(\begin{cases}3x+2y=12\\x-2y=4\end{cases}\).</p>"
        r"<p>1. En additionnant, \(4x=\) {1:NUMERICAL:=16#Oui : 12 + 4~%0%*#Additionne les seconds membres}.</p>"
        r"<p>2. Donc \(x=\) {1:NUMERICAL:=4#Oui~%0%*#Divise par 4}.</p>"
        r"<p>3. Alors \(y=\) {1:NUMERICAL:=0#Oui : 4 − 2y = 4~%0%*#Remplace x par 4 dans x − 2y = 4}.</p>",
        r"<p><b>Corrigé.</b> \(S=\boxed{\{(4\,;0)\}}\). Contrôle : \(3\times4+0=12\) et \(4-0=4\).</p>", ["Les termes en \\(y\\) sont opposés."]),
     cloze("EYG2 Substitution (TD)",
        r"<p>On résout \(\begin{cases}x+2y=7\\3x-y=7\end{cases}\).</p>"
        r"<p>1. De la seconde, \(y=3x-7\). En remplaçant dans la première : \(x+2(3x-7)=7\), soit \(7x=\) {1:NUMERICAL:=21#Oui : 7 + 14~%0%*#Développe, puis passe 14 de l'autre côté}.</p>"
        r"<p>2. Donc \(x=\) {1:NUMERICAL:=3#Oui~%0%*#Divise par 7}.</p>"
        r"<p>3. Alors \(y=\) {1:NUMERICAL:=2#Oui : 3 × 3 − 7~%0%*#Utilise y = 3x − 7}.</p>",
        r"<p><b>Corrigé.</b> \(S=\boxed{\{(3\,;2)\}}\). Contrôle : \(3+4=7\) et \(9-2=7\).</p>", ["Isole \\(y\\) dans la seconde équation."]),
    ]
    return {"n1": n1, "n2": n2, "n3": n3}
