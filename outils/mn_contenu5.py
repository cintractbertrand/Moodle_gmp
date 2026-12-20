# -*- coding: utf-8 -*-
"""Lot 5 : compléments collège (proportionnalité, mise en équation, fractions littérales, Pythagore/Thalès, aires/volumes)."""
from mn_contenu import rappel, calc, cloze, jeu
from mn_contenu2 import M

def Q(name, text, good, bads, fb):
    """bads : liste de textes (retour générique)."""
    return M(name, text, good, [(b, "Revois la méthode de la fiche.") for b in bads], fb)

# ============================================================ M7t1 proportionnalité et pourcentages
FICHE_PROP = r'''
<p class="lede"><b>But :</b> passer d'un pourcentage à un coefficient, calculer une évolution et reconnaître une situation proportionnelle. Ces gestes servent partout (incertitudes, rendements, tolérances).</p>
<div class="key"><b>À retenir</b>
<ul>
<li>\(p\,\%\) de \(N\) : \(\dfrac{p}{100}\times N\).</li>
<li>Augmenter de \(p\,\%\) : multiplier par \(1+\dfrac p{100}\). Diminuer de \(p\,\%\) : multiplier par \(1-\dfrac p{100}\).</li>
<li>Situation proportionnelle : le quotient \(\dfrac yx\) est constant (produit en croix).</li>
</ul></div>
<h4>Méthode 1 : pourcentage d'une quantité</h4>
<div class="ex"><b>Exemple.</b> \(15\,\%\) de \(80\) : \(\dfrac{15}{100}\times80=\boxed{12}\).</div>
<h4>Méthode 2 : évolution</h4>
<div class="ex"><b>Exemple.</b> Un prix de \(50\) augmente de \(20\,\%\) : \(50\times1{,}2=\boxed{60}\). Puis il baisse de \(20\,\%\) : \(60\times0{,}8=48\).</div>
<h4>Méthode 3 : produit en croix</h4>
<div class="ex"><b>Exemple.</b> \(3\) kg coûtent \(12\) euros ; \(5\) kg coûtent \(\dfrac{5\times12}{3}=\boxed{20}\) euros.</div>
<h4>Pièges</h4>
<div class="trap"><ul>
<li>Une hausse de \(20\,\%\) suivie d'une baisse de \(20\,\%\) ne ramène pas au prix de départ.</li>
<li>Baisser de \(p\,\%\) : on multiplie par \(1-\dfrac p{100}\), on ne soustrait pas \(p\).</li>
</ul></div>
'''
def q_prop():
    n1 = [
     Q("EP01 Pourcentage", r"\(15\,\%\) de \(80\) vaut :", r"\(12\)", [r"\(15\)", r"\(65\)", r"\(1{,}2\)"], "\\(0{,}15\\times80\\)."),
     Q("EP02 Coefficient", r"Augmenter de \(20\,\%\) revient à multiplier par :", r"\(1{,}2\)", [r"\(0{,}2\)", r"\(20\)", r"\(0{,}8\)"], "\\(1+0{,}2\\)."),
     Q("EP03 Baisse", r"Diminuer de \(30\,\%\) revient à multiplier par :", r"\(0{,}7\)", [r"\(0{,}3\)", r"\(1{,}3\)", r"\(-0{,}3\)"], "\\(1-0{,}3\\)."),
     Q("EP04 Hausse puis baisse", r"Hausse de \(20\,\%\) puis baisse de \(20\,\%\) : le prix final est :", r"inférieur au prix initial", [r"égal au prix initial", r"supérieur au prix initial", r"on ne peut pas savoir"], "\\(1{,}2\\times0{,}8=0{,}96\\)."),
     Q("EP05 Produit en croix", r"\(3\) kg coûtent \(12\) euros. \(5\) kg coûtent :", r"\(20\) euros", [r"\(15\) euros", r"\(60\) euros", r"\(17\) euros"], "\\(\\dfrac{5\\times12}3\\)."),
     Q("EP06 Proportionnalité", r"\(x=2,\ y=6\) et \(x=5,\ y=15\) : la situation est :", r"proportionnelle", [r"non proportionnelle", r"affine non linéaire", r"constante"], "\\(\\dfrac62=\\dfrac{15}5=3\\)."),
     Q("EP07 Pourcentage de variation", r"Un prix passe de \(50\) à \(60\). La hausse est de :", r"\(20\,\%\)", [r"\(10\,\%\)", r"\(16\,\%\)", r"\(60\,\%\)"], "\\(\\dfrac{10}{50}=0{,}2\\)."),
    ]
    n2 = [rappel(r"<ul><li>Évolution de \(p\,\%\) : coefficient \(1\pm\dfrac p{100}\).</li></ul>")]
    def g1(r): return dict(p=r.choice([5, 10, 15, 20, 25, 30, 40, 50]), n=r.choice([40, 60, 80, 120, 200, 240]))
    n2.append(calc("EPA1 Pourcentage", r"Calculer \({p}\,\%\) de \({n}\).", "{p}*{n}/100", jeu(40, g1, 191), r"\(\dfrac{{p}}{100}\times{n}=\boxed{{=frac({p}*{n}/100)}}\).", ["Multiplie par \\(\\frac p{100}\\)."]))
    def g2(r): return dict(p=r.choice([10, 20, 25, 30, 40, 50]), n=r.choice([40, 60, 80, 120, 200]))
    n2.append(calc("EPA2 Après une baisse", r"Un article à \({n}\) euros baisse de \({p}\,\%\). Nouveau prix ?", "{n}*(100-{p})/100", jeu(40, g2, 192), r"\({n}\times\left(1-\dfrac{{p}}{100}\right)=\boxed{{=frac({n}*(100-{p})/100)}}\).", ["Coefficient \\(1-\\frac p{100}\\)."]))
    def g3(r): return dict(a=r.randint(2, 6), b=r.randint(3, 9), c=r.randint(2, 9))
    n2.append(calc("EPA3 Produit en croix", r"\({a}\) objets coûtent \({b}\) euros. Combien coûtent \({c}\) objets ?", "{b}*{c}/{a}", jeu(40, g3, 193), r"\(\dfrac{{b}\times{c}}{{a}}=\boxed{{=frac({b}*{c}/{a})}}\).", ["Calcule le prix d'un objet."]))
    n3 = [rappel(r"<ul><li>Coefficient multiplicateur \(=1\pm\dfrac p{100}\).</li></ul>"),
     cloze("EPG1 Hausse puis baisse (TD)",
        r"<p>Un prix de \(100\) augmente de \(20\,\%\), puis baisse de \(20\,\%\).</p>"
        r"<p>1. Après la hausse, il vaut {1:NUMERICAL:=120#Oui~%0%*#100 × 1,2}.</p>"
        r"<p>2. Après la baisse, il vaut {1:NUMERICAL:=96#Oui : 120 × 0,8~%0%*#120 × 0,8}.</p>"
        r"<p>3. Le prix final est inférieur au prix initial de {1:NUMERICAL:=4#Oui~%0%*#100 − 96} euros.</p>",
        r"<p><b>Corrigé.</b> \(1{,}2\times0{,}8=0{,}96\) : \(\boxed{-4\,\%}\) au total.</p>", ["Applique chaque coefficient."]),
    ]
    return {"n1": n1, "n2": n2, "n3": n3}

