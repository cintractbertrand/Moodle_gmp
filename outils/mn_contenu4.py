# -*- coding: utf-8 -*-
"""Lot 4 de la mise à niveau : vecteurs et géométrie repérée, exponentielle, logarithme, primitives."""
from mn_contenu import rappel, calc, cloze, jeu, cop
from mn_contenu2 import M

# ================================================================ M5t1 : vecteurs et coordonnées
FICHE_VEC = r'''
<p class="lede"><b>But :</b> calculer les coordonnées d'un vecteur, une distance, un milieu, et tester la colinéarité. Ce sont les gestes de départ des chapitres espaces vectoriels, produit scalaire et plan tangent.</p>
<div class="key"><b>À retenir</b>
<ul>
<li>\(\overrightarrow{AB}=\begin{pmatrix}x_B-x_A\\y_B-y_A\end{pmatrix}\) : toujours « arrivée moins départ ».</li>
<li>Norme (théorème de Pythagore) : \(\left\|\begin{pmatrix}x\\y\end{pmatrix}\right\|=\sqrt{x^2+y^2}\). Distance \(AB=\|\overrightarrow{AB}\|\).</li>
<li>Milieu de \([AB]\) : \(\left(\dfrac{x_A+x_B}2\,;\dfrac{y_A+y_B}2\right)\).</li>
<li>\(\begin{pmatrix}x\\y\end{pmatrix}\) et \(\begin{pmatrix}x'\\y'\end{pmatrix}\) sont <b>colinéaires</b> \(\iff xy'-x'y=0\).</li>
</ul></div>
<h4>Méthode 1 : coordonnées et distance</h4>
<div class="ex"><b>Exemple.</b> \(A(1\,;2)\), \(B(4\,;-2)\).
\[\overrightarrow{AB}=\begin{pmatrix}3\\-4\end{pmatrix}\qquad AB=\sqrt{3^2+(-4)^2}=\sqrt{25}=\boxed5\]
</div>
<h4>Méthode 2 : milieu et parallélogramme</h4>
<div class="ex"><b>Exemple.</b> Milieu de \(A(1\,;2)\) et \(B(5\,;6)\) : \(\left(\dfrac{1+5}2\,;\dfrac{2+6}2\right)=\boxed{(3\,;4)}\).
\(ABCD\) est un parallélogramme \(\iff\overrightarrow{AB}=\overrightarrow{DC}\).</div>
<h4>Méthode 3 : colinéarité</h4>
<div class="ex"><b>Exemple.</b>
\[\begin{pmatrix}2\\3\end{pmatrix}\text{ et }\begin{pmatrix}4\\6\end{pmatrix}:\ 2\times6-4\times3=0\Longrightarrow\text{colinéaires}\]
\[\begin{pmatrix}2\\3\end{pmatrix}\text{ et }\begin{pmatrix}4\\5\end{pmatrix}:\ 2\times5-4\times3=-2\neq0\Longrightarrow\text{non colinéaires}\]
</div>
<h4>Pièges</h4>
<div class="trap"><ul>
<li>« Arrivée moins départ » : \(\overrightarrow{BA}=-\overrightarrow{AB}\).</li>
<li>\(\sqrt{x^2+y^2}\neq|x|+|y|\) : \(\left\|\begin{pmatrix}3\\4\end{pmatrix}\right\|=5\), et non \(7\).</li>
<li>Les coordonnées d'un vecteur s'écrivent en <b>colonne</b>, celles d'un point en ligne, entre parenthèses.</li>
</ul></div>
'''

