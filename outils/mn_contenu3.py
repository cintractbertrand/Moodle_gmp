# -*- coding: utf-8 -*-
"""Lot 3 de la mise à niveau : fonctions de référence, dérivées, variations, trigonométrie."""
import math
from mn_contenu import rappel, calc, cloze, jeu, cop
from mn_contenu2 import M

# ================================================================ M3t1 : fonctions de référence
FICHE_FR = r'''
<p class="lede"><b>But :</b> connaître les fonctions de référence, trouver l'équation d'une droite, et déterminer le domaine de définition d'une expression. Ce sont les prérequis de toutes les études de fonctions du cours.</p>
<div class="key"><b>Les fonctions de référence</b>
<ul>
<li><b>Affine</b> \(f(x)=ax+b\) : droite de pente \(a\), d'ordonnée à l'origine \(b\).</li>
<li><b>Carré</b> \(x^2\) : paire, décroissante sur \(\left]-\infty\,;0\right]\), croissante sur \(\left[0\,;+\infty\right[\).</li>
<li><b>Cube</b> \(x^3\) : impaire, croissante sur \(\mathbb R\).</li>
<li><b>Inverse</b> \(\dfrac1x\) : définie pour \(x\neq0\), impaire, décroissante sur \(\left]-\infty\,;0\right[\) et sur \(\left]0\,;+\infty\right[\).</li>
<li><b>Racine</b> \(\sqrt x\) : définie pour \(x\geq0\), croissante.</li>
</ul></div>
<h4>Méthode 1 : équation d'une droite par deux points</h4>
<p>La pente est \(a=\dfrac{y_B-y_A}{x_B-x_A}\), puis on trouve \(b\) avec un des deux points.</p>
<div class="ex"><b>Exemple.</b> \(A(1\,;3)\) et \(B(3\,;7)\).
\[\begin{aligned}&a=\dfrac{7-3}{3-1}=2\\&3=2\times1+b\Longrightarrow b=1\end{aligned}\]
La droite est \(\boxed{y=2x+1}\).
</div>
<h4>Méthode 2 : domaine de définition</h4>
<p>On exclut les valeurs qui annulent un dénominateur ou rendent négatif ce qui est sous une racine.</p>
<div class="ex"><b>Exemple.</b>
\[\begin{aligned}&\dfrac1{x-2}\ :\ x\neq2,\ \text{donc}\ \mathbb R\setminus\{2\}\\[2mm]&\sqrt{3x-6}\ :\ 3x-6\geq0\iff x\geq2,\ \text{donc}\ \left[2\,;+\infty\right[\end{aligned}\]
</div>
<h4>Méthode 3 : parité</h4>
<p>On calcule \(f(-x)\) : si \(f(-x)=f(x)\), \(f\) est paire ; si \(f(-x)=-f(x)\), elle est impaire.</p>
<div class="ex"><b>Exemple.</b> \(f(x)=x^3-x\) : \(f(-x)=-x^3+x=-f(x)\), donc \(f\) est impaire.</div>
<h4>Pièges</h4>
<div class="trap"><ul>
<li>L'inverse n'est <b>pas</b> décroissante sur \(\mathbb R^*\) : \(-1<1\) et pourtant \(\dfrac1{-1}<\dfrac11\). Elle est décroissante sur chaque intervalle séparément.</li>
<li>\(\sqrt{x^2}=|x|\), et non \(x\).</li>
<li>La pente se calcule « différence des \(y\) sur différence des \(x\) », dans le même ordre au numérateur et au dénominateur.</li>
</ul></div>
'''