# ============================================================ M7t2 mise en équation
FICHE_MEQ = r'''
<p class="lede"><b>But :</b> traduire un énoncé par une équation, la résoudre, puis vérifier. C'est le geste de base des problèmes de physique et d'équations différentielles.</p>
<div class="key"><b>Méthode en 4 temps</b>
<ol>
<li>Choisir l'inconnue : « Soit \(x\) le nombre de… ».</li>
<li>Traduire chaque phrase en expression de \(x\).</li>
<li>Écrire l'équation et la résoudre.</li>
<li>Vérifier dans l'énoncé, puis répondre par une phrase.</li>
</ol></div>
<h4>Exemple 1</h4>
<div class="ex"><b>Énoncé.</b> Un nombre augmenté de \(7\) vaut le triple de ce nombre diminué de \(5\).
\[x+7=3x-5\iff12=2x\iff\boxed{x=6}\]
Vérification : \(6+7=13\) et \(3\times6-5=13\).</div>
<h4>Exemple 2</h4>
<div class="ex"><b>Énoncé.</b> Un forfait coûte \(10\) euros plus \(3\) euros par séance. Pour \(31\) euros, combien de séances ?
\[10+3x=31\iff3x=21\iff\boxed{x=7}\]
</div>
<h4>Pièges</h4>
<div class="trap"><ul>
<li>« Le triple de \(x\) diminué de \(5\) » s'écrit \(3x-5\) ; « le triple de \(x-5\) » s'écrit \(3(x-5)\).</li>
<li>On vérifie dans l'énoncé, pas seulement dans l'équation.</li>
</ul></div>
'''
def q_meq():
    n1 = [
     Q("EME01 Traduction", r"« Le double d'un nombre augmenté de \(3\) » s'écrit :", r"\(2x+3\)", [r"\(2(x+3)\)", r"\(x+6\)", r"\(2+3x\)"], "d'abord le double."),
     Q("EME02 Traduction 2", r"« Le triple d'un nombre diminué de \(5\) » s'écrit :", r"\(3x-5\)", [r"\(3(x-5)\)", r"\(x-15\)", r"\(5-3x\)"], "le triple de \\(x\\), puis on enlève 5."),
     Q("EME03 Équation", r"Un nombre augmenté de \(7\) vaut \(13\). Le nombre est :", r"\(6\)", [r"\(20\)", r"\(-6\)", r"\(91\)"], "\\(x+7=13\\)."),
     Q("EME04 Forfait", r"Forfait \(10\) euros plus \(3\) euros par séance, total \(31\). Nombre de séances :", r"\(7\)", [r"\(10\)", r"\(13\)", r"\(21\)"], "\\(10+3x=31\\)."),
     Q("EME05 Âges", r"Léa a \(x\) ans, sa mère a \(3\) fois son âge. Dans \(5\) ans, la mère aura :", r"\(3x+5\)", [r"\(3(x+5)\)", r"\(3x\)", r"\(x+15\)"], "l'âge actuel plus 5."),
     Q("EME06 Périmètre", r"Un rectangle de largeur \(x\) et de longueur \(x+3\) a pour périmètre :", r"\(4x+6\)", [r"\(2x+3\)", r"\(x^2+3x\)", r"\(4x+3\)"], "\\(2(x+x+3)\\)."),
     Q("EME07 Vérifier", r"Après avoir résolu, on doit :", r"vérifier dans l'énoncé", [r"changer d'inconnue", r"arrondir", r"ne rien faire"], "on contrôle la cohérence."),
    ]
    n2 = [rappel(r"<ul><li>Inconnue, traduction, équation, vérification.</li></ul>")]
    def g1(r): return dict(a=r.randint(2, 6), b=r.randint(1, 9), c=r.randint(10, 40))
    n2.append(calc("EMEA1 Forfait", r"Un forfait coûte \({b}\) euros plus \({a}\) euros par séance. Pour \({c}\) euros au total, combien de séances ?", "({c}-{b})/{a}", jeu(40, g1, 201), r"\({b}+{a}x={c}\), donc \(x=\boxed{{=frac(({c}-{b})/{a})}}\).", ["\\(b+ax=c\\)."]))
    def g2(r): return dict(a=r.randint(2, 5), b=r.randint(1, 9), c=r.randint(1, 9))
    n2.append(calc("EMEA2 Deux membres", r"Résoudre \({a}x+{b}=x+{c}+{a}\). Donner \(x\).", "({c}+{a}-{b})/({a}-1)", jeu(40, g2, 202), r"\(({a}-1)x={c}+{a}-{b}\), donc \(x=\boxed{{=frac(({c}+{a}-{b})/({a}-1))}}\).", ["Regroupe les \\(x\\)."]))
    n3 = [rappel(r"<ul><li>Écrire l'équation avant de calculer.</li></ul>"),
     cloze("EMEG1 Problème (TD)",
        r"<p>Un forfait coûte \(10\) euros plus \(3\) euros par séance. On a payé \(31\) euros. Soit \(x\) le nombre de séances.</p>"
        r"<p>1. L'équation est \(10+3x=\) {1:NUMERICAL:=31#Oui~%0%*#Le total payé}.</p>"
        r"<p>2. Donc \(3x=\) {1:NUMERICAL:=21#Oui~%0%*#31 − 10}.</p>"
        r"<p>3. Donc \(x=\) {1:NUMERICAL:=7#Oui~%0%*#21 divisé par 3}.</p>",
        r"<p><b>Corrigé.</b> \(10+3\times7=31\) : \(\boxed{7}\) séances.</p>", ["Soustrais le forfait."]),
    ]
    return {"n1": n1, "n2": n2, "n3": n3}

