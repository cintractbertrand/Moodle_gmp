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