def q_fr():
    n1 = [
     M("EFR01 Pente", r"La pente de la droite passant par \(A(1\,;3)\) et \(B(3\,;7)\) est :", r"\(2\)", [(r"\(\dfrac12\)", "C'est l'inverse : \\(\\Delta y\\) au numérateur."), (r"\(-2\)", "Les deux différences sont dans le même ordre."), (r"\(4\)", "On a pris \\(7-3\\) sans diviser par \\(3-1\\).")], "\\(\\dfrac{7-3}{3-1}=2\\)."),
     M("EFR02 Équation d'une droite", r"La droite passant par \((0\,;4)\) et \((2\,;0)\) a pour équation :", r"\(y=-2x+4\)", [(r"\(y=2x+4\)", "Elle descend : pente négative."), (r"\(y=-2x\)", "Elle ne passe pas par l'origine : \\(b=4\\)."), (r"\(y=-\dfrac12x+4\)", "Pente \\(=\\dfrac{0-4}{2-0}=-2\\).")], "pente \\(-2\\), ordonnée à l'origine 4."),
     M("EFR03 Domaine d'un quotient", r"Le domaine de définition de \(\dfrac1{x-2}\) est :", r"\(\mathbb R\setminus\{2\}\)", [(r"\(\mathbb R\setminus\{-2\}\)", "Le dénominateur s'annule pour \\(x=2\\)."), (r"\(\left]2\,;+\infty\right[\)", "Les valeurs inférieures à 2 conviennent aussi."), (r"\(\mathbb R\)", "\\(x=2\\) annule le dénominateur.")], "on exclut \\(x=2\\)."),
     M("EFR04 Domaine d'une racine", r"Le domaine de \(\sqrt{3x-6}\) est :", r"\(\left[2\,;+\infty\right[\)", [(r"\(\left]2\,;+\infty\right[\)", "La racine de 0 existe : \\(x=2\\) convient."), (r"\(\left[-2\,;+\infty\right[\)", "\\(3x-6\\geq0\\) donne \\(x\\geq2\\)."), (r"\(\left]-\infty\,;2\right]\)", "Le sens de l'inégalité est inversé.")], "\\(3x-6\\geq0\\Longleftrightarrow x\\geq2\\)."),
     M("EFR05 Parité", r"La fonction \(x\mapsto x^3\) est :", r"impaire", [(r"paire", "\\((-x)^3=-x^3\\)."), (r"ni paire ni impaire", "\\(f(-x)=-f(x)\\)."), (r"décroissante", "Le cube est croissant sur \\(\\mathbb R\\).")], "\\(f(-x)=-f(x)\\)."),
     M("EFR06 Variations du carré", r"La fonction carré est croissante sur :", r"\(\left[0\,;+\infty\right[\)", [(r"\(\mathbb R\)", "Elle décroît pour \\(x<0\\)."), (r"\(\left]-\infty\,;0\right]\)", "Elle y est décroissante."), (r"\(\left[1\,;+\infty\right[\)", "Elle est déjà croissante dès 0.")], "le minimum est en 0."),
     M("EFR07 Inverse", r"Sur \(\left]0\,;+\infty\right[\), la fonction \(x\mapsto\dfrac1x\) est :", r"décroissante", [(r"croissante", "Plus \\(x\\) grandit, plus \\(\\frac1x\\) diminue."), (r"constante", "\\(\\frac12\\neq\\frac11\\)."), (r"croissante puis décroissante", "Elle est monotone sur \\(\\left]0\\,;+\\infty\\right[\\).")], "\\(\\dfrac1x\\) diminue quand \\(x\\) augmente."),
    ]
    n2 = [rappel(r"<ul><li>Pente : \(\dfrac{y_B-y_A}{x_B-x_A}\). Domaine : dénominateur non nul, sous la racine positif ou nul.</li></ul>")]
    def g1(r):
        x1 = r.randint(0, 4); return dict(x1=x1, x2=x1 + r.randint(1, 5), y1=r.randint(-4, 9), y2=r.randint(-4, 9))
    n2.append(calc("EFRA1 Pente d'une droite", r"Quelle est la pente de la droite passant par \(A({x1}\,;{y1})\) et \(B({x2}\,;{y2})\) ?", "({y2}-({y1}))/({x2}-({x1}))", jeu(40, g1, 81),
        r"\(a=\dfrac{{y2}-({y1})}{{x2}-{x1}}=\boxed{{=frac(({y2}-({y1}))/({x2}-({x1})))}}\).", ["Différence des \\(y\\) sur différence des \\(x\\)."]))
    def g2(r): return dict(a=r.randint(2, 6), x0=r.randint(1, 5), y0=r.randint(1, 15))
    n2.append(calc("EFRA2 Ordonnée à l'origine", r"Une droite de pente \({a}\) passe par \(({x0}\,;{y0})\). Quelle est son ordonnée à l'origine ?", "{y0}-{a}*{x0}", jeu(40, g2, 82),
        r"\({y0}={a}\times{x0}+b\), donc \(b={y0}-{a}\times{x0}=\boxed{{=frac({y0}-{a}*{x0})}}\).", ["Remplace \\(x\\) et \\(y\\) dans \\(y=ax+b\\)."]))
    def g3(r): return dict(a=r.randint(2, 6), b=r.randint(1, 9), c=r.randint(2, 7))
    n2.append(calc("EFRA3 Image d'un nombre", r"Soit \(f(x)={a}x+{b}\). Calculer \(f({c})\).", "{a}*{c}+{b}", jeu(40, g3, 83),
        r"\(f({c})={a}\times{c}+{b}=\boxed{{=frac({a}*{c}+{b})}}\).", ["Remplace \\(x\\) par \\({c}\\)."]))
    def g4(r):
        a, b = r.randint(2, 9), r.randint(2, 9)
        return dict(a=a, b=b)
    n2.append(calc("EFRA4 Somme d'inverses", r"Soit \(f(x)=\dfrac1x\). Calculer \(f({a})+f({b})\).", "({a}+{b})/({a}*{b})", jeu(40, g4, 84),
        r"\(\dfrac1{a}+\dfrac1{b}\) avec \(a={a}\) et \(b={b}\) : \(\dfrac{{a}+{b}}{{a}\times{b}}=\boxed{{=frac(({a}+{b})/({a}*{b}))}}\).", ["Dénominateur commun \\({a}\\times{b}\\)."]))
    n3 = [rappel(r"<ul><li>Droite par deux points : pente, puis ordonnée à l'origine avec un point.</li></ul>"),
     cloze("EFRG1 Droite et image (TD)",
        r"<p>Une droite passe par \(A(1\,;3)\) et \(B(4\,;9)\).</p>"
        r"<p>1. Sa pente vaut {1:NUMERICAL:=2#Oui : 6 sur 3~%0%*#(9 − 3) divisé par (4 − 1)}.</p>"
        r"<p>2. Son ordonnée à l'origine vaut {1:NUMERICAL:=1#Oui : 3 = 2 × 1 + b~%0%*#Remplace x = 1 et y = 3 dans y = 2x + b}.</p>"
        r"<p>3. L'image de 10 est {1:NUMERICAL:=21#Oui : 2 × 10 + 1~%0%*#Calcule 2x + 1 pour x = 10}.</p>",
        r"<p><b>Corrigé.</b> \(y=2x+1\) et \(f(10)=\boxed{21}\).</p>", ["Calcule d'abord la pente."]),
     cloze("EFRG2 Domaine (TD)",
        r"<p>On cherche le domaine de \(f(x)=\dfrac{\sqrt{x+1}}{x-3}\).</p>"
        r"<p>1. La racine impose \(x\geq\) {1:NUMERICAL:=-1#Oui : x + 1 ≥ 0~%0%*#Résous x + 1 ≥ 0}.</p>"
        r"<p>2. Le dénominateur impose \(x\neq\) {1:NUMERICAL:=3#Oui~%0%*#Résous x − 3 = 0}.</p>"
        r"<p>3. Le domaine est donc {1:MULTICHOICE:=[−1 ; 3[ ∪ ]3 ; +∞[#Oui~[−1 ; +∞[#Il faut exclure 3~]−1 ; 3[#Les bornes sont comprises et le domaine continue après 3}.</p>",
        r"<p><b>Corrigé.</b> \(D=\left[-1\,;3\right[\cup\left]3\,;+\infty\right[\).</p>", ["Deux conditions à combiner."]),
    ]
    return {"n1": n1, "n2": n2, "n3": n3}

# ================================================================ M3t2 : dériver
FICHE_DER = r'''
<p class="lede"><b>But :</b> dériver rapidement et sans erreur les fonctions usuelles, produits, quotients et composées, puis écrire une tangente. La dérivation est utilisée partout : variations, développements limités, dérivées partielles.</p>
<div class="key"><b>Dérivées usuelles</b>
<ul>
<li>\((x^n)'=nx^{n-1}\) ; \(\left(\dfrac1x\right)'=-\dfrac1{x^2}\) ; \((\sqrt x)'=\dfrac1{2\sqrt x}\).</li>
<li>\((e^x)'=e^x\) ; \((\ln x)'=\dfrac1x\) ; \((\sin x)'=\cos x\) ; \((\cos x)'=-\sin x\).</li>
</ul></div>
<div class="key"><b>Règles</b>
<ul>
<li>\((u+v)'=u'+v'\) ; \((ku)'=ku'\).</li>
<li>\((uv)'=u'v+uv'\) ; \(\left(\dfrac uv\right)'=\dfrac{u'v-uv'}{v^2}\).</li>
<li>Composée : \((e^{u})'=u'e^{u}\) ; \((u^n)'=n\,u'\,u^{n-1}\).</li>
</ul></div>
<h4>Méthode 1 : somme de puissances</h4>
<div class="ex"><b>Exemple.</b> \(f(x)=x^3-2x+5\), donc \(\boxed{f'(x)=3x^2-2}\) (la dérivée d'une constante est 0).</div>
<h4>Méthode 2 : produit et quotient</h4>
<div class="ex"><b>Exemple.</b>
\[\begin{aligned}&(x\,e^x)'=1\times e^x+x\,e^x=\boxed{(1+x)\,e^x}\\[2mm]&\left(\dfrac{x}{x+1}\right)'=\dfrac{1\times(x+1)-x\times1}{(x+1)^2}=\boxed{\dfrac1{(x+1)^2}}\end{aligned}\]
</div>
<h4>Méthode 3 : fonction composée</h4>
<div class="ex"><b>Exemple.</b>
\[\begin{aligned}&\left((2x+1)^3\right)'=3\times2\times(2x+1)^2=\boxed{6(2x+1)^2}\\[2mm]&\left(e^{-x^2}\right)'=-2x\,e^{-x^2}\end{aligned}\]
</div>
<h4>Méthode 4 : tangente</h4>
<p>La tangente en \(a\) a pour équation \(y=f'(a)(x-a)+f(a)\).</p>
<div class="ex"><b>Exemple.</b> \(f(x)=x^2\), \(a=1\) : \(f(1)=1\) et \(f'(1)=2\), donc \(y=2(x-1)+1=\boxed{2x-1}\).</div>
<h4>Pièges</h4>
<div class="trap"><ul>
<li>\((uv)'\neq u'v'\). Contre-exemple : \((x\times x)'=2x\), mais \(1\times1=1\).</li>
<li>On n'oublie pas le facteur \(u'\) d'une composée : \((e^{2x})'=2e^{2x}\).</li>
<li>Au numérateur d'un quotient : \(u'v-uv'\), dans cet ordre.</li>
<li>\((x^2)'=2x\), et non \(x\) ni \(2\).</li>
</ul></div>
'''