# ============================================================ M7t3 fractions avec des lettres
FICHE_FL = r'''
<p class="lede"><b>But :</b> simplifier et additionner des fractions qui contiennent \(x\). C'est le prérequis de la décomposition en éléments simples et des dérivées de quotients.</p>
<div class="key"><b>À retenir</b>
<ul>
<li>On simplifie en <b>factorisant</b> numérateur et dénominateur, puis en barrant un facteur commun.</li>
<li>Pour additionner : dénominateur commun, puis on réduit le numérateur.</li>
<li>Un dénominateur ne doit jamais s'annuler : on précise \(x\neq\dots\).</li>
</ul></div>
<h4>Méthode 1 : simplifier</h4>
<div class="ex"><b>Exemple.</b>
\[\dfrac{x^2-1}{x-1}=\dfrac{(x-1)(x+1)}{x-1}=\boxed{x+1}\quad(x\neq1)\]
</div>
<h4>Méthode 2 : additionner</h4>
<div class="ex"><b>Exemple.</b>
\[\dfrac1x+\dfrac1{x+1}=\dfrac{x+1+x}{x(x+1)}=\boxed{\dfrac{2x+1}{x(x+1)}}\]
</div>
<h4>Pièges</h4>
<div class="trap"><ul>
<li>On ne barre que des <b>facteurs</b>, jamais des termes : \(\dfrac{x+2}{x}\neq3\).</li>
<li>\(\dfrac1x+\dfrac1y\neq\dfrac1{x+y}\).</li>
</ul></div>
'''
def q_fl():
    n1 = [
     Q("EFL01 Simplifier", r"\(\dfrac{x^2-1}{x-1}=\)", r"\(x+1\)", [r"\(x-1\)", r"\(x\)", r"\(1\)"], "\\(x^2-1=(x-1)(x+1)\\)."),
     Q("EFL02 Somme", r"\(\dfrac1x+\dfrac1{x+1}=\)", r"\(\dfrac{2x+1}{x(x+1)}\)", [r"\(\dfrac2{2x+1}\)", r"\(\dfrac1{2x+1}\)", r"\(\dfrac{2}{x(x+1)}\)"], "dénominateur commun \\(x(x+1)\\)."),
     Q("EFL03 Terme barré", r"\(\dfrac{x+2}{x}\) se simplifie en :", r"on ne peut pas simplifier", [r"\(3\)", r"\(2\)", r"\(\dfrac{x+1}{1}\)"], "on ne barre pas un terme."),
     Q("EFL04 Valeur interdite", r"\(\dfrac3{x-2}\) n'existe pas pour :", r"\(x=2\)", [r"\(x=-2\)", r"\(x=3\)", r"\(x=0\)"], "\\(x-2=0\\)."),
     Q("EFL05 Produit", r"\(\dfrac x2\times\dfrac4{x}=\)", r"\(2\)", [r"\(\dfrac{4x}{2x}\)", r"\(x\)", r"\(\dfrac12\)"], "\\(\\dfrac{4x}{2x}=2\\)."),
     Q("EFL06 Même dénominateur", r"\(\dfrac3x+\dfrac2x=\)", r"\(\dfrac5x\)", [r"\(\dfrac5{2x}\)", r"\(\dfrac6{x^2}\)", r"\(\dfrac5{x^2}\)"], "on additionne les numérateurs."),
     Q("EFL07 Quotient", r"\(\dfrac{\frac1x}{2}=\)", r"\(\dfrac1{2x}\)", [r"\(\dfrac2x\)", r"\(\dfrac x2\)", r"\(2x\)"], "diviser par 2 revient à multiplier par \\(\\frac12\\)."),
    ]
    n2 = [rappel(r"<ul><li>Dénominateur commun, puis réduire le numérateur.</li></ul>")]
    def g1(r): return dict(a=r.randint(2, 8), b=r.randint(1, 6))
    n2.append(calc("EFLA1 Valeur en un point", r"Calculer \(\dfrac{x^2-{a}^2}{x-{a}}\) pour \(x={a}+{b}\) (après simplification en \(x+{a}\)).", "2*{a}+{b}", jeu(40, g1, 211), r"\(x+{a}={a}+{b}+{a}=\boxed{{=frac(2*{a}+{b})}}\).", ["Simplifie d'abord."]))
    def g2(r): return dict(a=r.randint(1, 5), b=r.randint(2, 6))
    n2.append(calc("EFLA2 Somme au point", r"Calculer \(\dfrac1x+\dfrac1{x+{a}}\) pour \(x={b}\).", "1/{b}+1/({b}+{a})", jeu(40, g2, 212), r"\(\dfrac1{b}+\dfrac1{{b}+{a}}=\boxed{{=frac(1/{b}+1/({b}+{a}))}}\).", ["Remplace \\(x\\) puis additionne."]))
    n3 = [rappel(r"<ul><li>Factoriser avant de simplifier.</li></ul>"),
     cloze("EFLG1 Simplifier (TD)",
        r"<p>On simplifie \(\dfrac{x^2-4}{x-2}\) pour \(x\neq2\).</p>"
        r"<p>1. Le numérateur se factorise en \((x-2)(x+k)\) avec \(k=\) {1:NUMERICAL:=2#Oui~%0%*#a² − b² = (a − b)(a + b)}.</p>"
        r"<p>2. Après simplification, pour \(x=5\) la valeur est {1:NUMERICAL:=7#Oui : x + 2~%0%*#Remplace x dans x + 2}.</p>",
        r"<p><b>Corrigé.</b> \(\dfrac{x^2-4}{x-2}=\boxed{x+2}\).</p>", ["Identité remarquable."]),
    ]
    return {"n1": n1, "n2": n2, "n3": n3}