def q_vec():
    n1 = [
     M("EV01 Coordonnées d'un vecteur", r"Avec \(A(2\,;1)\) et \(B(5\,;-3)\), \(\overrightarrow{AB}=\)", r"\(\begin{pmatrix}3\\-4\end{pmatrix}\)", [(r"\(\begin{pmatrix}-3\\4\end{pmatrix}\)", "C'est \\(\\overrightarrow{BA}\\) : arrivée moins départ."), (r"\(\begin{pmatrix}7\\-2\end{pmatrix}\)", "On soustrait, on n'additionne pas."), (r"\(\begin{pmatrix}3\\4\end{pmatrix}\)", "\\(-3-1=-4\\).")], "\\((5-2\\,;-3-1)\\)."),
     M("EV02 Norme", r"La norme de \(\begin{pmatrix}3\\-4\end{pmatrix}\) est :", r"\(5\)", [(r"\(7\)", "Pas la somme des valeurs absolues."), (r"\(25\)", "C'est la norme au carré."), (r"\(1\)", "On additionne les carrés : \\(9+16\\).")], "\\(\\sqrt{9+16}=5\\)."),
     M("EV03 Milieu", r"Le milieu de \([AB]\) avec \(A(1\,;2)\) et \(B(5\,;6)\) est :", r"\((3\,;4)\)", [(r"\((6\,;8)\)", "On a oublié de diviser par 2."), (r"\((2\,;2)\)", "C'est la moitié de la différence."), (r"\((4\,;4)\)", "\\(\\frac{1+5}2=3\\).")], "demi-sommes des coordonnées."),
     M("EV04 Colinéaires", r"\(\begin{pmatrix}2\\3\end{pmatrix}\) et \(\begin{pmatrix}4\\6\end{pmatrix}\) sont :", r"colinéaires", [(r"non colinéaires", "\\(2\\times6-4\\times3=0\\)."), (r"égaux", "Le second est le double du premier."), (r"orthogonaux", "Leur produit scalaire vaut \\(8+18=26\\).")], "le second vaut deux fois le premier."),
     M("EV05 Non colinéaires", r"\(\begin{pmatrix}2\\3\end{pmatrix}\) et \(\begin{pmatrix}4\\5\end{pmatrix}\) sont :", r"non colinéaires", [(r"colinéaires", "\\(2\\times5-4\\times3=-2\\neq0\\)."), (r"égaux", "Ils ont des coordonnées différentes."), (r"opposés", "L'opposé de \\(\\begin{pmatrix}2\\\\3\\end{pmatrix}\\) est \\(\\begin{pmatrix}-2\\\\-3\\end{pmatrix}\\).")], "le déterminant n'est pas nul."),
     M("EV06 Norme d'un vecteur simple", r"La norme de \(\begin{pmatrix}1\\1\end{pmatrix}\) est :", r"\(\sqrt2\)", [(r"\(2\)", "\\(1^2+1^2=2\\), puis la racine."), (r"\(1\)", "On additionne les carrés : \\(1+1\\)."), (r"\(\dfrac{\sqrt2}2\)", "Ce serait un vecteur unitaire.")], "\\(\\sqrt{1+1}\\)."),
     M("EV07 Parallélogramme", r"\(ABCD\) est un parallélogramme si et seulement si :", r"\(\overrightarrow{AB}=\overrightarrow{DC}\)", [(r"\(\overrightarrow{AB}=\overrightarrow{CD}\)", "C'est l'opposé : \\(\\overrightarrow{CD}=-\\overrightarrow{DC}\\)."), (r"\(AB=AD\)", "C'est un losange."), (r"\(\overrightarrow{AB}\cdot\overrightarrow{AD}=0\)", "C'est un rectangle.")], "côtés opposés égaux et parallèles."),
     M("EV08 Pythagore", r"Un triangle rectangle a des côtés de l'angle droit de longueurs 6 et 8. L'hypoténuse vaut :", r"\(10\)", [(r"\(14\)", "\\(c^2=a^2+b^2\\), pas \\(c=a+b\\)."), (r"\(\sqrt{14}\)", "\\(36+64=100\\)."), (r"\(48\)", "On ne multiplie pas.")], "\\(\\sqrt{36+64}=10\\)."),
    ]
    n2 = [rappel(r"<ul><li>\(\overrightarrow{AB}\) : arrivée moins départ. Norme : \(\sqrt{x^2+y^2}\). Colinéaires : \(xy'-x'y=0\).</li></ul>")]
    def g1(r): return dict(xa=r.randint(-3, 4), ya=r.randint(-3, 4), xb=r.randint(-3, 6), yb=r.randint(-3, 6))
    n2.append(calc("EVA1 Distance au carré", r"Soit \(A({xa}\,;{ya})\) et \(B({xb}\,;{yb})\). Calculer \(AB^2\).", "({xb}-({xa}))*({xb}-({xa}))+({yb}-({ya}))*({yb}-({ya}))", jeu(40, g1, 131),
        r"\(AB^2=({xb}-({xa}))^2+({yb}-({ya}))^2=\boxed{{=frac(({xb}-({xa}))*({xb}-({xa}))+({yb}-({ya}))*({yb}-({ya})))}}\).", ["\\(AB^2=(x_B-x_A)^2+(y_B-y_A)^2\\)."]))
    def g2(r): return dict(a=r.randint(-5, 8), b=r.randint(-5, 8))
    n2.append(calc("EVA2 Abscisse du milieu", r"Quelle est l'abscisse du milieu de \(A({a}\,;0)\) et \(B({b}\,;0)\) ?", "({a}+({b}))/2", jeu(40, g2, 132),
        r"\(\dfrac{{a}+({b})}{2}=\boxed{{=frac(({a}+({b}))/2)}}\).", ["Demi-somme des abscisses."]))
    def g3(r): return dict(a=r.randint(2, 6), b=r.randint(1, 7), c=r.randint(2, 9))
    n2.append(calc("EVA3 Colinéarité", r"Pour quelle valeur de \(k\) les vecteurs \(\begin{pmatrix}{a}\\{b}\end{pmatrix}\) et \(\begin{pmatrix}{c}\\k\end{pmatrix}\) sont-ils colinéaires ?", "{b}*{c}/{a}", jeu(40, g3, 133),
        r"\({a}k-{c}\times{b}=0\), donc \(k=\boxed{{=frac({b}*{c}/{a})}}\).", ["Impose \\(xy'-x'y=0\\)."]))
    n3 = [rappel(r"<ul><li>Distance : racine de la somme des carrés des différences.</li></ul>"),
     cloze("EVG1 Triangle (TD)",
        r"<p>Soit \(A(1\,;2)\) et \(B(4\,;6)\).</p>"
        r"<p>1. L'abscisse de \(\overrightarrow{AB}\) est {1:NUMERICAL:=3#Oui~%0%*#4 − 1}.</p>"
        r"<p>2. Son ordonnée est {1:NUMERICAL:=4#Oui~%0%*#6 − 2}.</p>"
        r"<p>3. La distance \(AB\) vaut {1:NUMERICAL:=5#Oui : racine de 9 + 16~%0%*#Racine de la somme des carrés}.</p>",
        r"<p><b>Corrigé.</b> \(\overrightarrow{AB}=\begin{pmatrix}3\\4\end{pmatrix}\) et \(AB=\sqrt{9+16}=\boxed5\).</p>", ["Pythagore."]),
     cloze("EVG2 Colinéarité (TD)",
        r"<p>Les vecteurs \(\begin{pmatrix}3\\6\end{pmatrix}\) et \(\begin{pmatrix}k\\4\end{pmatrix}\) sont colinéaires.</p>"
        r"<p>1. La condition s'écrit \(3\times4-6k=0\), soit \(6k=\) {1:NUMERICAL:=12#Oui~%0%*#3 × 4}.</p>"
        r"<p>2. Donc \(k=\) {1:NUMERICAL:=2#Oui~%0%*#12 divisé par 6}.</p>",
        r"<p><b>Corrigé.</b> \(\begin{pmatrix}2\\4\end{pmatrix}=\dfrac23\begin{pmatrix}3\\6\end{pmatrix}\) : \(\boxed{k=2}\).</p>", ["Condition de colinéarité."]),
    ]
    return {"n1": n1, "n2": n2, "n3": n3}

# ================================================================ M5t2 : droites
FICHE_DRO = r'''
<p class="lede"><b>But :</b> écrire une équation de droite, reconnaître parallélisme et orthogonalité, trouver une intersection. Même démarche pour les tangentes, les plans tangents et les systèmes.</p>
<div class="key"><b>À retenir</b>
<ul>
<li>Droite non verticale : \(y=mx+p\), pente \(m\), vecteur directeur \(\begin{pmatrix}1\\m\end{pmatrix}\). Droite verticale : \(x=k\).</li>
<li>Parallèles : même pente. Perpendiculaires : \(m\,m'=-1\).</li>
<li>Intersection de deux droites : on résout le système des deux équations.</li>
</ul></div>
<h4>Méthode 1 : droite par un point, avec une pente</h4>
<div class="ex"><b>Exemple.</b> Pente \(-2\), point \((1\,;5)\) : \(5=-2\times1+p\), donc \(p=7\) et \(\boxed{y=-2x+7}\).</div>
<h4>Méthode 2 : parallèle et perpendiculaire</h4>
<div class="ex"><b>Exemple.</b> Soit \(d:y=2x+1\). La perpendiculaire passant par \((0\,;3)\) a pour pente \(-\dfrac12\) :
\[\boxed{y=-\dfrac12x+3}\]
</div>
<h4>Méthode 3 : intersection</h4>
<div class="ex"><b>Exemple.</b>
\[\begin{cases}y=2x+1\\y=-x+4\end{cases}\Longrightarrow2x+1=-x+4\Longrightarrow x=1,\ y=3\]
Les droites se coupent en \(\boxed{(1\,;3)}\).
</div>
<h4>Pièges</h4>
<div class="trap"><ul>
<li>Perpendiculaire : on prend l'<b>inverse et l'opposé</b> : \(2\) devient \(-\dfrac12\), et non \(\dfrac12\) ni \(-2\).</li>
<li>Une droite verticale n'a pas de pente : \(x=3\).</li>
<li>Pour savoir si un point est sur la droite, on remplace ses coordonnées dans l'équation.</li>
</ul></div>
'''