def q_der():
    n1 = [
     M("EDR01 Polynôme", r"\(\left(x^3-2x\right)'=\)", r"\(3x^2-2\)", [(r"\(3x^2-2x\)", "La dérivée de \\(2x\\) est 2."), (r"\(x^2-2\)", "\\((x^3)'=3x^2\\)."), (r"\(3x^3-2\)", "L'exposant baisse de 1.")], "\\((x^n)'=nx^{n-1}\\)."),
     M("EDR02 Inverse", r"\(\left(\dfrac1x\right)'=\)", r"\(-\dfrac1{x^2}\)", [(r"\(\dfrac1{x^2}\)", "Il manque le signe moins."), (r"\(\ln x\)", "\\(\\ln x\\) est une primitive de \\(\\frac1x\\), pas sa dérivée."), (r"\(-\dfrac1x\)", "\\(x^{-1}\\) donne \\(-x^{-2}\\).")], "\\(\\dfrac1x=x^{-1}\\)."),
     M("EDR03 Racine", r"\(\left(\sqrt x\right)'=\)", r"\(\dfrac1{2\sqrt x}\)", [(r"\(\dfrac1{\sqrt x}\)", "Il manque le facteur 2."), (r"\(2\sqrt x\)", "C'est l'inverse."), (r"\(\dfrac{\sqrt x}2\)", "\\(\\sqrt x=x^{1/2}\\) donne \\(\\frac12x^{-1/2}\\).")], "\\(x^{1/2}\\) donne \\(\\frac12x^{-1/2}\\)."),
     M("EDR04 Produit", r"\(\left(x\,e^x\right)'=\)", r"\((1+x)\,e^x\)", [(r"\(e^x\)", "On a dérivé \\(x\\) seulement : \\((uv)'=u'v+uv'\\)."), (r"\(x\,e^x\)", "\\(u'v\\) manque."), (r"\(e^x+x\)", "Chaque terme porte \\(e^x\\).")], "\\(u'v+uv'=e^x+xe^x\\)."),
     M("EDR05 Quotient", r"\(\left(\dfrac{x}{x+1}\right)'=\)", r"\(\dfrac1{(x+1)^2}\)", [(r"\(\dfrac1{x+1}\)", "Le dénominateur est \\(v^2\\)."), (r"\(\dfrac{2x+1}{(x+1)^2}\)", "Au numérateur : \\(u'v-uv'=(x+1)-x=1\\)."), (r"\(-\dfrac1{(x+1)^2}\)", "Le numérateur vaut \\(+1\\).")], "\\(\\dfrac{u'v-uv'}{v^2}\\)."),
     M("EDR06 Composée", r"\(\left((2x+1)^3\right)'=\)", r"\(6(2x+1)^2\)", [(r"\(3(2x+1)^2\)", "Il manque \\(u'=2\\)."), (r"\(3(2x+1)^3\)", "L'exposant baisse de 1."), (r"\(6x^2\)", "On ne développe pas : \\(u=2x+1\\).")], "\\(n\\,u'\\,u^{n-1}\\)."),
     M("EDR07 Tangente", r"La tangente à la courbe de \(x^2\) en \(x=1\) a pour équation :", r"\(y=2x-1\)", [(r"\(y=2x+1\)", "\\(y=f'(1)(x-1)+f(1)=2x-1\\)."), (r"\(y=x^2\)", "Une tangente est une droite."), (r"\(y=x-1\)", "La pente est \\(f'(1)=2\\).")], "\\(y=2(x-1)+1\\)."),
     M("EDR08 Exponentielle composée", r"\(\left(e^{2x}\right)'=\)", r"\(2e^{2x}\)", [(r"\(e^{2x}\)", "Il manque \\(u'=2\\)."), (r"\(2xe^{2x}\)", "La dérivée de \\(2x\\) est 2."), (r"\(e^{2}\)", "On ne change pas la forme de l'exposant.")], "\\((e^u)'=u'e^u\\)."),
    ]
    n2 = [rappel(r"<ul><li>\((uv)'=u'v+uv'\) ; \(\left(\dfrac uv\right)'=\dfrac{u'v-uv'}{v^2}\) ; \((e^u)'=u'e^u\).</li></ul>")]
    def g1(r): return dict(a=r.randint(1, 5), b=r.randint(1, 9), c=r.randint(1, 5))
    n2.append(calc("EDRA1 Dérivée en un point", r"Soit \(f(x)={a}x^3+{b}x\). Calculer \(f'({c})\).", "3*{a}*{c}*{c}+{b}", jeu(40, g1, 91),
        r"\(f'(x)=3\times{a}x^2+{b}\), donc \(f'({c})=\boxed{{=frac(3*{a}*{c}*{c}+{b})}}\).", ["Dérive chaque terme."]))
    def g2(r): return dict(a=r.randint(1, 9), c=r.randint(1, 6))
    n2.append(calc("EDRA2 Pente d'une tangente", r"Quelle est la pente de la tangente à \(x^2+{a}x\) en \(x={c}\) ?", "2*{c}+{a}", jeu(40, g2, 92),
        r"\(f'(x)=2x+{a}\), donc \(f'({c})=\boxed{{=frac(2*{c}+{a})}}\).", ["La pente est \\(f'({c})\\)."]))
    def g3(r): return dict(c=r.randint(2, 9))
    n2.append(calc("EDRA3 Dérivée de l'inverse", r"Soit \(f(x)=\dfrac1x\). Calculer \(f'({c})\).", "-1/({c}*{c})", jeu(40, g3, 93),
        r"\(f'(x)=-\dfrac1{x^2}\), donc \(f'({c})=\boxed{{=frac(-1/({c}*{c}))}}\).", ["\\(\\left(\\frac1x\\right)'=-\\frac1{x^2}\\)."]))
    def g4(r): return dict(a=r.randint(2, 5), b=r.randint(1, 6), c=r.randint(1, 4))
    n2.append(calc("EDRA4 Carré d'une fonction affine", r"Soit \(f(x)=({a}x+{b})^2\). Calculer \(f'({c})\).", "2*{a}*({a}*{c}+{b})", jeu(40, g4, 94),
        r"\(f'(x)=2\times{a}({a}x+{b})\), donc \(f'({c})=\boxed{{=frac(2*{a}*({a}*{c}+{b}))}}\).", ["N'oublie pas le facteur \\(u'={a}\\)."]))
    n3 = [rappel(r"<ul><li>Quotient : \(\dfrac{u'v-uv'}{v^2}\) ; tangente : \(y=f'(a)(x-a)+f(a)\).</li></ul>"),
     cloze("EDRG1 Quotient et tangente (TD)",
        r"<p>Soit \(f(x)=\dfrac{x+1}{x-1}\), avec \(u=x+1\) et \(v=x-1\).</p>"
        r"<p>1. Le numérateur de \(f'\) est \(u'v-uv'=(x-1)-(x+1)=\) {1:NUMERICAL:=-2#Oui~%0%*#Calcule (x − 1) − (x + 1)}.</p>"
        r"<p>2. Donc \(f'(3)=\dfrac{-2}{4}=\) {1:NUMERICAL:=-1/2#Oui~%0%*#v² = (3 − 1)² = 4}.</p>"
        r"<p>3. On a \(f(3)=\) {1:NUMERICAL:=2#Oui : 4 sur 2~%0%*#Calcule (3 + 1) divisé par (3 − 1)}.</p>"
        r"<p>4. La tangente en 3 coupe l'axe des ordonnées en \(y=\) {1:NUMERICAL:=7/2#Oui : −1/2 × (0 − 3) + 2~%0%*#Utilise y = f'(3)(x − 3) + f(3) avec x = 0}.</p>",
        r"<p><b>Corrigé.</b> \(f'(x)=\dfrac{-2}{(x-1)^2}\) ; \(y=-\dfrac12(x-3)+2\), soit \(y=-\dfrac12x+\dfrac72\).</p>", ["Applique la formule du quotient."]),
     cloze("EDRG2 Tangente à une parabole (TD)",
        r"<p>Soit \(f(x)=x^2+x\), tangente en \(x=1\).</p>"
        r"<p>1. \(f(1)=\) {1:NUMERICAL:=2#Oui~%0%*#1 + 1}.</p>"
        r"<p>2. \(f'(1)=\) {1:NUMERICAL:=3#Oui : 2 × 1 + 1~%0%*#f'(x) = 2x + 1}.</p>"
        r"<p>3. La tangente est \(y=3x+b\) avec \(b=\) {1:NUMERICAL:=-1#Oui : 2 = 3 + b~%0%*#Elle passe par (1, 2)}.</p>",
        r"<p><b>Corrigé.</b> \(y=3(x-1)+2=\boxed{3x-1}\).</p>", ["Pense à \\(y=f'(a)(x-a)+f(a)\\)."]),
    ]
    return {"n1": n1, "n2": n2, "n3": n3}