# ============================================================ M7t4 Pythagore et Thalès
FICHE_PT = r'''
<p class="lede"><b>But :</b> calculer une longueur avec Pythagore ou Thalès. On les retrouve dans les normes, la trigonométrie et les projections.</p>
<div class="key"><b>À retenir</b>
<ul>
<li><b>Pythagore</b> : triangle rectangle d'hypoténuse \(c\) : \(c^2=a^2+b^2\). Réciproque : si \(c^2=a^2+b^2\), le triangle est rectangle.</li>
<li><b>Thalès</b> : si \((MN)\parallel(BC)\), \(\dfrac{AM}{AB}=\dfrac{AN}{AC}=\dfrac{MN}{BC}\).</li>
</ul></div>
<h4>Méthode 1 : Pythagore</h4>
<div class="ex"><b>Exemple.</b> Côtés \(6\) et \(8\) : \(c=\sqrt{36+64}=\boxed{10}\).</div>
<h4>Méthode 2 : Thalès</h4>
<div class="ex"><b>Exemple.</b> \(AM=2\), \(AB=6\), \(BC=9\) : \(\dfrac{MN}{9}=\dfrac26\), donc \(MN=\boxed3\).</div>
<h4>Pièges</h4>
<div class="trap"><ul>
<li>L'hypoténuse est le plus grand côté, en face de l'angle droit.</li>
<li>Dans Thalès, les rapports comparent des segments du <b>même</b> côté du triangle.</li>
</ul></div>
'''
def q_pt():
    n1 = [
     Q("EPT01 Hypoténuse", r"Côtés de l'angle droit \(6\) et \(8\) : l'hypoténuse vaut :", r"\(10\)", [r"\(14\)", r"\(\sqrt{14}\)", r"\(48\)"], "\\(\\sqrt{36+64}\\)."),
     Q("EPT02 Côté", r"Hypoténuse \(13\), un côté \(5\) : l'autre côté vaut :", r"\(12\)", [r"\(8\)", r"\(18\)", r"\(\sqrt{194}\)"], "\\(169-25=144\\)."),
     Q("EPT03 Réciproque", r"Un triangle de côtés \(3,\,4,\,5\) est :", r"rectangle", [r"équilatéral", r"isocèle non rectangle", r"quelconque"], "\\(9+16=25\\)."),
     Q("EPT04 Thalès", r"\(AM=2\), \(AB=6\), \(BC=9\) avec \((MN)\parallel(BC)\) : \(MN=\)", r"\(3\)", [r"\(6\)", r"\(\dfrac{4}{3}\)", r"\(27\)"], "\\(\\dfrac{MN}9=\\dfrac26\\)."),
     Q("EPT05 Condition", r"Thalès exige :", r"deux droites parallèles", [r"un angle droit", r"un triangle isocèle", r"deux cercles"], "\\((MN)\\parallel(BC)\\)."),
     Q("EPT06 Diagonale", r"La diagonale d'un carré de côté \(1\) vaut :", r"\(\sqrt2\)", [r"\(2\)", r"\(1\)", r"\(\dfrac{\sqrt2}2\)"], "\\(\\sqrt{1+1}\\)."),
     Q("EPT07 Plus grand côté", r"Dans un triangle rectangle, l'hypoténuse est :", r"le plus grand côté", [r"le plus petit côté", r"un côté de l'angle droit", r"la hauteur"], "elle est en face de l'angle droit."),
    ]
    n2 = [rappel(r"<ul><li>\(c^2=a^2+b^2\) ; Thalès : rapports égaux.</li></ul>")]
    def g1(r): t = r.choice([(3, 4, 5), (5, 12, 13), (6, 8, 10), (8, 15, 17), (9, 12, 15), (7, 24, 25)]); return dict(a=t[0], b=t[1])
    n2.append(calc("EPTA1 Hypoténuse", r"Un triangle rectangle a des côtés de l'angle droit \({a}\) et \({b}\). Longueur de l'hypoténuse ?", "sqrt({a}*{a}+{b}*{b})", jeu(30, g1, 221), r"\(\sqrt{{a}^2+{b}^2}=\boxed{{=frac(sqrt({a}*{a}+{b}*{b}))}}\).", ["Pythagore."]))
    def g2(r): return dict(a=r.randint(2, 5), b=r.randint(6, 10), c=r.randint(6, 15))
    n2.append(calc("EPTA2 Thalès", r"\((MN)\parallel(BC)\), \(AM={a}\), \(AB={b}\), \(BC={c}\). Calculer \(MN\).", "{a}*{c}/{b}", jeu(40, g2, 222), r"\(MN={c}\times\dfrac{{a}}{{b}}=\boxed{{=frac({a}*{c}/{b})}}\).", ["\\(\\frac{MN}{BC}=\\frac{AM}{AB}\\)."]))
    n3 = [rappel(r"<ul><li>Hypoténuse en face de l'angle droit.</li></ul>"),
     cloze("EPTG1 Pythagore (TD)",
        r"<p>Un triangle rectangle a des côtés de l'angle droit \(5\) et \(12\).</p>"
        r"<p>1. Le carré de l'hypoténuse vaut {1:NUMERICAL:=169#Oui : 25 + 144~%0%*#25 + 144}.</p>"
        r"<p>2. L'hypoténuse vaut {1:NUMERICAL:=13#Oui~%0%*#Racine de 169}.</p>",
        r"<p><b>Corrigé.</b> \(\sqrt{25+144}=\boxed{13}\).</p>", ["Somme des carrés."]),
    ]
    return {"n1": n1, "n2": n2, "n3": n3}

