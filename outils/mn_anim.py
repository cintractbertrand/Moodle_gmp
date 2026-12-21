# -*- coding: utf-8 -*-
"""Animations « tableau » des lots 3 à 5 (étapes cumulées)."""
def S(lab, tex, say): return {"lab": lab, "tex": tex, "say": say}
LESSONS5 = {
 "mn_der": {"title": "Dériver et écrire la tangente", "steps": [
  S("La fonction", r"f(x)=x^3-3x+2", "On veut la tangente au point d'abscisse \\(a=2\\)."),
  S("La dérivée", r"f'(x)=3x^2-3", "\\((x^n)'=nx^{n-1}\\), \\((3x)'=3\\) et la constante disparaît."),
  S("Les valeurs en a", r"f(2)=8-6+2=4\qquad f'(2)=12-3=9", "On calcule la valeur de \\(f\\) et celle de \\(f'\\) en \\(a=2\\)."),
  S("La formule", r"y=f'(a)(x-a)+f(a)", "C'est l'équation de la tangente au point d'abscisse \\(a\\)."),
  S("Remplacer", r"y=9(x-2)+4", "On remplace \\(f'(2)\\), \\(a\\) et \\(f(2)\\)."),
  S("Conclusion", r"y=9x-14", "Contrôle : en \\(x=2\\), \\(9\\times2-14=4=f(2)\\).")]},
 "mn_var": {"title": "Tableau de variations d'une fonction", "steps": [
  S("La fonction", r"f(x)=x^2-4x", "On cherche où \\(f\\) croît et décroît."),
  S("La dérivée", r"f'(x)=2x-4", "On dérive."),
  S("Annuler la dérivée", r"2x-4=0\iff x=2", "Le seul point où \\(f'\\) change de signe."),
  S("Le signe", r"f'(x)<0\text{ si }x<2\qquad f'(x)>0\text{ si }x>2", "\\(2x-4\\) est croissante : négative avant 2, positive après."),
  S("Les variations", r"f\searrow\text{ sur }]-\infty\,;2]\qquad f\nearrow\text{ sur }[2\,;+\infty[", "\\(f'<0\\) : \\(f\\) décroît ; \\(f'>0\\) : \\(f\\) croît."),
  S("Le minimum", r"f(2)=4-8=-4", "Le minimum vaut \\(-4\\), atteint en \\(x=2\\).")]},
 "mn_tri": {"title": "Résoudre une équation avec le cercle trigonométrique", "steps": [
  S("L'équation", r"\cos x=\dfrac12\quad\text{avec }x\in[0\,;2\pi[", "On cherche les points du cercle d'abscisse \\(\\frac12\\)."),
  S("Valeur remarquable", r"\cos\dfrac\pi3=\dfrac12", "Première solution : \\(x=\\frac\\pi3\\)."),
  S("Symétrie", r"\cos(-x)=\cos x\Longrightarrow x=-\dfrac\pi3", "Le cosinus est pair : l'autre point est symétrique par rapport à l'axe des abscisses."),
  S("Dans [0 ; 2π[", r"-\dfrac\pi3+2\pi=\dfrac{5\pi}3", "On ajoute \\(2\\pi\\) pour revenir dans l'intervalle."),
  S("Conclusion", r"S=\left\{\dfrac\pi3\,;\dfrac{5\pi}3\right\}", "Deux points du cercle, donc deux solutions.")]},
 "mn_vec": {"title": "Vecteur, norme et orthogonalité", "steps": [
  S("Les points", r"A(1\,;2)\qquad B(4\,;6)", "On veut le vecteur \\(\\overrightarrow{AB}\\) et la distance \\(AB\\)."),
  S("Le vecteur", r"\overrightarrow{AB}=\begin{pmatrix}4-1\\6-2\end{pmatrix}=\begin{pmatrix}3\\4\end{pmatrix}", "Arrivée moins départ."),
  S("La norme", r"AB=\sqrt{3^2+4^2}=\sqrt{25}=5", "Pythagore sur les coordonnées."),
  S("Un autre vecteur", r"\vec v=\begin{pmatrix}4\\-3\end{pmatrix}", "Est-il orthogonal à \\(\\overrightarrow{AB}\\) ?"),
  S("Produit scalaire", r"\overrightarrow{AB}\cdot\vec v=3\times4+4\times(-3)=0", "On multiplie coordonnée par coordonnée et on additionne."),
  S("Conclusion", r"\overrightarrow{AB}\perp\vec v", "Produit scalaire nul : les vecteurs sont orthogonaux.")]},
 "mn_exp": {"title": "Équation avec exponentielle et logarithme", "steps": [
  S("L'équation", r"3e^{2x}=12", "On isole d'abord l'exponentielle."),
  S("Isoler", r"e^{2x}=4", "On divise par 3 des deux côtés."),
  S("Appliquer ln", r"2x=\ln4", "\\(\\ln\\) est la réciproque de \\(\\exp\\) : \\(\\ln(e^{2x})=2x\\)."),
  S("Résoudre", r"x=\dfrac{\ln4}2=\ln2", "\\(\\ln4=2\\ln2\\), donc on divise par 2."),
  S("Contrôle", r"3e^{2\ln2}=3\times e^{\ln4}=3\times4=12", "La solution convient.")]},
 "mn_int": {"title": "Calculer une intégrale avec une primitive", "steps": [
  S("L'intégrale", r"I=\displaystyle\int_1^2\left(2x+\dfrac1{x^2}\right)dx", "On cherche une primitive de chaque terme."),
  S("Une primitive", r"F(x)=x^2-\dfrac1x", "\\(x^2\\) pour \\(2x\\) et \\(-\\frac1x\\) pour \\(\\frac1{x^2}\\) : on dérive pour contrôler."),
  S("Valeur en 2", r"F(2)=4-\dfrac12=\dfrac72", "On remplace \\(x\\) par la borne du haut."),
  S("Valeur en 1", r"F(1)=1-1=0", "Puis par la borne du bas."),
  S("Conclusion", r"I=F(2)-F(1)=\dfrac72", "Borne du haut moins borne du bas.")]},
 "mn_pyt": {"title": "Pythagore et Thalès dans une figure", "steps": [
  S("La figure", r"(MN)\parallel(BC)\quad AM=2,\ AB=6,\ BC=9", "On cherche \\(MN\\)."),
  S("Thalès", r"\dfrac{MN}{BC}=\dfrac{AM}{AB}", "Rapports de segments du même côté du triangle."),
  S("Remplacer", r"\dfrac{MN}{9}=\dfrac26", "On met les valeurs connues."),
  S("Résoudre", r"MN=9\times\dfrac26=3", "Produit en croix."),
  S("Pythagore", r"\text{si }ABC\text{ rectangle en }A\text{ avec }AB=6,\ AC=8:\ BC=\sqrt{36+64}=10", "L'hypoténuse est le côté en face de l'angle droit.")]},
}
# thème du site (chapitre, rang) -> animation à insérer avant la première méthode
ANIM = {("M3", 2): "mn_der", ("M3", 3): "mn_var", ("M4", 1): "mn_tri", ("M5", 3): "mn_vec",
        ("M6", 2): "mn_exp", ("M6", 3): "mn_int", ("M7", 4): "mn_pyt"}