# ================================================================ M3t3 : variations et lecture de courbe
FICHE_VAR = r'''
<p class="lede"><b>But :</b> étudier les variations d'une fonction avec sa dérivée, dresser un tableau de variations, et lire une courbe. C'est la démarche du chapitre « Étude d'une fonction » et des plans d'étude des courbes.</p>
<div class="key"><b>À retenir</b>
<ul>
<li>\(f'>0\) sur un intervalle : \(f\) est <b>croissante</b> ; \(f'<0\) : \(f\) est <b>décroissante</b>.</li>
<li>Un <b>extremum</b> apparaît quand \(f'\) s'annule <b>en changeant de signe</b> : tangente horizontale.</li>
<li>\(f''>0\) : \(f\) est <b>convexe</b> (courbe au-dessus de ses tangentes) ; \(f''<0\) : concave.</li>
</ul></div>
<h4>Méthode 1 : tableau de variations</h4>
<p>1. Domaine. 2. Dérivée, puis factorisation. 3. Signe de \(f'\). 4. Valeurs aux points particuliers.</p>
<div class="ex"><b>Exemple.</b> \(f(x)=x^3-3x\), \(f'(x)=3x^2-3=3(x-1)(x+1)\).
\[\begin{array}{c|ccccccc}x&-\infty&&-1&&1&&+\infty\\\hline f'(x)&&+&0&-&0&+&\\\hline f&&\nearrow&2&\searrow&-2&\nearrow&\end{array}\]
Maximum local \(f(-1)=2\), minimum local \(f(1)=-2\).
</div>
<h4>Méthode 2 : lire une courbe</h4>
<ul>
<li>Image de \(a\) : on lit l'ordonnée du point d'abscisse \(a\). Antécédents de \(k\) : abscisses des points d'ordonnée \(k\).</li>
<li>Signe de \(f\) : au-dessus de l'axe des abscisses, \(f>0\).</li>
<li>Tangente horizontale en \(a\) : \(f'(a)=0\).</li>
</ul>
<h4>Méthode 3 : asymptotes et nombre de solutions</h4>
<div class="ex"><b>Exemple.</b> \(f(x)=\dfrac{2x+1}{x-1}\) : en \(\pm\infty\), \(f(x)\to2\) (asymptote horizontale \(y=2\)) ; en \(x=1\), le dénominateur s'annule (asymptote verticale \(x=1\)).</div>
<p>Pour \(f(x)=k\), on compte combien de fois la courbe coupe la droite \(y=k\) avec le tableau de variations.</p>
<h4>Pièges</h4>
<div class="trap"><ul>
<li>\(f'(a)=0\) ne suffit pas pour un extremum : pour \(f(x)=x^3\), \(f'(0)=0\) mais \(f\) est croissante sur \(\mathbb R\).</li>
<li>\(f'>0\) ne veut pas dire \(f>0\) : une fonction peut être croissante et négative.</li>
<li>On étudie toujours \(f'\) <b>sur le domaine de \(f\)</b>.</li>
</ul></div>
'''