def q_dro():
    n1 = [
     M("ED01 Équation avec pente", r"La droite de pente \(3\) passant par \((0\,;-2)\) a pour équation :", r"\(y=3x-2\)", [(r"\(y=-2x+3\)", "La pente est devant \\(x\\) : \\(3\\)."), (r"\(y=3x+2\)", "L'ordonnée à l'origine est \\(-2\\)."), (r"\(y=3x\)", "Elle ne passe pas par l'origine.")], "\\(y=mx+p\\) avec \\(m=3\\) et \\(p=-2\\)."),
     M("ED02 Parallèles", r"Une droite parallèle à \(y=2x+1\) a pour pente :", r"\(2\)", [(r"\(-2\)", "Parallèles : même pente."), (r"\(-\dfrac12\)", "C'est une perpendiculaire."), (r"\(1\)", "C'est l'ordonnée à l'origine de la droite donnée.")], "mêmes pentes."),
     M("ED03 Perpendiculaires", r"Une droite perpendiculaire à \(y=2x+1\) a pour pente :", r"\(-\dfrac12\)", [(r"\(\dfrac12\)", "Il faut aussi changer le signe."), (r"\(-2\)", "Il faut aussi prendre l'inverse."), (r"\(2\)", "C'est une parallèle.")], "\\(m\\,m'=-1\\)."),
     M("ED04 Intersection", r"Les droites \(y=2x+1\) et \(y=-x+4\) se coupent en :", r"\((1\,;3)\)", [(r"\((3\,;1)\)", "Les coordonnées sont inversées."), (r"\((1\,;4)\)", "\\(2\\times1+1=3\\)."), (r"\((0\,;1)\)", "C'est l'intersection avec l'axe des ordonnées.")], "\\(2x+1=-x+4\\) donne \\(x=1\\)."),
     M("ED05 Vecteur directeur", r"Un vecteur directeur de \(y=2x+1\) est :", r"\(\begin{pmatrix}1\\2\end{pmatrix}\)", [(r"\(\begin{pmatrix}2\\1\end{pmatrix}\)", "Le vecteur est \\(\\begin{pmatrix}1\\\\m\\end{pmatrix}\\)."), (r"\(\begin{pmatrix}-2\\1\end{pmatrix}\)", "Ce vecteur est normal à la droite."), (r"\(\begin{pmatrix}1\\1\end{pmatrix}\)", "La pente est 2.")], "\\(\\begin{pmatrix}1\\\\m\\end{pmatrix}\\)."),
     M("ED06 Droite verticale", r"La droite verticale passant par \((3\,;0)\) a pour équation :", r"\(x=3\)", [(r"\(y=3\)", "C'est une droite horizontale."), (r"\(y=3x\)", "Ce n'est pas verticale."), (r"\(x=0\)", "Elle passe par \\((3\\,;0)\\).")], "tous les points ont pour abscisse 3."),
     M("ED07 Appartenance", r"Le point \((2\,;5)\) appartient à la droite \(y=2x+1\) :", r"oui", [(r"non", "\\(2\\times2+1=5\\)."), (r"seulement si \(x>0\)", "C'est vrai pour tout point de la droite."), (r"on ne peut pas savoir", "On remplace les coordonnées dans l'équation.")], "\\(2\\times2+1=5\\)."),
    ]
    n2 = [rappel(r"<ul><li>Parallèles : \(m=m'\). Perpendiculaires : \(mm'=-1\). Intersection : système.</li></ul>")]
    def g1(r): return dict(a=r.choice([2, 3, 4, 5, 6, 7]), b=r.randint(1, 8))
    n2.append(calc("EDA1 Pente perpendiculaire", r"Une droite perpendiculaire à \(y={a}x+{b}\) a pour pente \(m'\). Donner \(m'\).", "-1/{a}", jeu(40, g1, 141),
        r"\(m'=-\dfrac1{a}=\boxed{{=frac(-1/{a})}}\).", ["\\(mm'=-1\\)."]))
    def g2(r): a = r.randint(3, 8); return dict(a=a, c=r.randint(1, a - 1), b=r.randint(1, 9), d=r.randint(1, 9))
    n2.append(calc("EDA2 Abscisse d'intersection", r"Soit \(y={a}x-{b}\) et \(y={c}x+{d}\). Quelle est l'abscisse de leur point d'intersection ?", "({d}+{b})/({a}-{c})", jeu(40, g2, 142),
        r"\({a}x-{b}={c}x+{d}\), donc \(x=\dfrac{{d}+{b}}{{a}-{c}}=\boxed{{=frac(({d}+{b})/({a}-{c}))}}\).", ["Égalise les deux expressions de \\(y\\)."]))
    def g3(r): return dict(a=r.randint(2, 7), b=r.randint(1, 9))
    n2.append(calc("EDA3 Intersection avec l'axe des abscisses", r"La droite \(y={a}x-{b}\) coupe l'axe des abscisses en \(x=\ ?\)", "{b}/{a}", jeu(40, g3, 143),
        r"On pose \(y=0\) : \({a}x={b}\), donc \(x=\boxed{{=frac({b}/{a})}}\).", ["Sur l'axe des abscisses, \\(y=0\\)."]))
    n3 = [rappel(r"<ul><li>On égalise les deux ordonnées pour trouver l'abscisse d'intersection.</li></ul>"),
     cloze("EDG1 Intersection (TD)",
        r"<p>On cherche l'intersection de \(y=2x+1\) et \(y=-x+4\).</p>"
        r"<p>1. On a \(3x=\) {1:NUMERICAL:=3#Oui : 4 − 1~%0%*#Regroupe 2x + x et 4 − 1}.</p>"
        r"<p>2. Donc \(x=\) {1:NUMERICAL:=1#Oui~%0%*#Divise par 3}.</p>"
        r"<p>3. Alors \(y=\) {1:NUMERICAL:=3#Oui : 2 + 1~%0%*#Remplace x dans y = 2x + 1}.</p>",
        r"<p><b>Corrigé.</b> L'intersection est \(\boxed{(1\,;3)}\).</p>", ["Égalise les deux expressions."]),
     cloze("EDG2 Perpendiculaire (TD)",
        r"<p>On cherche la droite perpendiculaire à \(y=2x+1\) passant par \((4\,;0)\).</p>"
        r"<p>1. Sa pente vaut {1:NUMERICAL:=-1/2#Oui~%0%*#L'inverse et l'opposé de 2}.</p>"
        r"<p>2. Elle s'écrit \(y=-\dfrac12x+p\) avec \(p=\) {1:NUMERICAL:=2#Oui : 0 = −2 + p~%0%*#Remplace x = 4 et y = 0}.</p>",
        r"<p><b>Corrigé.</b> \(\boxed{y=-\dfrac12x+2}\). Contrôle : \(-\dfrac12\times4+2=0\).</p>", ["Pente perpendiculaire puis point."]),
    ]
    return {"n1": n1, "n2": n2, "n3": n3}

# ================================================================ M5t3 : produit scalaire
FICHE_PS = r'''
<p class="lede"><b>But :</b> calculer un produit scalaire, tester l'orthogonalité et trouver un angle. C'est l'outil du chapitre espaces vectoriels (bases orthonormées) et des matrices symétriques.</p>
<div class="key"><b>À retenir</b>
<ul>
<li>\(\begin{pmatrix}x\\y\end{pmatrix}\cdot\begin{pmatrix}x'\\y'\end{pmatrix}=xx'+yy'\) (dimension 3 : on ajoute \(zz'\)). Le résultat est un <b>nombre</b>.</li>
<li>\(\vec u\cdot\vec v=\|\vec u\|\,\|\vec v\|\cos\theta\) et \(\vec u\cdot\vec u=\|\vec u\|^2\).</li>
<li>\(\vec u\perp\vec v\iff\vec u\cdot\vec v=0\).</li>
</ul></div>
<h4>Méthode 1 : calculer</h4>
<div class="ex"><b>Exemple.</b> \(\begin{pmatrix}1\\2\end{pmatrix}\cdot\begin{pmatrix}3\\-1\end{pmatrix}=1\times3+2\times(-1)=\boxed1\).</div>
<h4>Méthode 2 : orthogonalité</h4>
<div class="ex"><b>Exemple.</b>
\[\begin{pmatrix}2\\3\end{pmatrix}\cdot\begin{pmatrix}3\\-2\end{pmatrix}=6-6=0\Longrightarrow\text{orthogonaux}\]
\[\begin{pmatrix}1\\2\\2\end{pmatrix}\cdot\begin{pmatrix}2\\1\\-2\end{pmatrix}=2+2-4=0\Longrightarrow\text{orthogonaux}\]
</div>
<h4>Méthode 3 : angle entre deux vecteurs</h4>
<div class="ex"><b>Exemple.</b> \(\vec u=\begin{pmatrix}1\\1\end{pmatrix}\), \(\vec v=\begin{pmatrix}1\\0\end{pmatrix}\) :
\[\cos\theta=\dfrac{\vec u\cdot\vec v}{\|\vec u\|\,\|\vec v\|}=\dfrac1{\sqrt2\times1}=\dfrac{\sqrt2}2\Longrightarrow\boxed{\theta=\dfrac\pi4}\]
</div>
<h4>Pièges</h4>
<div class="trap"><ul>
<li>Le produit scalaire de deux vecteurs est un nombre, pas un vecteur.</li>
<li>Orthogonal (\(\vec u\cdot\vec v=0\)) est différent de colinéaire (\(xy'-x'y=0\)).</li>
<li>Après avoir trouvé \(\cos\theta\), on en déduit \(\theta\) : \(\cos\theta=\dfrac{\sqrt2}2\) donne \(\theta=\dfrac\pi4\).</li>
</ul></div>
'''