# ---- 21/12 : une animation pour chaque thème qui n'en avait pas (exemples différents de ceux des fiches) ----
def F(lab, tex, say, **fig): return dict(S(lab, tex, say), fig=fig)
def G(title, view, steps): return {"title": title, "fig": "graph", "view": view, "steps": steps}
V = lambda a, b, c, d, t=1: {"xr": [a, b], "yr": [c, d], "tick": t}
LESSONS5.update({
 "mn_puis": {"title": "Simplifier un quotient avec puissances et racines", "steps": [
  S("L'expression", r"A=\dfrac{\sqrt{12}\times2^3}{6\sqrt3}", "On simplifie d'abord la racine, puis les puissances."),
  S("La racine", r"\sqrt{12}=\sqrt{4\times3}=2\sqrt3", "4 est le plus grand carré parfait qui divise 12."),
  S("Remplacer", r"A=\dfrac{2\sqrt3\times2^3}{6\sqrt3}", "On garde tout sous forme de produit."),
  S("Barrer le facteur commun", r"A=\dfrac{2\times2^3}{6}", "\\(\\sqrt3\\) est un facteur en haut et en bas : on le simplifie."),
  S("Les puissances", r"2\times2^3=2^{1+3}=2^4=16", "Même base : on additionne les exposants."),
  S("Conclusion", r"A=\dfrac{16}{6}=\dfrac83", "On termine par la fraction irréductible.")]},
 "mn_iden": {"title": "Factoriser avec une identité remarquable", "steps": [
  S("L'expression", r"A=(2x+1)^2-9", "Une différence : on cherche deux carrés."),
  S("Deux carrés", r"A=(2x+1)^2-3^2", "\\(9=3^2\\) : on reconnaît \\(a^2-b^2\\) avec \\(a=2x+1\\) et \\(b=3\\)."),
  S("L'identité", r"a^2-b^2=(a-b)(a+b)", "On l'écrit avant de remplacer."),
  S("Remplacer", r"A=(2x+1-3)(2x+1+3)", "On garde bien \\(2x+1\\) en entier dans chaque facteur."),
  S("Réduire", r"A=(2x-2)(2x+4)", "On calcule dans chaque parenthèse."),
  S("Factoriser complètement", r"A=2(x-1)\times2(x+2)=4(x-1)(x+2)", "Il restait un facteur 2 dans chaque parenthèse."),
  S("Contrôle en x = 0", r"(0+1)^2-9=-8\qquad4\times(-1)\times2=-8", "Les deux écritures donnent la même valeur.")]},
 "mn_sign": G("Résoudre une inéquation du second degré", V(-1.5, 5.5, -3, 6), [
  F("L'inéquation", r"x^2-4x+3>0", "On cherche où la courbe est au-dessus de l'axe des abscisses.", curves=[{"f": "x*x-4*x+3", "cls": "c1"}]),
  S("Le discriminant", r"\Delta=(-4)^2-4\times1\times3=4", "\\(\\Delta>0\\) : il y a deux racines réelles."),
  F("Les racines", r"x_1=\dfrac{4-2}2=1\qquad x_2=\dfrac{4+2}2=3", "La courbe coupe l'axe en 1 et en 3.", pts=[[1, 0, "1", "below"], [3, 0, "3", "below"]]),
  S("La règle du signe", r"a=1>0", "Un trinôme est du signe de \\(a\\) à l'extérieur des racines, du signe contraire entre les racines."),
  F("Lecture sur le dessin", r"x^2-4x+3<0\iff x\in\,]1\,;3[", "Entre les racines, la courbe est sous l'axe.", fills=[{"f": "x*x-4*x+3", "a": 1, "b": 3, "cls": "c2"}]),
  F("Conclusion", r"S=\,]-\infty\,;1[\,\cup\,]3\,;+\infty[", "L'inégalité est stricte : 1 et 3 sont exclus.", segs=[[-1.5, 0, 1, 0], [3, 0, 5.5, 0]])]),
 "mn_sys": G("Résoudre un système et le lire sur un dessin", V(-1, 5, -2, 5), [
  S("Le système", r"\begin{cases}x+2y=5\\3x-y=1\end{cases}", "Deux inconnues, deux équations : chaque équation est celle d'une droite."),
  F("Première droite", r"x+2y=5\iff y=\dfrac{5-x}2", "On isole \\(y\\) pour tracer la droite.", curves=[{"f": "(5-x)/2", "cls": "c1"}]),
  F("Deuxième droite", r"3x-y=1\iff y=3x-1", "Même chose pour la deuxième équation.", curves=[{"f": "3*x-1", "cls": "c2"}]),
  S("Combiner", r"\begin{cases}x+2y=5\\6x-2y=2\end{cases}", "On multiplie la deuxième ligne par 2 : les termes en \\(y\\) sont opposés."),
  S("Additionner", r"7x=7\iff x=1", "Les \\(y\\) disparaissent, il reste une seule inconnue."),
  S("Remonter", r"1+2y=5\iff y=2", "On remplace \\(x\\) par 1 dans la première équation."),
  F("Conclusion", r"S=\{(1\,;2)\}", "La solution est le point d'intersection des deux droites. Contrôle : \\(3\\times1-2=1\\).", pts=[[1, 2, "(1 ; 2)", "right"]])]),
 "mn_dom": G("Domaine d'une fonction avec racine et quotient", V(-3, 6, -4, 5), [
  S("La fonction", r"f(x)=\dfrac{\sqrt{x+2}}{x-1}", "Deux opérations peuvent poser problème : la racine et la division."),
  S("La racine", r"x+2\geq0\iff x\geq-2", "On ne prend la racine que d'un nombre positif ou nul."),
  S("Le dénominateur", r"x-1\neq0\iff x\neq1", "On ne divise pas par zéro."),
  S("Les deux à la fois", r"D=[-2\,;1[\,\cup\,]1\,;+\infty[", "On garde les \\(x\\) qui vérifient les deux conditions."),
  F("La courbe", r"f(-2)=\dfrac{0}{-3}=0", "La courbe commence en \\(x=-2\\) et n'a aucun point d'abscisse 1.", curves=[{"f": "sqrt(x+2)/(x-1)", "x": [-2, 0.98], "cls": "c1"}, {"f": "sqrt(x+2)/(x-1)", "x": [1.02, 6], "cls": "c1"}], segs=[[1, -4, 1, 5, "", 1]], pts=[[-2, 0, "−2", "above"]])]),
 "mn_addi": {"title": "Calculer sin(π/12) avec une formule d'addition", "steps": [
  S("L'idée", r"\dfrac\pi{12}=\dfrac\pi3-\dfrac\pi4", "On écrit l'angle avec deux angles du tableau de valeurs."),
  S("La formule", r"\sin(a-b)=\sin a\cos b-\cos a\sin b", "On l'écrit avant de remplacer."),
  S("Remplacer", r"\sin\dfrac\pi{12}=\sin\dfrac\pi3\cos\dfrac\pi4-\cos\dfrac\pi3\sin\dfrac\pi4", "Ici \\(a=\\frac\\pi3\\) et \\(b=\\frac\\pi4\\)."),
  S("Les valeurs", r"\sin\dfrac\pi{12}=\dfrac{\sqrt3}2\times\dfrac{\sqrt2}2-\dfrac12\times\dfrac{\sqrt2}2", "Quatre valeurs remarquables à connaître."),
  S("Conclusion", r"\sin\dfrac\pi{12}=\dfrac{\sqrt6-\sqrt2}4", "Même dénominateur 4, et \\(\\sqrt3\\times\\sqrt2=\\sqrt6\\).")]},
 "mn_coli": G("Trois points sont-ils alignés ?", V(-1, 8, -1, 6), [
  F("Les points", r"A(1\,;1)\qquad B(3\,;2)\qquad C(7\,;4)", "Alignés veut dire : \\(\\overrightarrow{AB}\\) et \\(\\overrightarrow{AC}\\) sont colinéaires.", pts=[[1, 1, "A", "above"], [3, 2, "B", "above"], [7, 4, "C", "above"]]),
  F("Premier vecteur", r"\overrightarrow{AB}=\begin{pmatrix}3-1\\2-1\end{pmatrix}=\begin{pmatrix}2\\1\end{pmatrix}", "Arrivée moins départ.", segs=[[1, 1, 3, 2, "", 0, 1]]),
  F("Deuxième vecteur", r"\overrightarrow{AC}=\begin{pmatrix}7-1\\4-1\end{pmatrix}=\begin{pmatrix}6\\3\end{pmatrix}", "Même point de départ \\(A\\).", segs=[[1, 1, 7, 4, "", 1, 1]]),
  S("Le test", r"xy'-x'y=2\times3-6\times1=0", "Produit en croix des coordonnées : il est nul."),
  S("Conclusion", r"\overrightarrow{AC}=3\,\overrightarrow{AB}", "Les vecteurs sont colinéaires avec un point commun : \\(A\\), \\(B\\) et \\(C\\) sont alignés.")]),
 "mn_droi": G("Équation de la droite passant par deux points", V(-2, 6, -1, 6), [
  F("Les points", r"A(-1\,;5)\qquad B(3\,;3)", "On cherche \\(y=mx+p\\).", pts=[[-1, 5, "A", "above"], [3, 3, "B", "above"]]),
  S("La pente", r"m=\dfrac{y_B-y_A}{x_B-x_A}=\dfrac{3-5}{3-(-1)}=-\dfrac12", "Différence des \\(y\\) sur différence des \\(x\\), dans le même ordre."),
  S("L'ordonnée à l'origine", r"3=-\dfrac12\times3+p\iff p=\dfrac92", "La droite passe par \\(B\\) : ses coordonnées vérifient l'équation."),
  F("L'équation", r"y=-\dfrac12x+\dfrac92", "On trace la droite obtenue.", curves=[{"f": "-x/2+4.5", "cls": "c1"}]),
  S("Contrôle avec A", r"-\dfrac12\times(-1)+\dfrac92=\dfrac{10}2=5", "On retrouve l'ordonnée de \\(A\\).")]),
 "mn_expo": {"title": "Équation du second degré cachée avec l'exponentielle", "steps": [
  S("L'équation", r"e^{2x}-5e^x+6=0", "\\(e^{2x}=(e^x)^2\\) : on reconnaît un second degré."),
  S("Changer d'inconnue", r"X=e^x\quad\text{avec }X>0", "Une exponentielle est toujours strictement positive."),
  S("Le second degré", r"X^2-5X+6=0", "On remplace \\(e^{2x}\\) par \\(X^2\\)."),
  S("Les racines", r"\Delta=25-24=1\qquad X_1=2\qquad X_2=3", "\\(X=\\frac{5\\pm1}2\\). Les deux sont positives : on les garde."),
  S("Revenir à x", r"e^x=2\iff x=\ln2\qquad e^x=3\iff x=\ln3", "On applique \\(\\ln\\) des deux côtés."),
  S("Conclusion", r"S=\{\ln2\,;\ln3\}", "Une racine \\(X\\) négative ou nulle aurait été rejetée.")]},
 "mn_pour": {"title": "Retrouver le prix avant une remise", "steps": [
  S("Le problème", r"\text{après une remise de }20\,\%\text{, un outil coûte }60\text{ euros}", "On cherche le prix de départ \\(P\\)."),
  S("Le coefficient", r"1-\dfrac{20}{100}=0{,}8", "Baisser de 20 %, c'est multiplier par 0,8."),
  S("L'équation", r"P\times0{,}8=60", "Prix de départ × coefficient = prix final."),
  S("Résoudre", r"P=\dfrac{60}{0{,}8}=75", "On divise par le coefficient."),
  S("Le piège", r"60\times1{,}2=72\neq75", "Ajouter 20 % au prix final ne redonne pas le prix de départ : les 20 % portent sur \\(P\\)."),
  S("Contrôle", r"75\times0{,}8=60", "On retrouve bien le prix après remise.")]},
 "mn_mise": {"title": "Mettre un problème de géométrie en équation", "steps": [
  S("Le problème", r"\text{un rectangle a un périmètre de }34\text{ cm}", "Sa longueur mesure 5 cm de plus que sa largeur. Quelles sont ses dimensions ?"),
  S("Choisir l'inconnue", r"x=\text{largeur, en cm}\qquad x>0", "On écrit toujours ce que représente \\(x\\)."),
  S("Traduire", r"\text{longueur}=x+5", "« 5 cm de plus que la largeur »."),
  S("L'équation", r"2\big(x+(x+5)\big)=34", "Périmètre = 2 × (largeur + longueur)."),
  S("Résoudre", r"4x+10=34\iff4x=24\iff x=6", "On développe, puis on isole \\(x\\)."),
  S("Conclure et vérifier", r"\text{largeur }6\text{ cm, longueur }11\text{ cm}", "Contrôle : \\(2\\times(6+11)=34\\).")]},
 "mn_flet": {"title": "Soustraire deux fractions avec des lettres", "steps": [
  S("L'expression", r"A=\dfrac{3}{x-1}-\dfrac{2}{x+1}\quad(x\neq1,\ x\neq-1)", "On note d'abord les valeurs interdites."),
  S("Dénominateur commun", r"(x-1)(x+1)", "Aucun facteur commun : on prend le produit."),
  S("Réécrire", r"A=\dfrac{3(x+1)}{(x-1)(x+1)}-\dfrac{2(x-1)}{(x-1)(x+1)}", "On multiplie chaque fraction en haut et en bas par ce qui lui manque."),
  S("Une seule fraction", r"A=\dfrac{3(x+1)-2(x-1)}{(x-1)(x+1)}", "On garde les parenthèses : le signe moins porte sur tout \\(2(x-1)\\)."),
  S("Développer le haut", r"3x+3-2x+2=x+5", "\\(-2\\times(-1)=+2\\) : c'est l'erreur de signe classique."),
  S("Conclusion", r"A=\dfrac{x+5}{(x-1)(x+1)}", "Contrôle en \\(x=0\\) : \\(-3-2=-5\\) et \\(\\frac{5}{-1}=-5\\).")]},
 "mn_vol": {"title": "Volume d'une pièce percée", "steps": [
  S("La pièce", r"\text{cylindre : rayon }R=4\text{ cm, hauteur }h=10\text{ cm}", "Elle est percée sur toute sa hauteur par un trou de rayon \\(r=2\\) cm."),
  S("La formule", r"V=\pi R^2h", "Aire du disque de base × hauteur."),
  S("Le cylindre plein", r"V_1=\pi\times4^2\times10=160\pi", "On garde \\(\\pi\\) : la valeur reste exacte."),
  S("Le trou", r"V_2=\pi\times2^2\times10=40\pi", "Rayon divisé par 2 : volume divisé par 4."),
  S("Conclusion", r"V=V_1-V_2=120\pi\ \text{cm}^3", "On retire le volume du trou.")]},
})
ANIM.update({("M1", 2): "mn_puis", ("M1", 3): "mn_iden", ("M2", 3): "mn_sign", ("M2", 4): "mn_sys", ("M3", 1): "mn_dom",
             ("M4", 2): "mn_addi", ("M5", 1): "mn_coli", ("M5", 2): "mn_droi", ("M6", 1): "mn_expo",
             ("M7", 1): "mn_pour", ("M7", 2): "mn_mise", ("M7", 3): "mn_flet", ("M7", 5): "mn_vol"})