def q_var():
    n1 = [
     M("EVA01 Lien dérivée-variations", r"Si \(f'(x)>0\) sur un intervalle, alors \(f\) est :", r"croissante sur cet intervalle", [(r"décroissante sur cet intervalle", "C'est le cas \\(f'<0\\)."), (r"positive sur cet intervalle", "Le signe de \\(f'\\) donne les variations, pas le signe de \\(f\\)."), (r"constante sur cet intervalle", "Constante : \\(f'=0\\).")], "le signe de \\(f'\\) donne le sens de variation."),
     M("EVA02 Variations d'une parabole", r"\(f(x)=x^2-4x\) est décroissante sur :", r"\(\left]-\infty\,;2\right]\)", [(r"\(\left[2\,;+\infty\right[\)", "\\(f'(x)=2x-4>0\\) pour \\(x>2\\) : croissante."), (r"\(\left]-\infty\,;4\right]\)", "\\(f'\\) s'annule en 2."), (r"\(\mathbb R\)", "Une parabole a un minimum.")], "\\(f'(x)=2x-4<0\\) pour \\(x<2\\)."),
     M("EVA03 Minimum local", r"Le minimum local de \(f(x)=x^3-3x\) vaut :", r"\(-2\)", [(r"\(2\)", "C'est le maximum local, en \\(x=-1\\)."), (r"\(1\)", "C'est l'abscisse du minimum."), (r"\(0\)", "\\(f(1)=1-3=-2\\).")], "\\(f(1)=1-3=-2\\)."),
     M("EVA04 Tangente horizontale", r"Pour \(f(x)=x^3\), au point \(x=0\) :", r"\(f'(0)=0\) mais il n'y a pas d'extremum", [(r"il y a un minimum", "\\(f\\) est croissante sur \\(\\mathbb R\\)."), (r"il y a un maximum", "\\(f\\) est croissante sur \\(\\mathbb R\\)."), (r"\(f'(0)\neq0\)", "\\(f'(x)=3x^2\\) s'annule en 0.")], "\\(f'\\) ne change pas de signe."),
     M("EVA05 Nombre de solutions", r"L'équation \(x^3-3x=0\) a :", r"\(3\) solutions", [(r"\(1\) solution", "\\(x(x^2-3)=0\\)."), (r"\(2\) solutions", "\\(0\\), \\(\\sqrt3\\) et \\(-\\sqrt3\\)."), (r"aucune solution", "\\(x=0\\) convient.")], "\\(x(x-\\sqrt3)(x+\\sqrt3)=0\\)."),
     M("EVA06 Asymptote horizontale", r"La courbe de \(f(x)=\dfrac{2x+1}{x-1}\) a pour asymptote horizontale :", r"\(y=2\)", [(r"\(y=1\)", "\\(\\dfrac{2x+1}{x-1}\\sim\\dfrac{2x}{x}=2\\)."), (r"\(y=-1\)", "En \\(\\pm\\infty\\), le rapport des termes dominants vaut 2."), (r"\(x=2\)", "C'est une droite verticale : l'asymptote verticale est \\(x=1\\).")], "limite \\(\\dfrac21=2\\)."),
     M("EVA07 Convexité", r"Si \(f''(x)>0\) sur un intervalle, \(f\) est :", r"convexe", [(r"concave", "Concave : \\(f''<0\\)."), (r"croissante", "C'est \\(f'\\) qui donne la croissance."), (r"constante", "Constante : \\(f'=0\\).")], "\\(f'\\) est croissante, la courbe est au-dessus de ses tangentes."),
    ]
    n2 = [rappel(r"<ul><li>\(f'\) donne les variations ; l'extremum a lieu quand \(f'\) change de signe.</li></ul>")]
    def g1(r): return dict(a=2 * r.randint(1, 6))
    n2.append(calc("EVAA1 Abscisse du minimum", r"Pour quelle valeur de \(x\) la fonction \(x^2-{a}x\) est-elle minimale ?", "{a}/2", jeu(40, g1, 101),
        r"\(f'(x)=2x-{a}\) s'annule en \(x=\boxed{{=frac({a}/2)}}\).", ["Résous \\(f'(x)=0\\)."]))
    def g2(r): return dict(a=2 * r.randint(1, 7))
    n2.append(calc("EVAA2 Valeur du minimum", r"Quelle est la valeur minimale de \(x^2-{a}x\) ?", "-({a}/2)*({a}/2)", jeu(40, g2, 102),
        r"Minimum en \(x=\dfrac{{a}}2\) : \(\left(\dfrac{{a}}2\right)^2-{a}\times\dfrac{{a}}2=\boxed{{=frac(-({a}/2)*({a}/2))}}\).", ["Calcule \\(f\\) au point où \\(f'\\) s'annule."]))
    def g3(r):
        c, d = r.randint(2, 6), r.randint(1, 6); return dict(a=r.randint(1, 9), b=r.randint(1, 9), c=c, d=d)
    n2.append(calc("EVAA3 Asymptote horizontale", r"La courbe de \(\dfrac{{a}x+{b}}{{c}x+{d}}\) a une asymptote horizontale \(y=\ell\). Donner \(\ell\).", "{a}/{c}", jeu(40, g3, 103),
        r"En \(\pm\infty\), \(f(x)\sim\dfrac{{a}x}{{c}x}\), donc \(\ell=\boxed{{=frac({a}/{c})}}\).", ["Garde les termes dominants."]))
    n3 = [rappel(r"<ul><li>Dérivée, factorisation, signe, valeurs aux points particuliers.</li></ul>"),
     cloze("EVAG1 Étude de x^3 − 3x (TD)",
        r"<p>Soit \(f(x)=x^3-3x\).</p>"
        r"<p>1. On a \(f'(x)=3x^2-k\) avec \(k=\) {1:NUMERICAL:=3#Oui~%0%*#La dérivée de 3x est 3}.</p>"
        r"<p>2. \(f'\) s'annule en \(x=-1\) et en \(x=\) {1:NUMERICAL:=1#Oui : 3x² − 3 = 0~%0%*#Résous 3x² = 3}.</p>"
        r"<p>3. \(f(-1)=\) {1:NUMERICAL:=2#Oui : −1 + 3~%0%*#(−1)³ − 3 × (−1)}.</p>"
        r"<p>4. \(f(1)=\) {1:NUMERICAL:=-2#Oui : 1 − 3~%0%*#1³ − 3 × 1}.</p>",
        r"<p><b>Corrigé.</b> \(f\) croît sur \(\left]-\infty\,;-1\right]\), décroît sur \(\left[-1\,;1\right]\), croît ensuite : \(\boxed{f(-1)=2\ \text{(max local)},\ f(1)=-2\ \text{(min local)}}\).</p>", ["Factorise \\(f'\\)."]),
     cloze("EVAG2 Parabole (TD)",
        r"<p>Soit \(f(x)=x^2-4x+3\).</p>"
        r"<p>1. Le sommet est en \(x=\) {1:NUMERICAL:=2#Oui : f'(x) = 2x − 4~%0%*#Résous f'(x) = 0}.</p>"
        r"<p>2. La valeur du minimum est \(f(2)=\) {1:NUMERICAL:=-1#Oui : 4 − 8 + 3~%0%*#Calcule 2² − 4 × 2 + 3}.</p>"
        r"<p>3. La plus petite solution de \(f(x)=0\) est {1:NUMERICAL:=1#Oui : (x − 1)(x − 3)~%0%*#Somme 4 et produit 3}.</p>",
        r"<p><b>Corrigé.</b> \(f(x)=(x-2)^2-1\) : minimum \(-1\) en \(2\), solutions \(1\) et \(3\).</p>", ["Utilise la dérivée."]),
    ]
    return {"n1": n1, "n2": n2, "n3": n3}