def q_ps():
    n1 = [
     M("EPS01 Calcul", r"\(\begin{pmatrix}1\\2\end{pmatrix}\cdot\begin{pmatrix}3\\-1\end{pmatrix}=\)", r"\(1\)", [(r"\(5\)", "Attention au signe : \\(2\\times(-1)=-2\\)."), (r"\(\begin{pmatrix}3\\-2\end{pmatrix}\)", "Le produit scalaire est un nombre."), (r"\(-1\)", "\\(3-2=1\\).")], "\\(3+(-2)\\)."),
     M("EPS02 Orthogonalité", r"\(\begin{pmatrix}2\\3\end{pmatrix}\) et \(\begin{pmatrix}3\\-2\end{pmatrix}\) sont :", r"orthogonaux", [(r"colinéaires", "\\(2\\times(-2)-3\\times3=-13\\neq0\\)."), (r"égaux", "Ils ont des coordonnées différentes."), (r"opposés", "L'opposé de \\(\\begin{pmatrix}2\\\\3\\end{pmatrix}\\) a pour coordonnées \\(-2\\) et \\(-3\\).")], "\\(6-6=0\\)."),
     M("EPS03 Norme au carré", r"\(\vec u\cdot\vec u=\)", r"\(\|\vec u\|^2\)", [(r"\(\|\vec u\|\)", "C'est la norme au carré."), (r"\(0\)", "Seul le vecteur nul donne 0."), (r"\(2\vec u\)", "Le résultat est un nombre.")], "\\(x^2+y^2\\)."),
     M("EPS04 Cosinus de l'angle", r"L'angle entre \(\begin{pmatrix}1\\1\end{pmatrix}\) et \(\begin{pmatrix}1\\0\end{pmatrix}\) a pour cosinus :", r"\(\dfrac{\sqrt2}2\)", [(r"\(\dfrac12\)", "\\(\\|u\\|=\\sqrt2\\)."), (r"\(1\)", "Ils ne sont pas colinéaires."), (r"\(\sqrt2\)", "Le cosinus est inférieur ou égal à 1.")], "\\(\\dfrac1{\\sqrt2}\\)."),
     M("EPS05 Nature du résultat", r"Le produit scalaire de deux vecteurs est :", r"un nombre", [(r"un vecteur", "C'est le produit vectoriel qui donne un vecteur."), (r"une matrice", "Aucune matrice."), (r"toujours positif", "Il est négatif quand l'angle est obtus.")], "\\(xx'+yy'\\)."),
     M("EPS06 En dimension 3", r"\(\begin{pmatrix}1\\2\\2\end{pmatrix}\cdot\begin{pmatrix}2\\1\\-2\end{pmatrix}=\)", r"\(0\)", [(r"\(8\)", "Attention au signe : \\(2\\times(-2)=-4\\)."), (r"\(4\)", "\\(2+2-4=0\\)."), (r"\(-4\)", "\\(2+2-4=0\\).")], "\\(2+2-4\\)."),
     M("EPS07 Norme en dimension 3", r"La norme de \(\begin{pmatrix}1\\2\\2\end{pmatrix}\) est :", r"\(3\)", [(r"\(5\)", "On additionne les carrés : \\(1+4+4=9\\)."), (r"\(9\)", "C'est le carré de la norme."), (r"\(\sqrt5\)", "\\(\\sqrt{1+4+4}=3\\).")], "\\(\\sqrt{9}\\)."),
    ]
    n2 = [rappel(r"<ul><li>\(\vec u\cdot\vec v=xx'+yy'\) ; orthogonaux si le produit vaut 0.</li></ul>")]
    def g1(r): return dict(a=r.randint(-4, 6), b=r.randint(-4, 6), c=r.randint(-4, 6), d=r.randint(-4, 6))
    n2.append(calc("EPSA1 Produit scalaire", r"Calculer \(\begin{pmatrix}{a}\\{b}\end{pmatrix}\cdot\begin{pmatrix}{c}\\{d}\end{pmatrix}\).", "{a}*{c}+{b}*{d}", jeu(40, g1, 151),
        r"\({a}\times({c})+({b})\times({d})=\boxed{{=frac({a}*{c}+{b}*{d})}}\).", ["\\(xx'+yy'\\)."]))
    def g2(r): return dict(a=r.randint(2, 6), b=r.randint(1, 7))
    n2.append(calc("EPSA2 Orthogonalité", r"Pour quelle valeur de \(k\) les vecteurs \(\begin{pmatrix}k\\3\end{pmatrix}\) et \(\begin{pmatrix}{a}\\{b}\end{pmatrix}\) sont-ils orthogonaux ?", "-3*{b}/{a}", jeu(40, g2, 152),
        r"\(k\times{a}+3\times{b}=0\), donc \(k=\boxed{{=frac(-3*{b}/{a})}}\).", ["Impose un produit scalaire nul."]))
    def g3(r): return dict(a=r.randint(1, 6), b=r.randint(1, 6), c=r.randint(1, 6))
    n2.append(calc("EPSA3 Norme au carré", r"Calculer \(\left\|\begin{pmatrix}{a}\\{b}\\{c}\end{pmatrix}\right\|^2\).", "{a}*{a}+{b}*{b}+{c}*{c}", jeu(40, g3, 153),
        r"\({a}^2+{b}^2+{c}^2=\boxed{{=frac({a}*{a}+{b}*{b}+{c}*{c})}}\).", ["Somme des carrés des trois coordonnées."]))
    n3 = [rappel(r"<ul><li>\(\cos\theta=\dfrac{\vec u\cdot\vec v}{\|\vec u\|\,\|\vec v\|}\).</li></ul>"),
     cloze("EPSG1 Angle (TD)",
        r"<p>Soit \(\vec u=\begin{pmatrix}3\\4\end{pmatrix}\) et \(\vec v=\begin{pmatrix}1\\0\end{pmatrix}\).</p>"
        r"<p>1. Le produit scalaire vaut {1:NUMERICAL:=3#Oui : 3 × 1 + 4 × 0~%0%*#xx' + yy'}.</p>"
        r"<p>2. La norme de \(\vec u\) vaut {1:NUMERICAL:=5#Oui~%0%*#Racine de 9 + 16}.</p>"
        r"<p>3. Donc \(\cos\theta=\) {1:NUMERICAL:=3/5#Oui : 3 sur 5 × 1~%0%*#Produit scalaire divisé par le produit des normes}.</p>",
        r"<p><b>Corrigé.</b> \(\cos\theta=\dfrac{3}{5\times1}=\boxed{\dfrac35}\).</p>", ["Utilise la formule de l'angle."]),
     cloze("EPSG2 Orthogonalité (TD)",
        r"<p>Soit \(\vec u=\begin{pmatrix}3\\4\end{pmatrix}\) et \(\vec v=\begin{pmatrix}4\\-3\end{pmatrix}\).</p>"
        r"<p>1. \(\vec u\cdot\vec v=\) {1:NUMERICAL:=0#Oui : 12 − 12~%0%*#3 × 4 + 4 × (−3)}.</p>"
        r"<p>2. Les deux vecteurs ont la même norme, égale à {1:NUMERICAL:=5#Oui~%0%*#Racine de 25}.</p>"
        r"<p>3. Ces vecteurs sont {1:MULTICHOICE:=orthogonaux#Oui : produit scalaire nul~colinéaires#Le déterminant 3 × (−3) − 4 × 4 n'est pas nul}.</p>",
        r"<p><b>Corrigé.</b> Produit scalaire nul : \(\vec u\perp\vec v\).</p>", ["Calcule le produit scalaire."]),
    ]
    return {"n1": n1, "n2": n2, "n3": n3}