# ============================================================ M7t5 aires et volumes
FICHE_AV = r'''
<p class="lede"><b>But :</b> connaître les aires et volumes usuels. Ils servent aux intégrales doubles et triples et aux changements de variables.</p>
<div class="key"><b>Formules</b>
<ul>
<li>Rectangle \(L\,\ell\) ; triangle \(\dfrac{b\,h}2\) ; disque \(\pi r^2\) ; périmètre du cercle \(2\pi r\).</li>
<li>Pavé \(L\,\ell\,h\) ; cylindre \(\pi r^2h\) ; cône \(\dfrac13\pi r^2h\) ; sphère \(\dfrac43\pi r^3\).</li>
</ul></div>
<h4>Méthode</h4>
<div class="ex"><b>Exemple.</b> Cylindre de rayon \(3\) et de hauteur \(5\) : \(V=\pi\times3^2\times5=\boxed{45\pi}\).</div>
<h4>Pièges</h4>
<div class="trap"><ul>
<li>Le rayon est élevé au <b>carré</b> pour l'aire, au <b>cube</b> pour la sphère.</li>
<li>Le cône et la pyramide ont un facteur \(\dfrac13\).</li>
<li>Conserver \(\pi\) dans le résultat : valeur exacte.</li>
</ul></div>
'''
def q_av():
    n1 = [
     Q("EAV01 Disque", r"L'aire d'un disque de rayon \(3\) vaut :", r"\(9\pi\)", [r"\(6\pi\)", r"\(3\pi\)", r"\(18\pi\)"], "\\(\\pi r^2\\)."),
     Q("EAV02 Cercle", r"Le périmètre d'un cercle de rayon \(3\) vaut :", r"\(6\pi\)", [r"\(9\pi\)", r"\(3\pi\)", r"\(12\pi\)"], "\\(2\\pi r\\)."),
     Q("EAV03 Triangle", r"Un triangle de base \(6\) et de hauteur \(4\) a pour aire :", r"\(12\)", [r"\(24\)", r"\(10\)", r"\(48\)"], "\\(\\dfrac{6\\times4}2\\)."),
     Q("EAV04 Cylindre", r"Le volume d'un cylindre de rayon \(3\) et de hauteur \(5\) vaut :", r"\(45\pi\)", [r"\(15\pi\)", r"\(30\pi\)", r"\(135\pi\)"], "\\(\\pi\\times9\\times5\\)."),
     Q("EAV05 Sphère", r"Le volume d'une sphère de rayon \(3\) vaut :", r"\(36\pi\)", [r"\(12\pi\)", r"\(108\pi\)", r"\(27\pi\)"], "\\(\\dfrac43\\pi\\times27\\)."),
     Q("EAV06 Cône", r"Un cône et un cylindre de même base et même hauteur : le volume du cône est :", r"le tiers", [r"la moitié", r"le double", r"le quart"], "facteur \\(\\frac13\\)."),
     Q("EAV07 Pavé", r"Un pavé de dimensions \(2,\,3,\,4\) a pour volume :", r"\(24\)", [r"\(9\)", r"\(26\)", r"\(12\)"], "\\(2\\times3\\times4\\)."),
    ]
    n2 = [rappel(r"<ul><li>Disque \(\pi r^2\) ; cylindre \(\pi r^2h\) ; sphère \(\dfrac43\pi r^3\).</li></ul>")]
    def g1(r): return dict(a=r.randint(2, 9), b=r.randint(2, 9), c=r.randint(2, 9))
    n2.append(calc("EAVA1 Pavé", r"Volume d'un pavé de dimensions \({a}\), \({b}\) et \({c}\) ?", "{a}*{b}*{c}", jeu(40, g1, 231), r"\({a}\times{b}\times{c}=\boxed{{=frac({a}*{b}*{c})}}\).", ["Produit des trois dimensions."]))
    def g2(r): return dict(r=r.randint(2, 9), h=r.randint(2, 9))
    n2.append(calc("EAVA2 Cylindre (coefficient de π)", r"Le volume d'un cylindre de rayon \({r}\) et de hauteur \({h}\) vaut \(k\pi\). Donner \(k\).", "{r}*{r}*{h}", jeu(40, g2, 232), r"\(k={r}^2\times{h}=\boxed{{=frac({r}*{r}*{h})}}\).", ["\\(\\pi r^2h\\)."]))
    def g3(r): return dict(b=r.choice([2, 4, 6, 8, 10, 12]), h=r.randint(2, 9))
    n2.append(calc("EAVA3 Triangle", r"Aire d'un triangle de base \({b}\) et de hauteur \({h}\) ?", "{b}*{h}/2", jeu(40, g3, 233), r"\(\dfrac{{b}\times{h}}2=\boxed{{=frac({b}*{h}/2)}}\).", ["Base fois hauteur, divisé par 2."]))
    n3 = [rappel(r"<ul><li>Garder \(\pi\) dans le résultat.</li></ul>"),
     cloze("EAVG1 Cylindre (TD)",
        r"<p>Un cylindre a pour rayon \(3\) et pour hauteur \(5\). Son volume est \(k\pi\).</p>"
        r"<p>1. L'aire de la base est \(m\pi\) avec \(m=\) {1:NUMERICAL:=9#Oui~%0%*#r au carré}.</p>"
        r"<p>2. Donc \(k=\) {1:NUMERICAL:=45#Oui : 9 × 5~%0%*#Aire de la base fois hauteur}.</p>",
        r"<p><b>Corrigé.</b> \(V=\boxed{45\pi}\).</p>", ["Aire de la base fois hauteur."]),
    ]
    return {"n1": n1, "n2": n2, "n3": n3}