# ================================================================ M4t1 : cercle trigonométrique
FICHE_TRI = r'''
<p class="lede"><b>But :</b> convertir degrés et radians, connaître les valeurs remarquables de \(\cos\) et \(\sin\) et résoudre une équation trigonométrique simple. C'est la base des complexes (forme exponentielle), des arcsin/arccos et des polaires.</p>
<div class="key"><b>À retenir</b>
<ul>
<li>\(\pi\ \text{rad}=180^\circ\). Un angle \(\theta\) du cercle trigonométrique a pour point \((\cos\theta\,;\sin\theta)\).</li>
<li>\(\cos^2\theta+\sin^2\theta=1\) ; \(\cos\) est paire, \(\sin\) est impaire ; périodes \(2\pi\).</li>
</ul>
\[\begin{array}{c|ccccc}\theta&0&\frac\pi6&\frac\pi4&\frac\pi3&\frac\pi2\\\hline\cos\theta&1&\frac{\sqrt3}2&\frac{\sqrt2}2&\frac12&0\\\sin\theta&0&\frac12&\frac{\sqrt2}2&\frac{\sqrt3}2&1\end{array}\]
</div>
<h4>Méthode 1 : convertir</h4>
<p>On multiplie par \(\dfrac{\pi}{180}\) pour aller vers les radians.</p>
<div class="ex"><b>Exemple.</b> \(135^\circ=135\times\dfrac\pi{180}=\boxed{\dfrac{3\pi}4}\).</div>
<h4>Méthode 2 : autres angles par symétrie</h4>
<div class="ex"><b>Exemple.</b> On se ramène au premier quadrant avec \(\cos(\pi-x)=-\cos x\) et \(\sin(\pi-x)=\sin x\).
\[\begin{aligned}&\cos\dfrac{2\pi}3=\cos\left(\pi-\dfrac\pi3\right)=\boxed{-\dfrac12}\\[2mm]&\sin\dfrac{5\pi}6=\sin\dfrac\pi6=\boxed{\dfrac12}\end{aligned}\]
</div>
<h4>Méthode 3 : équations \(\cos x=a\) et \(\sin x=a\)</h4>
<div class="ex"><b>Exemple.</b> Sur \(\left[0\,;2\pi\right[\) :
\[\begin{aligned}&\cos x=\dfrac12\iff x=\dfrac\pi3\ \text{ou}\ x=\dfrac{5\pi}3\\[2mm]&\sin x=\dfrac12\iff x=\dfrac\pi6\ \text{ou}\ x=\dfrac{5\pi}6\end{aligned}\]
Sur \(\mathbb R\), on ajoute \(2k\pi\) avec \(k\in\mathbb Z\).
</div>
<h4>Pièges</h4>
<div class="trap"><ul>
<li>Deux solutions par tour : l'angle et son symétrique (\(-x\) pour \(\cos\), \(\pi-x\) pour \(\sin\)).</li>
<li>Calculatrice en degrés ou en radians : vérifier le mode.</li>
<li>\(\cos^2x\) signifie \((\cos x)^2\), et non \(\cos(x^2)\).</li>
</ul></div>
'''

def q_tri():
    n1 = [
     M("ETR01 Degrés vers radians", r"\(30^\circ\) vaut, en radians :", r"\(\dfrac\pi6\)", [(r"\(\dfrac\pi3\)", "\\(60^\\circ=\\frac\\pi3\\)."), (r"\(\dfrac\pi4\)", "\\(45^\\circ=\\frac\\pi4\\)."), (r"\(\dfrac\pi{12}\)", "\\(15^\\circ=\\frac\\pi{12}\\).")], "\\(\\dfrac{30}{180}\\pi=\\dfrac\\pi6\\)."),
     M("ETR02 Cosinus remarquable", r"\(\cos\dfrac\pi3=\)", r"\(\dfrac12\)", [(r"\(\dfrac{\sqrt3}2\)", "C'est \\(\\sin\\frac\\pi3\\)."), (r"\(\dfrac{\sqrt2}2\)", "C'est \\(\\cos\\frac\\pi4\\)."), (r"\(1\)", "C'est \\(\\cos0\\).")], "valeur remarquable."),
     M("ETR03 Sinus remarquable", r"\(\sin\dfrac\pi4=\)", r"\(\dfrac{\sqrt2}2\)", [(r"\(\dfrac12\)", "C'est \\(\\sin\\frac\\pi6\\)."), (r"\(\dfrac{\sqrt3}2\)", "C'est \\(\\sin\\frac\\pi3\\)."), (r"\(1\)", "C'est \\(\\sin\\frac\\pi2\\).")], "\\(\\cos\\frac\\pi4=\\sin\\frac\\pi4\\)."),
     M("ETR04 Symétrie", r"\(\cos\dfrac{2\pi}3=\)", r"\(-\dfrac12\)", [(r"\(\dfrac12\)", "\\(\\frac{2\\pi}3\\) est dans le 2e quadrant : cosinus négatif."), (r"\(-\dfrac{\sqrt3}2\)", "C'est \\(\\cos\\frac{5\\pi}6\\)."), (r"\(\dfrac{\sqrt3}2\)", "C'est \\(\\sin\\frac{2\\pi}3\\).")], "\\(\\cos(\\pi-\\frac\\pi3)=-\\cos\\frac\\pi3\\)."),
     M("ETR05 Sinus et symétrie", r"\(\sin\dfrac{5\pi}6=\)", r"\(\dfrac12\)", [(r"\(-\dfrac12\)", "Le sinus est positif au 2e quadrant."), (r"\(\dfrac{\sqrt3}2\)", "C'est \\(\\sin\\frac{2\\pi}3\\)."), (r"\(-\dfrac{\sqrt3}2\)", "Le sinus est positif au 2e quadrant.")], "\\(\\sin(\\pi-\\frac\\pi6)=\\sin\\frac\\pi6\\)."),
     M("ETR06 Conversion", r"\(135^\circ\) vaut, en radians :", r"\(\dfrac{3\pi}4\)", [(r"\(\dfrac{2\pi}3\)", "\\(120^\\circ=\\frac{2\\pi}3\\)."), (r"\(\dfrac{5\pi}6\)", "\\(150^\\circ=\\frac{5\\pi}6\\)."), (r"\(\dfrac{3\pi}2\)", "\\(270^\\circ=\\frac{3\\pi}2\\).")], "\\(\\dfrac{135}{180}=\\dfrac34\\)."),
     M("ETR07 Imparité", r"\(\sin\left(-\dfrac\pi6\right)=\)", r"\(-\dfrac12\)", [(r"\(\dfrac12\)", "Le sinus est impair."), (r"\(-\dfrac{\sqrt3}2\)", "\\(\\sin\\frac\\pi6=\\frac12\\)."), (r"\(0\)", "\\(-\\frac\\pi6\\) n'est pas un multiple de \\(\\pi\\).")], "\\(\\sin(-x)=-\\sin x\\)."),
     M("ETR08 Équation", r"Sur \(\left[0\,;\dfrac\pi2\right]\), la solution de \(\cos x=\dfrac{\sqrt3}2\) est :", r"\(x=\dfrac\pi6\)", [(r"\(x=\dfrac\pi3\)", "\\(\\cos\\frac\\pi3=\\frac12\\)."), (r"\(x=\dfrac\pi4\)", "\\(\\cos\\frac\\pi4=\\frac{\\sqrt2}2\\)."), (r"\(x=\dfrac\pi2\)", "\\(\\cos\\frac\\pi2=0\\).")], "valeur remarquable."),
    ]
    n2 = [rappel(r"<ul><li>\(\pi\) rad \(=180^\circ\) ; \(\cos^2+\sin^2=1\) ; \(\cos(\pi-x)=-\cos x\) ; \(\sin(\pi-x)=\sin x\).</li></ul>")]
    def g1(r): return dict(d=r.choice([30, 45, 60, 90, 120, 135, 150, 180]))
    n2.append(calc("ETRA1 Degrés en radians", r"Un angle de \({d}^\circ\) vaut \(k\pi\) radians. Donner \(k\).", "{d}/180", jeu(40, g1, 111),
        r"\({d}^\circ={d}\times\dfrac\pi{180}\), donc \(k=\boxed{{=frac({d}/180)}}\).", ["\\(180^\\circ=\\pi\\)."]))
    P = [(3, 5), (4, 5), (5, 13), (12, 13), (8, 17), (15, 17)]
    def g2(r): p, q = r.choice(P); return dict(p=p, q=q)
    n2.append(calc("ETRA2 Carré du sinus", r"Si \(\cos\theta=\dfrac{{p}}{{q}}\), calculer \(\sin^2\theta\).", "1-({p}/{q})*({p}/{q})", jeu(40, g2, 112),
        r"\(\sin^2\theta=1-\dfrac{{p}^2}{{q}^2}=\boxed{{=frac(1-({p}/{q})*({p}/{q}))}}\).", ["\\(\\cos^2\\theta+\\sin^2\\theta=1\\)."]))
    n2.append(calc("ETRA3 Cosinus de π − θ", r"Si \(\cos\theta=\dfrac{{p}}{{q}}\), calculer \(\cos(\pi-\theta)\).", "-{p}/{q}", jeu(40, g2, 113),
        r"\(\cos(\pi-\theta)=-\cos\theta=\boxed{{=frac(-{p}/{q})}}\).", ["\\(\\cos(\\pi-x)=-\\cos x\\)."]))
    n3 = [rappel(r"<ul><li>Sur \([0\,;2\pi[\), il y a deux solutions : l'angle et son symétrique.</li></ul>"),
     cloze("ETRG1 Équation en cosinus (TD)",
        r"<p>On résout \(2\cos x-1=0\) sur \([0\,;2\pi[\).</p>"
        r"<p>1. On obtient \(\cos x=\) {1:NUMERICAL:=1/2#Oui~%0%*#Isole cos x}.</p>"
        r"<p>2. La première solution est \(x=\dfrac\pi k\) avec \(k=\) {1:NUMERICAL:=3#Oui : cos(π/3) = 1/2~%0%*#Valeur remarquable}.</p>"
        r"<p>3. L'autre solution est \(2\pi-\dfrac\pi3=\dfrac{m\pi}3\) avec \(m=\) {1:NUMERICAL:=5#Oui : 6 − 1~%0%*#2π = 6π/3}.</p>",
        r"<p><b>Corrigé.</b> \(S=\boxed{\left\{\dfrac\pi3\,;\dfrac{5\pi}3\right\}}\).</p>", ["Le cosinus est pair : l'autre solution est \\(-\\frac\\pi3\\), soit \\(2\\pi-\\frac\\pi3\\)."]),
     cloze("ETRG2 Équation en sinus (TD)",
        r"<p>On résout \(2\sin x=1\) sur \([0\,;2\pi[\).</p>"
        r"<p>1. On obtient \(\sin x=\) {1:NUMERICAL:=1/2#Oui~%0%*#Divise par 2}.</p>"
        r"<p>2. La plus petite solution est \(\dfrac\pi k\) avec \(k=\) {1:NUMERICAL:=6#Oui~%0%*#sin(π/6) = 1/2}.</p>"
        r"<p>3. L'autre solution est \(\pi-\dfrac\pi6=\dfrac{m\pi}6\) avec \(m=\) {1:NUMERICAL:=5#Oui : 6 − 1~%0%*#π = 6π/6}.</p>",
        r"<p><b>Corrigé.</b> \(S=\boxed{\left\{\dfrac\pi6\,;\dfrac{5\pi}6\right\}}\).</p>", ["Le sinus vérifie \\(\\sin(\\pi-x)=\\sin x\\)."]),
    ]
    return {"n1": n1, "n2": n2, "n3": n3}