# ================================================================ M6t1 : exponentielle
FICHE_EXP = r'''
<p class="lede"><b>But :</b> manipuler \(e^x\) sans erreur, résoudre des équations et inéquations exponentielles et déterminer un signe. C'est la fonction des équations différentielles, des complexes (\(e^{i\theta}\)) et de Laplace.</p>
<div class="key"><b>À retenir</b>
<ul>
<li>\(e^{a+b}=e^a\,e^b\) ; \(e^{-a}=\dfrac1{e^a}\) ; \((e^a)^n=e^{na}\) ; \(e^0=1\).</li>
<li>\(e^x>0\) pour tout réel \(x\) ; \(e^x\) est strictement croissante ; \((e^x)'=e^x\).</li>
<li>\(e^a=e^b\iff a=b\) et \(e^a\lt e^b\iff a\lt b\).</li>
</ul></div>
<h4>Méthode 1 : simplifier</h4>
<div class="ex"><b>Exemple.</b>
\[\dfrac{e^{3x+1}\times e^{-x}}{e^{2}}=e^{3x+1-x-2}=\boxed{e^{2x-1}}\]
</div>
<h4>Méthode 2 : équations et inéquations</h4>
<p>On écrit les deux membres sous la forme \(e^{\dots}\), puis on compare les exposants.</p>
<div class="ex"><b>Exemple.</b>
\[e^{2x-1}=e^3\iff2x-1=3\iff\boxed{x=2}\qquad e^x>1\iff x>0\]
</div>
<h4>Méthode 3 : signe d'un produit</h4>
<div class="ex"><b>Exemple.</b> \(e^x>0\) toujours, donc \((x-2)\,e^x\) a le signe de \(x-2\) : positif pour \(x>2\).</div>
<h4>Pièges</h4>
<div class="trap"><ul>
<li>\(e^{a+b}\neq e^a+e^b\) : \(e^{0+0}=1\), mais \(e^0+e^0=2\).</li>
<li>\(e^x\) ne s'annule jamais : \(e^x=0\) n'a pas de solution.</li>
<li>\((e^x)^2=e^{2x}\), et non \(e^{x^2}\).</li>
</ul></div>
'''

def q_exp():
    n1 = [
     M("EE01 Produit", r"\(e^2\times e^3=\)", r"\(e^5\)", [(r"\(e^6\)", "On additionne les exposants."), (r"\(2e^3\)", "Ce n'est pas la règle du produit."), (r"\(e^{23}\)", "On ne concatène pas.")], "\\(e^{2+3}\\)."),
     M("EE02 Quotient", r"\(\dfrac{e^{3x}}{e^{x}}=\)", r"\(e^{2x}\)", [(r"\(e^{3}\)", "On soustrait les exposants : \\(3x-x=2x\\)."), (r"\(e^{4x}\)", "C'est un quotient : on soustrait."), (r"\(e^{3}\times e^{-x}\)", "\\(e^{3x}\\) n'est pas \\(e^3\\).")], "\\(e^{3x-x}\\)."),
     M("EE03 Puissance", r"\((e^x)^2=\)", r"\(e^{2x}\)", [(r"\(e^{x^2}\)", "\\((e^a)^n=e^{na}\\)."), (r"\(e^{x+2}\)", "Ce serait \\(e^x\\times e^2\\)."), (r"\(2e^x\)", "Ce serait \\(e^x+e^x\\).")], "\\(e^x\\times e^x=e^{2x}\\)."),
     M("EE04 Pas de solution", r"L'équation \(e^x=0\) a :", r"aucune solution", [(r"une solution : \(x=0\)", "\\(e^0=1\\)."), (r"une solution : \(x=-1\)", "\\(e^{-1}=\\frac1e\\neq0\\)."), (r"une infinité de solutions", "\\(e^x>0\\) pour tout réel.")], "\\(e^x>0\\)."),
     M("EE05 Équation", r"La solution de \(e^{2x-1}=e^3\) est :", r"\(x=2\)", [(r"\(x=1\)", "\\(2x-1=3\\) donne \\(2x=4\\)."), (r"\(x=\dfrac32\)", "On a oublié d'ajouter 1 avant de diviser."), (r"\(x=4\)", "On a oublié de diviser par 2.")], "\\(2x-1=3\\)."),
     M("EE06 Inéquation", r"\(e^x>1\) pour :", r"\(x>0\)", [(r"\(x>1\)", "\\(e^0=1\\)."), (r"\(x<0\)", "\\(e^x\\) est croissante."), (r"tout réel", "Pour \\(x=-1\\), \\(e^{-1}<1\\).")], "\\(e^x>e^0\\)."),
     M("EE07 Exposant négatif", r"\(e^{-x}=\)", r"\(\dfrac1{e^x}\)", [(r"\(-e^x\)", "\\(e^{-x}>0\\)."), (r"\(e^x\)", "Seulement si \\(x=0\\)."), (r"\(1-e^x\)", "Ce n'est pas la règle.")], "\\(e^{-a}=\\frac1{e^a}\\)."),
     M("EE08 Signe", r"\((x-2)\,e^x>0\) pour :", r"\(x>2\)", [(r"\(x<2\)", "\\(e^x>0\\), c'est \\(x-2\\) qui donne le signe."), (r"\(x>0\)", "Ce n'est pas \\(x\\) qui change de signe."), (r"tout réel", "Pour \\(x=0\\), \\(-2e^0<0\\).")], "le signe est celui de \\(x-2\\)."),
    ]
    n2 = [rappel(r"<ul><li>\(e^a=e^b\iff a=b\) ; \(e^a\lt e^b\iff a\lt b\) ; \(e^x>0\).</li></ul>")]
    def g1(r): return dict(a=r.randint(2, 6), b=r.randint(1, 8), c=r.randint(1, 9))
    n2.append(calc("EEXA1 Équation exponentielle", r"Résoudre \(e^{{a}x-{b}}=e^{{c}}\).", "({c}+{b})/{a}", jeu(40, g1, 161),
        r"\({a}x-{b}={c}\), donc \(x=\boxed{{=frac(({c}+{b})/{a})}}\).", ["Compare les exposants."]))
    def g2(r): return dict(a=r.randint(1, 6), b=r.randint(1, 6), c=r.randint(1, 6))
    n2.append(calc("EEXA2 Simplifier", r"On écrit \(\dfrac{e^{{a}}\times e^{{b}}}{e^{{c}}}=e^k\). Donner \(k\).", "{a}+{b}-{c}", jeu(40, g2, 162),
        r"\(k={a}+{b}-{c}=\boxed{{=frac({a}+{b}-{c})}}\).", ["Additionne dans le produit, soustrais dans le quotient."]))
    def g3(r): return dict(a=r.randint(2, 6), b=r.randint(1, 12))
    n2.append(calc("EEXA3 Inéquation", r"L'inéquation \(e^{{a}x}>e^{{b}}\) équivaut à \(x>m\). Donner \(m\).", "{b}/{a}", jeu(40, g3, 163),
        r"\({a}x>{b}\), donc \(x>\boxed{{=frac({b}/{a})}}\).", ["La fonction exponentielle est croissante : le sens est conservé."]))
    n3 = [rappel(r"<ul><li>On compare les exposants.</li></ul>"),
     cloze("EEXG1 Équation (TD)",
        r"<p>On résout \(e^{2x-1}=e^3\).</p>"
        r"<p>1. Les exposants sont égaux : \(2x-1=3\), donc \(2x=\) {1:NUMERICAL:=4#Oui~%0%*#3 + 1}.</p>"
        r"<p>2. Donc \(x=\) {1:NUMERICAL:=2#Oui~%0%*#4 divisé par 2}.</p>",
        r"<p><b>Corrigé.</b> \(e^{2x-1}=e^3\iff x=2\).</p>", ["On compare les exposants."]),
     cloze("EEXG2 Simplification (TD)",
        r"<p>On simplifie \(\dfrac{e^{3x+1}\times e^{-x}}{e^{2}}=e^{ax+b}\).</p>"
        r"<p>1. Le coefficient de \(x\) est \(a=\) {1:NUMERICAL:=2#Oui : 3 − 1~%0%*#3x + (−x)}.</p>"
        r"<p>2. La constante est \(b=\) {1:NUMERICAL:=-1#Oui : 1 − 2~%0%*#1 − 2}.</p>",
        r"<p><b>Corrigé.</b> \(e^{3x+1-x-2}=\boxed{e^{2x-1}}\).</p>", ["Additionne les exposants du produit, soustrais celui du quotient."]),
    ]
    return {"n1": n1, "n2": n2, "n3": n3}

# ================================================================ M6t2 : logarithme
FICHE_LN = r'''
<p class="lede"><b>But :</b> manipuler \(\ln\) (propriétés, équations, domaines). Le logarithme sert aux primitives de \(\dfrac1x\), aux équations différentielles et aux développements limités.</p>
<div class="key"><b>À retenir</b>
<ul>
<li>\(\ln\) est définie sur \(\left]0\,;+\infty\right[\), croissante, et réciproque de \(\exp\) : \(\ln(e^x)=x\) et \(e^{\ln x}=x\).</li>
<li>\(\ln(ab)=\ln a+\ln b\) ; \(\ln\dfrac ab=\ln a-\ln b\) ; \(\ln(a^n)=n\ln a\).</li>
<li>\(\ln1=0\) ; \(\ln e=1\) ; \((\ln x)'=\dfrac1x\).</li>
</ul></div>
<h4>Méthode 1 : calculer</h4>
<div class="ex"><b>Exemple.</b> \(\ln6-\ln2=\ln\dfrac62=\boxed{\ln3}\) ; \(\ln8=\ln2^3=\boxed{3\ln2}\).</div>
<h4>Méthode 2 : équations</h4>
<p>On donne d'abord le <b>domaine</b>, puis on applique \(\exp\) ou \(\ln\).</p>
<div class="ex"><b>Exemple.</b>
\[e^x=3\iff x=\ln3\qquad\ln(2x-1)=0\iff2x-1=1\iff x=1\]
Le domaine de \(\ln(2x-1)\) est \(2x-1>0\), c'est-à-dire \(x>\dfrac12\) : \(x=1\) convient.
</div>
<h4>Méthode 3 : inéquations</h4>
<div class="ex"><b>Exemple.</b> \(\ln x>1\iff x>e\), avec \(x>0\).</div>
<h4>Pièges</h4>
<div class="trap"><ul>
<li>\(\ln(a+b)\neq\ln a+\ln b\) : \(\ln(1+1)=\ln2\), mais \(\ln1+\ln1=0\).</li>
<li>On vérifie le domaine avant et après : une solution doit rendre positif ce qui est dans le \(\ln\).</li>
<li>\(\ln(a)-\ln(b)\) donne \(\ln\dfrac ab\), pas \(\dfrac{\ln a}{\ln b}\).</li>
</ul></div>
'''