# ================================================================ M4t2 : formules trigonométriques
FICHE_FOR = r'''
<p class="lede"><b>But :</b> utiliser les formules d'addition, de duplication et de linéarisation pour calculer des valeurs exactes et simplifier des intégrales. Elles servent dans les complexes (Moivre, Euler), les intégrales trigonométriques et Laplace.</p>
<div class="key"><b>Formules</b>
<ul>
<li>\(\cos(a+b)=\cos a\cos b-\sin a\sin b\) ; \(\sin(a+b)=\sin a\cos b+\cos a\sin b\).</li>
<li>\(\sin2a=2\sin a\cos a\) ; \(\cos2a=\cos^2a-\sin^2a=2\cos^2a-1=1-2\sin^2a\).</li>
<li>Linéarisation : \(\cos^2a=\dfrac{1+\cos2a}{2}\) et \(\sin^2a=\dfrac{1-\cos2a}{2}\).</li>
</ul></div>
<h4>Méthode 1 : valeur exacte par somme ou différence</h4>
<div class="ex"><b>Exemple.</b>
\[\begin{aligned}\cos\dfrac\pi{12}&=\cos\left(\dfrac\pi3-\dfrac\pi4\right)\\&=\dfrac12\times\dfrac{\sqrt2}2+\dfrac{\sqrt3}2\times\dfrac{\sqrt2}2\\&=\boxed{\dfrac{\sqrt2+\sqrt6}4}\end{aligned}\]
</div>
<h4>Méthode 2 : connaître \(\cos x\), trouver le reste</h4>
<div class="ex"><b>Exemple.</b> \(\cos x=\dfrac35\) avec \(x\in\left[0\,;\dfrac\pi2\right]\) : \(\sin^2x=1-\dfrac9{25}=\dfrac{16}{25}\), donc \(\sin x=\dfrac45\) (positif).
\[\sin2x=2\times\dfrac45\times\dfrac35=\boxed{\dfrac{24}{25}}\qquad\cos2x=2\times\dfrac9{25}-1=\boxed{-\dfrac7{25}}\]
</div>
<h4>Méthode 3 : linéariser avant d'intégrer</h4>
<div class="ex"><b>Exemple.</b>
\[\int_0^\pi\cos^2x\,dx=\int_0^\pi\dfrac{1+\cos2x}2\,dx=\left[\dfrac x2+\dfrac{\sin2x}4\right]_0^\pi=\boxed{\dfrac\pi2}\]
</div>
<h4>Pièges</h4>
<div class="trap"><ul>
<li>\(\cos(a+b)\neq\cos a+\cos b\), et \(\cos2a\neq2\cos a\).</li>
<li>Le signe de \(\sin a\sin b\) dans \(\cos(a+b)\) est <b>moins</b>.</li>
<li>Après avoir calculé \(\sin^2x\), on choisit le signe de \(\sin x\) avec l'intervalle donné.</li>
</ul></div>
'''