def q_ln():
    n1 = [
     M("EL01 Différence", r"\(\ln6-\ln2=\)", r"\(\ln3\)", [(r"\(\ln4\)", "On divise : \\(\\ln\\frac62\\)."), (r"\(\ln12\)", "C'est la somme."), (r"\(\dfrac{\ln6}{\ln2}\)", "Ce n'est pas la règle.")], "\\(\\ln\\dfrac62\\)."),
     M("EL02 Puissance", r"\(\ln8=\)", r"\(3\ln2\)", [(r"\(8\ln2\)", "\\(8=2^3\\)."), (r"\(2\ln3\)", "\\(\\ln8=\\ln2^3\\)."), (r"\(\ln4+\ln2\)", "\\(\\ln4+\\ln2=\\ln8=3\\ln2\\), mais ce n'est pas la forme attendue.")], "\\(\\ln(a^n)=n\\ln a\\)."),
     M("EL03 Réciprocité", r"\(\ln\left(e^2\right)=\)", r"\(2\)", [(r"\(e^2\)", "\\(\\ln\\) est la réciproque de \\(\\exp\\)."), (r"\(2e\)", "\\(\\ln(e^2)=2\\ln e=2\\)."), (r"\(0\)", "\\(\\ln1=0\\), pas \\(\\ln(e^2)\\).")], "\\(\\ln(e^x)=x\\)."),
     M("EL04 Exponentielle de logarithme", r"\(e^{\ln5}=\)", r"\(5\)", [(r"\(\ln5\)", "\\(e^{\\ln a}=a\\)."), (r"\(e^5\)", "\\(\\exp\\) et \\(\\ln\\) s'annulent."), (r"\(1\)", "\\(e^{\\ln5}=5\\).")], "\\(e^{\\ln a}=a\\)."),
     M("EL05 Équation", r"La solution de \(e^x=3\) est :", r"\(x=\ln3\)", [(r"\(x=3\)", "\\(e^3\\neq3\\)."), (r"\(x=e^3\)", "On applique \\(\\ln\\), pas \\(\\exp\\)."), (r"\(x=\dfrac3e\)", "\\(\\ln\\) est la réciproque.")], "\\(x=\\ln3\\)."),
     M("EL06 Domaine", r"Le domaine de \(\ln(2x-1)\) est :", r"\(\left]\dfrac12\,;+\infty\right[\)", [(r"\(\left[\dfrac12\,;+\infty\right[\)", "\\(\\ln0\\) n'existe pas."), (r"\(\left]0\,;+\infty\right[\)", "Il faut \\(2x-1>0\\)."), (r"\(\mathbb R\)", "Il faut \\(2x-1>0\\).")], "\\(2x-1>0\\)."),
     M("EL07 Inéquation", r"\(\ln x>1\) pour :", r"\(x>e\)", [(r"\(x>1\)", "\\(\\ln1=0\\)."), (r"\(x>0\)", "\\(\\ln x\\) peut être négatif."), (r"\(x\lt e\)", "\\(\\ln\\) est croissante.")], "\\(\\ln x>\\ln e\\)."),
     M("EL08 Somme", r"\(\ln(a+b)\) est égal à :", r"on ne peut pas simplifier", [(r"\(\ln a+\ln b\)", "C'est \\(\\ln(ab)\\)."), (r"\(\ln a\times\ln b\)", "Aucune règle ne donne cela."), (r"\(\ln(ab)\)", "C'est le produit, pas la somme.")], "il n'y a pas de formule pour une somme."),
    ]
    n2 = [rappel(r"<ul><li>\(\ln(ab)=\ln a+\ln b\) ; \(\ln(a^n)=n\ln a\) ; domaine : l'intérieur du \(\ln\) est strictement positif.</li></ul>")]
    def g1(r): return dict(a=r.randint(2, 6), b=r.randint(2, 6))
    n2.append(calc("ELA1 Somme de logarithmes", r"On écrit \(\ln{a}+\ln{b}=\ln k\). Donner \(k\).", "{a}*{b}", jeu(40, g1, 171),
        r"\(\ln{a}+\ln{b}=\ln({a}\times{b})\), donc \(k=\boxed{{=frac({a}*{b})}}\).", ["\\(\\ln a+\\ln b=\\ln(ab)\\)."]))
    def g2(r): return dict(n=r.randint(2, 6))
    n2.append(calc("ELA2 Puissance de 2", r"On écrit \({n}\ln2=\ln k\). Donner \(k\).", "pow(2,{n})", jeu(40, g2, 172),
        r"\({n}\ln2=\ln(2^{n})\), donc \(k=\boxed{{=frac(pow(2,{n}))}}\).", ["\\(n\\ln a=\\ln(a^n)\\)."]))
    def g3(r): return dict(a=r.randint(2, 6), b=r.randint(1, 9))
    n2.append(calc("ELA3 Domaine", r"\(\ln({a}x-{b})\) est définie pour \(x>m\). Donner \(m\).", "{b}/{a}", jeu(40, g3, 173),
        r"\({a}x-{b}>0\iff x>\boxed{{=frac({b}/{a})}}\).", ["L'intérieur doit être strictement positif."]))
    n3 = [rappel(r"<ul><li>Domaine d'abord, puis \(\exp\) ou \(\ln\).</li></ul>"),
     cloze("ELG1 Équation (TD)",
        r"<p>On résout \(\ln(2x-1)=0\).</p>"
        r"<p>1. On passe à l'exponentielle : \(2x-1=e^0=\) {1:NUMERICAL:=1#Oui~%0%*#e puissance 0}.</p>"
        r"<p>2. Donc \(x=\) {1:NUMERICAL:=1#Oui : 2x = 2~%0%*#Ajoute 1 puis divise par 2}.</p>"
        r"<p>3. Le domaine impose \(x>\) {1:NUMERICAL:=1/2#Oui : 2x − 1 > 0~%0%*#Résous 2x − 1 > 0}.</p>",
        r"<p><b>Corrigé.</b> \(x=1>\dfrac12\) : \(\boxed{S=\{1\}}\).</p>", ["Pense au domaine."]),
     cloze("ELG2 Somme de logarithmes (TD)",
        r"<p>On résout \(\ln x+\ln(x-2)=\ln3\).</p>"
        r"<p>1. Le domaine impose \(x>\) {1:NUMERICAL:=2#Oui : x − 2 > 0~%0%*#Les deux arguments doivent être positifs}.</p>"
        r"<p>2. On obtient \(x(x-2)=3\), soit \(x^2-2x-3=0\) : les solutions sont \(-1\) et {1:NUMERICAL:=3#Oui~%0%*#Somme 2 et produit −3}.</p>"
        r"<p>3. La solution retenue est \(x=\) {1:NUMERICAL:=3#Oui : −1 est hors domaine~%0%*#Retiens celle qui est supérieure à 2}.</p>",
        r"<p><b>Corrigé.</b> \(\boxed{S=\{3\}}\) : \(-1\) n'est pas dans le domaine.</p>", ["Passe de la somme de logarithmes au produit."]),
    ]
    return {"n1": n1, "n2": n2, "n3": n3}

# ================================================================ M6t3 : primitives simples
FICHE_PRIM = r'''
<p class="lede"><b>But :</b> connaître les primitives usuelles et calculer une intégrale avec une primitive. C'est le point de départ du chapitre « Intégrales et primitives », des équations différentielles et de Laplace.</p>
<div class="key"><b>Primitives usuelles</b> (à une constante près)
<ul>
<li>\(\displaystyle\int x^n\,dx=\dfrac{x^{n+1}}{n+1}\) pour \(n\neq-1\) ; \(\displaystyle\int\dfrac1x\,dx=\ln|x|\).</li>
<li>\(\displaystyle\int e^x\,dx=e^x\) ; \(\displaystyle\int\cos x\,dx=\sin x\) ; \(\displaystyle\int\sin x\,dx=-\cos x\).</li>
<li>Avec \(a\neq0\) : \(\displaystyle\int e^{ax}\,dx=\dfrac1a e^{ax}\) ; \(\displaystyle\int\cos(ax)\,dx=\dfrac1a\sin(ax)\).</li>
</ul>
<p>Intégrale : \(\displaystyle\int_a^bf(x)\,dx=F(b)-F(a)\), où \(F\) est une primitive de \(f\).</p></div>
<h4>Méthode 1 : primitive d'une somme</h4>
<div class="ex"><b>Exemple.</b> \(f(x)=3x^2-2x+1\) a pour primitive \(F(x)=x^3-x^2+x\) : on dérive pour contrôler.</div>
<h4>Méthode 2 : fonctions composées avec une fonction affine</h4>
<div class="ex"><b>Exemple.</b>
\[\int e^{2x}\,dx=\dfrac12e^{2x}\qquad\int\dfrac1{2x+1}\,dx=\dfrac12\ln|2x+1|\]
On divise par la dérivée de l'intérieur (2).
</div>
<h4>Méthode 3 : intégrale définie</h4>
<div class="ex"><b>Exemple.</b>
\[\int_0^2(3x^2-2x+1)\,dx=\left[x^3-x^2+x\right]_0^2=(8-4+2)-0=\boxed6\]
\[\int_1^e\dfrac1x\,dx=\left[\ln x\right]_1^e=1-0=\boxed1\]
</div>
<h4>Pièges</h4>
<div class="trap"><ul>
<li>On oublie de diviser par \(n+1\) : \(\displaystyle\int x^2\,dx=\dfrac{x^3}3\), et non \(x^3\).</li>
<li>Le facteur \(\dfrac1a\) pour \(e^{ax}\) ou \(\cos(ax)\).</li>
<li>La primitive de \(\dfrac1x\) est \(\ln|x|\), pas \(\dfrac{x^0}{0}\).</li>
<li>Une primitive est définie à une constante près : pour un calcul d'intégrale, la constante disparaît.</li>
</ul></div>
'''