def q_for():
    n1 = [
     M("EFO01 Relation fondamentale", r"\(\cos^2x+\sin^2x=\)", r"\(1\)", [(r"\(0\)", "La somme des carrés ne peut pas être nulle partout."), (r"\(2\)", "C'est faux pour \\(x=0\\) : \\(1+0\\)."), (r"\(\cos2x\)", "\\(\\cos2x=\\cos^2x-\\sin^2x\\).")], "le cercle trigonométrique est de rayon 1."),
     M("EFO02 Duplication du cosinus", r"\(\cos2x=\)", r"\(2\cos^2x-1\)", [(r"\(2\cos x\)", "Un facteur 2 n'est pas permis."), (r"\(2\sin x\cos x\)", "C'est \\(\\sin2x\\)."), (r"\(\cos^2x+\sin^2x\)", "Cela vaut toujours 1.")], "\\(\\cos2x=\\cos^2x-\\sin^2x=2\\cos^2x-1\\)."),
     M("EFO03 Duplication du sinus", r"\(\sin2x=\)", r"\(2\sin x\cos x\)", [(r"\(2\sin x\)", "On ne double pas le sinus."), (r"\(\sin^2x\)", "Ce n'est pas la bonne formule."), (r"\(\cos^2x-\sin^2x\)", "C'est \\(\\cos2x\\).")], "formule de duplication."),
     M("EFO04 Addition", r"\(\cos(a+b)=\)", r"\(\cos a\cos b-\sin a\sin b\)", [(r"\(\cos a\cos b+\sin a\sin b\)", "C'est \\(\\cos(a-b)\\)."), (r"\(\cos a+\cos b\)", "Le cosinus n'est pas additif."), (r"\(\sin a\cos b+\cos a\sin b\)", "C'est \\(\\sin(a+b)\\).")], "formule d'addition."),
     M("EFO05 Linéarisation", r"\(\sin^2x=\)", r"\(\dfrac{1-\cos2x}2\)", [(r"\(\dfrac{1+\cos2x}2\)", "C'est \\(\\cos^2x\\)."), (r"\(1-\cos2x\)", "Il manque la division par 2."), (r"\(\dfrac{\sin2x}2\)", "Ce n'est pas la linéarisation de \\(\\sin^2x\\).")], "\\(\\cos2x=1-2\\sin^2x\\)."),
     M("EFO06 Valeur manquante", r"Si \(\cos x=\dfrac35\) et \(x\in\left[0\,;\dfrac\pi2\right]\), alors \(\sin x=\)", r"\(\dfrac45\)", [(r"\(-\dfrac45\)", "Sur \\(\\left[0\\,;\\frac\\pi2\\right]\\), le sinus est positif."), (r"\(\dfrac25\)", "\\(\\sin^2x=1-\\frac9{25}=\\frac{16}{25}\\)."), (r"\(\dfrac{16}{25}\)", "C'est \\(\\sin^2x\\) : il manque la racine.")], "\\(\\sin^2x=1-\\dfrac9{25}\\)."),
     M("EFO07 Valeur exacte", r"\(\cos\dfrac\pi{12}=\)", r"\(\dfrac{\sqrt2+\sqrt6}4\)", [(r"\(\dfrac{\sqrt6-\sqrt2}4\)", "C'est \\(\\sin\\frac\\pi{12}\\)."), (r"\(\dfrac12\)", "\\(\\cos\\frac\\pi3=\\frac12\\) : on cherche \\(\\cos\\frac\\pi{12}\\)."), (r"\(\dfrac{\sqrt3}2\)", "C'est \\(\\cos\\frac\\pi6\\).")], "\\(\\cos(\\frac\\pi3-\\frac\\pi4)\\)."),
    ]
    n2 = [rappel(r"<ul><li>\(\cos2x=2\cos^2x-1\) ; \(\sin2x=2\sin x\cos x\) ; \(\cos^2x=\dfrac{1+\cos2x}{2}\).</li></ul>")]
    P = [(3, 5), (4, 5), (5, 13), (12, 13), (8, 17), (15, 17)]
    def g1(r): p, q = r.choice(P); return dict(p=p, q=q)
    n2.append(calc("EFOA1 Cosinus de 2x", r"Si \(\cos x=\dfrac{{p}}{{q}}\), calculer \(\cos2x\).", "2*({p}/{q})*({p}/{q})-1", jeu(40, g1, 121),
        r"\(\cos2x=2\cos^2x-1=\boxed{{=frac(2*({p}/{q})*({p}/{q})-1)}}\).", ["Utilise \\(\\cos2x=2\\cos^2x-1\\)."]))
    T = [(3, 4, 5), (4, 3, 5), (5, 12, 13), (12, 5, 13), (8, 15, 17), (15, 8, 17)]
    def g2(r): p, s, q = r.choice(T); return dict(p=p, s=s, q=q)
    n2.append(calc("EFOA2 Sinus de 2x", r"Si \(x\in\left[0\,;\dfrac\pi2\right]\), \(\cos x=\dfrac{{p}}{{q}}\) et \(\sin x=\dfrac{{s}}{{q}}\), calculer \(\sin2x\).", "2*({p}/{q})*({s}/{q})", jeu(40, g2, 122),
        r"\(\sin2x=2\sin x\cos x=\boxed{{=frac(2*({p}/{q})*({s}/{q}))}}\).", ["\\(\\sin2x=2\\sin x\\cos x\\)."]))
    def g3(r): return dict(a=r.randint(1, 5), b=r.randint(6, 9))
    n2.append(calc("EFOA3 Linéarisation", r"Si \(\cos2x=\dfrac{{a}}{{b}}\), calculer \(\cos^2x\).", "(1+{a}/{b})/2", jeu(40, g3, 123),
        r"\(\cos^2x=\dfrac{1+\cos2x}2=\boxed{{=frac((1+{a}/{b})/2)}}\).", ["\\(\\cos^2x=\\dfrac{1+\\cos2x}2\\)."]))
    n3 = [rappel(r"<ul><li>Du cosinus, on déduit \(\sin^2\), puis \(\sin\) avec le bon signe, puis les formules de duplication.</li></ul>"),
     cloze("EFOG1 Angle double (TD)",
        r"<p>On sait que \(\cos x=\dfrac35\) avec \(x\in\left[0\,;\dfrac\pi2\right]\).</p>"
        r"<p>1. Alors \(\sin x=\) {1:NUMERICAL:=4/5#Oui : 1 − 9/25 = 16/25~%0%*#sin²x = 1 − cos²x}.</p>"
        r"<p>2. Donc \(\sin2x=2\sin x\cos x=\) {1:NUMERICAL:=24/25#Oui~%0%*#2 × 4/5 × 3/5}.</p>"
        r"<p>3. Et \(\cos2x=2\cos^2x-1=\) {1:NUMERICAL:=-7/25#Oui : 18/25 − 1~%0%*#2 × 9/25 − 1}.</p>",
        r"<p><b>Corrigé.</b> \(\sin x=\dfrac45\), \(\sin2x=\dfrac{24}{25}\), \(\cos2x=-\dfrac7{25}\). Contrôle : \(\left(\dfrac{24}{25}\right)^2+\left(\dfrac7{25}\right)^2=1\).</p>", ["Commence par \\(\\sin x\\)."]),
     cloze("EFOG2 Linéariser (TD)",
        r"<p>On calcule \(\displaystyle\int_0^\pi\cos^2x\,dx\).</p>"
        r"<p>1. On linéarise : \(\cos^2x=\dfrac{1+\cos(kx)}{2}\) avec \(k=\) {1:NUMERICAL:=2#Oui~%0%*#Formule de duplication}.</p>"
        r"<p>2. Une primitive est \(\dfrac x2+\dfrac{\sin2x}{m}\) avec \(m=\) {1:NUMERICAL:=4#Oui : 2 × 2~%0%*#La primitive de cos(2x)/2 est sin(2x)/4}.</p>"
        r"<p>3. L'intégrale vaut \(\dfrac\pi n\) avec \(n=\) {1:NUMERICAL:=2#Oui : π/2 + 0 − 0~%0%*#sin(2π) = sin(0) = 0}.</p>",
        r"<p><b>Corrigé.</b> \(\left[\dfrac x2+\dfrac{\sin2x}4\right]_0^\pi=\boxed{\dfrac\pi2}\).</p>", ["Linéarise avant d'intégrer."]),
    ]
    return {"n1": n1, "n2": n2, "n3": n3}