def q_prim():
    n1 = [
     M("EPR01 Polynôme", r"Une primitive de \(2x+1\) est :", r"\(x^2+x\)", [(r"\(2x^2+x\)", "On divise par 2 : \\(\\int2x=x^2\\)."), (r"\(x^2+1\)", "La primitive de 1 est \\(x\\)."), (r"\(2\)", "C'est la dérivée de \\(2x+1\\).")], "on dérive \\(x^2+x\\)."),
     M("EPR02 Puissance", r"\(\displaystyle\int x^2\,dx=\)", r"\(\dfrac{x^3}3\)", [(r"\(x^3\)", "On divise par \\(n+1=3\\)."), (r"\(2x\)", "C'est la dérivée."), (r"\(\dfrac{x^2}2\)", "L'exposant augmente de 1.")], "\\(\\dfrac{x^{n+1}}{n+1}\\)."),
     M("EPR03 Inverse", r"\(\displaystyle\int\dfrac1x\,dx=\)", r"\(\ln|x|\)", [(r"\(\dfrac{x^0}{0}\)", "Cette formule exclut \\(n=-1\\)."), (r"\(-\dfrac1{x^2}\)", "C'est la dérivée de \\(\\frac1x\\)."), (r"\(e^x\)", "Ce n'est pas la primitive de \\(\\frac1x\\).")], "\\((\\ln|x|)'=\\dfrac1x\\)."),
     M("EPR04 Exponentielle", r"Une primitive de \(e^{2x}\) est :", r"\(\dfrac12e^{2x}\)", [(r"\(e^{2x}\)", "Il manque le facteur \\(\\frac12\\)."), (r"\(2e^{2x}\)", "C'est la dérivée."), (r"\(\dfrac{e^{2x}}{2x}\)", "On divise par 2, pas par \\(2x\\).")], "on divise par la dérivée de l'intérieur."),
     M("EPR05 Intégrale", r"\(\displaystyle\int_0^23x^2\,dx=\)", r"\(8\)", [(r"\(12\)", "\\([x^3]_0^2=8\\)."), (r"\(6\)", "C'est la valeur de \\(3x^2\\) en... \\(12\\) ; la primitive est \\(x^3\\)."), (r"\(4\)", "\\(2^3=8\\).")], "\\([x^3]_0^2=8\\)."),
     M("EPR06 Cosinus", r"Une primitive de \(\cos(3x)\) est :", r"\(\dfrac13\sin(3x)\)", [(r"\(\sin(3x)\)", "Il manque \\(\\frac13\\)."), (r"\(-\dfrac13\sin(3x)\)", "Le signe est positif."), (r"\(3\sin(3x)\)", "On divise par 3, on ne multiplie pas.")], "on divise par 3."),
     M("EPR07 Intégrale de 1/x", r"\(\displaystyle\int_1^e\dfrac1x\,dx=\)", r"\(1\)", [(r"\(e\)", "\\([\\ln x]_1^e=\\ln e-\\ln1\\)."), (r"\(0\)", "\\(\\ln e=1\\)."), (r"\(e-1\)", "La primitive de \\(\\frac1x\\) est \\(\\ln x\\).")], "\\(\\ln e-\\ln1=1\\)."),
     M("EPR08 Fonction composée", r"Une primitive de \(\dfrac1{2x+1}\) sur \(\left]-\tfrac12\,;+\infty\right[\) est :", r"\(\dfrac12\ln(2x+1)\)", [(r"\(\ln(2x+1)\)", "On divise par la dérivée de l'intérieur."), (r"\(2\ln(2x+1)\)", "On divise par 2, on ne multiplie pas."), (r"\(-\dfrac1{(2x+1)^2}\)", "C'est la dérivée de \\(\\dfrac1{2x+1}\\) à un facteur près.")], "dérivée de l'intérieur : 2."),
    ]
    n2 = [rappel(r"<ul><li>\(\int_a^bf=F(b)-F(a)\) ; pour une fonction composée avec \(ax+b\), on divise par \(a\).</li></ul>")]
    def g1(r): return dict(a=r.randint(1, 6), b=r.randint(1, 6))
    n2.append(calc("EPRA1 Intégrale d'une fonction affine", r"Calculer \(\displaystyle\int_0^{{a}}(2x+{b})\,dx\).", "{a}*{a}+{a}*{b}", jeu(40, g1, 181),
        r"\(\left[x^2+{b}x\right]_0^{{a}}={a}^2+{b}\times{a}=\boxed{{=frac({a}*{a}+{a}*{b})}}\).", ["Primitive \\(x^2+{b}x\\)."]))
    def g2(r): return dict(a=r.randint(1, 5))
    n2.append(calc("EPRA2 Intégrale d'un carré", r"Calculer \(\displaystyle\int_0^{{a}}3x^2\,dx\).", "{a}*{a}*{a}", jeu(40, g2, 182),
        r"\(\left[x^3\right]_0^{{a}}=\boxed{{=frac({a}*{a}*{a})}}\).", ["Une primitive de \\(3x^2\\) est \\(x^3\\)."]))
    def g3(r): return dict(a=r.randint(2, 9))
    n2.append(calc("EPRA3 Intégrale de 1/x²", r"Calculer \(\displaystyle\int_1^{{a}}\dfrac1{x^2}\,dx\).", "1-1/{a}", jeu(40, g3, 183),
        r"Primitive \(-\dfrac1x\) : \(\left[-\dfrac1x\right]_1^{{a}}=-\dfrac1{a}+1=\boxed{{=frac(1-1/{a})}}\).", ["Une primitive de \\(\\frac1{x^2}\\) est \\(-\\frac1x\\)."]))
    n3 = [rappel(r"<ul><li>Primitive, puis \(F(b)-F(a)\).</li></ul>"),
     cloze("EPRG1 Intégrale d'un polynôme (TD)",
        r"<p>On calcule \(\displaystyle\int_0^2(3x^2-2x+1)\,dx\).</p>"
        r"<p>1. Une primitive est \(F(x)=x^3-x^2+kx\) avec \(k=\) {1:NUMERICAL:=1#Oui : la primitive de 1 est x~%0%*#La primitive de 1 est x}.</p>"
        r"<p>2. On a \(F(2)=\) {1:NUMERICAL:=6#Oui : 8 − 4 + 2~%0%*#2³ − 2² + 2}.</p>"
        r"<p>3. Donc l'intégrale vaut {1:NUMERICAL:=6#Oui : F(2) − F(0)~%0%*#F(2) moins F(0)}.</p>",
        r"<p><b>Corrigé.</b> \(F(2)-F(0)=\boxed6\).</p>", ["Calcule \\(F(2)\\) puis \\(F(0)\\)."]),
     cloze("EPRG2 Intégrale de 1/x² (TD)",
        r"<p>On calcule \(\displaystyle\int_1^2\dfrac1{x^2}\,dx\).</p>"
        r"<p>1. Une primitive est \(F(x)=-\dfrac1x\). Alors \(F(2)=\) {1:NUMERICAL:=-1/2#Oui~%0%*#−1 sur 2}.</p>"
        r"<p>2. Et \(F(1)=\) {1:NUMERICAL:=-1#Oui~%0%*#−1 sur 1}.</p>"
        r"<p>3. L'intégrale vaut {1:NUMERICAL:=1/2#Oui : −1/2 + 1~%0%*#F(2) − F(1)}.</p>",
        r"<p><b>Corrigé.</b> \(-\dfrac12-(-1)=\boxed{\dfrac12}\).</p>", ["Une primitive de \\(x^{-2}\\) est \\(-x^{-1}\\)."]),
    ]
    return {"n1": n1, "n2": n2, "n3": n3}
