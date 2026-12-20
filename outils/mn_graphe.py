# -*- coding: utf-8 -*-
"""Constellations Collège (C) et Lycée (L) : nœuds, liens entre thèmes, liens vers les chapitres 01-17.
Utilisé par graphe_json.py (graphe.json) et mise_a_niveau.py (prérequis dans les fiches)."""

SEMLAB = {'C': 'Mise à niveau · Collège', 'L': 'Mise à niveau · Lycée'}
# notion de la constellation -> thème du site déjà écrit (les autres : « fiche en préparation »)
CONSTRUIT = {'mC1a': 'M1t1', 'mC1b': 'M1t2', 'mL1b': 'M1t2', 'mC2a': 'M1t3', 'mL1a': 'M1t3',
             'mC2b': 'M2t1', 'mL2a': 'M2t2', 'mL2b': 'M2t3', 'mL2c': 'M2t4',
             'mC3a': 'M3t1', 'mL3a': 'M3t1', 'mL3b': 'M3t2', 'mC3b': 'M3t3', 'mL3c': 'M3t3',
             'mC4b': 'M4t1', 'mL4a': 'M4t1', 'mL4b': 'M4t1', 'mL4c': 'M4t2',
             'mL5a': 'M5t1', 'mL5b': 'M5t2', 'mL5c': 'M5t3', 'mL6a': 'M6t1', 'mL6b': 'M6t2', 'mL6c': 'M6t3',
             'mC1c': 'M7t1', 'mC2c': 'M7t2', 'mL1c': 'M7t3', 'mC4a': 'M7t4', 'mC4c': 'M7t5'}

# (id chapitre, semestre, titre, [(id notion, titre)])
CHAPS = [
 ('mC1', 'C', 'C1 · Nombres et calcul', [('mC1a', 'Fractions'), ('mC1b', 'Puissances et priorités opératoires'), ('mC1c', 'Proportionnalité et pourcentages')]),
 ('mC2', 'C', 'C2 · Calcul littéral et équations', [('mC2a', 'Développer et factoriser'), ('mC2b', 'Équations et inéquations du 1er degré'), ('mC2c', 'Mise en équation d\'un problème')]),
 ('mC3', 'C', 'C3 · Fonctions et graphiques', [('mC3a', 'Fonction affine et droite'), ('mC3b', 'Lire un graphique')]),
 ('mC4', 'C', 'C4 · Géométrie', [('mC4a', 'Pythagore et Thalès'), ('mC4b', 'Trigonométrie du triangle rectangle'), ('mC4c', 'Aires et volumes')]),
 ('mL1', 'L', 'L1 · Calcul algébrique', [('mL1a', 'Identités remarquables'), ('mL1b', 'Puissances et racines carrées'), ('mL1c', 'Fractions avec des lettres')]),
 ('mL2', 'L', 'L2 · Équations et inéquations', [('mL2a', 'Équation du second degré'), ('mL2b', 'Signe d\'une expression'), ('mL2c', 'Systèmes de deux équations')]),
 ('mL3', 'L', 'L3 · Fonctions et dérivation', [('mL3a', 'Fonctions de référence'), ('mL3b', 'Nombre dérivé et dérivées usuelles'), ('mL3c', 'Variations et lecture de courbe')]),
 ('mL4', 'L', 'L4 · Trigonométrie', [('mL4a', 'Cercle trigonométrique et radians'), ('mL4b', 'Valeurs remarquables'), ('mL4c', 'Formules d\'addition et de duplication')]),
 ('mL5', 'L', 'L5 · Vecteurs et géométrie repérée', [('mL5a', 'Vecteurs et coordonnées'), ('mL5b', 'Droites et équations'), ('mL5c', 'Produit scalaire')]),
 ('mL6', 'L', 'L6 · Exponentielle, logarithme, primitives', [('mL6a', 'Fonction exponentielle'), ('mL6b', 'Logarithme népérien'), ('mL6c', 'Primitives simples')]),
]

P, O = 'prerequis', 'outil'
# Liens entre thèmes de la mise à niveau (collège -> lycée, puis au sein du lycée)
INTER = [
 ('mC1a', 'mC2b', P, 'équations avec des fractions'), ('mC1a', 'mL1c', P, 'même méthode avec des lettres'),
 ('mC1b', 'mL1b', P, 'puissances puis racines carrées'), ('mC1c', 'mC3a', O, 'coefficient de proportionnalité = pente'),
 ('mC2a', 'mL1a', P, 'identités remarquables = factorisations'), ('mC2a', 'mC2b', P, 'développer pour résoudre'),
 ('mC2b', 'mL2a', P, 'résoudre pas à pas avant le second degré'), ('mC2b', 'mC2c', P, 'résoudre l\'équation obtenue'),
 ('mC2b', 'mL2c', P, 'isoler une inconnue puis substituer'), ('mC2c', 'mL2c', O, 'un problème à deux inconnues'),
 ('mC3a', 'mL3a', P, 'la droite est la première fonction de référence'), ('mC3a', 'mL5b', P, 'équation réduite d\'une droite'),
 ('mC3b', 'mL3c', P, 'lire variations et extrema sur une courbe'), ('mC4a', 'mL5a', P, 'norme d\'un vecteur = Pythagore'),
 ('mC4a', 'mL5c', O, 'Pythagore et produit scalaire'), ('mC4b', 'mL4a', P, 'cos, sin, tan puis cercle trigonométrique'),
 ('mC4c', 'mL5a', O, 'figures dans un repère'),
 ('mL1a', 'mL2a', P, 'forme canonique et factorisation'), ('mL1b', 'mL2a', P, 'racines du discriminant'),
 ('mL1c', 'mL2b', O, 'signe d\'un quotient'), ('mL2a', 'mL2b', P, 'signe d\'un trinôme'),
 ('mL2b', 'mL3c', P, 'signe de f\' pour les variations'), ('mL3a', 'mL3b', P, 'dériver les fonctions de référence'),
 ('mL3b', 'mL3c', P, 'f\' donne les variations'), ('mL3a', 'mL6a', P, 'allure de exp et ln'),
 ('mL3b', 'mL6c', P, 'primitive = dérivée à l\'envers'), ('mL6a', 'mL6b', P, 'ln est la réciproque de exp'),
 ('mL4a', 'mL4b', P, 'lire cos et sin sur le cercle'), ('mL4b', 'mL4c', P, 'valeurs avant formules'),
 ('mL4b', 'mL5c', O, 'cos dans le produit scalaire'), ('mL5a', 'mL5b', P, 'vecteur directeur d\'une droite'),
 ('mL5b', 'mL5c', P, 'droites orthogonales'), ('mL3b', 'mL6b', O, '(ln x)\' = 1/x'),
]
# Liens vers les notions des chapitres 01-17 du site (id site = cNNtK)
SITE = [
 ('mC1a', 'c01t1', P, 'quotient de complexes : conjugué puis fraction'), ('mC1a', 'c10t1', P, 'forme irréductible et pôles'), ('mC1a', 'c10t2', P, 'éléments simples : dénominateurs communs'),
 ('mC1a', 'c04t3', O, 'inverse d\'une matrice : coefficients fractionnaires'), ('mC1a', 'c05t3', O, 'Cramer : quotients de déterminants'),
 ('mC1b', 'c01t2', P, 'puissances de complexes (Moivre)'), ('mC1b', 'c09t2', O, 'puissances dans les développements limités'), ('mC1b', 'c11t1', O, 'primitives de puissances'),
 ('mC1c', 'c07t1', O, 'taux d\'accroissement'), ('mC1c', 'c14t4', O, 'masse = densité × volume'),
 ('mC2a', 'c02t3', P, 'factoriser un polynôme'), ('mC2a', 'c01t1', O, 'développer (a+ib)(c+id)'), ('mC2a', 'c10t1', O, 'factoriser le dénominateur'),
 ('mC2b', 'c05t3', P, 'résoudre un système'), ('mC2b', 'c12t1', P, 'résoudre ay\' + by = 0'), ('mC2b', 'c03t1', O, 'coordonnées dans une base'), ('mC2b', 'c06t2', O, 'résoudre det(A − λI) = 0'),
 ('mC2c', 'c14t4', O, 'poser une équation avec une application'), ('mC2c', 'c12t3', O, 'identifier les coefficients'),
 ('mC3a', 'c07t1', P, 'tangente = droite affine'), ('mC3a', 'c13t1', O, 'plan tangent'), ('mC3a', 'c04t1', O, 'application linéaire x ↦ ax'),
 ('mC3b', 'c07t3', P, 'tableau de variations d\'une courbe'), ('mC3b', 'c15t3', O, 'allure d\'une courbe paramétrée'), ('mC3b', 'c16t1', O, 'allure d\'une courbe polaire'),
 ('mC4a', 'c03t2', P, 'norme et produit scalaire'), ('mC4a', 'c01t1', O, 'module d\'un complexe'),
 ('mC4b', 'c01t1', P, 'forme trigonométrique'), ('mC4b', 'c14t2', O, 'coordonnées polaires'), ('mC4b', 'c16t1', O, 'r et θ'),
 ('mC4c', 'c14t4', P, 'aires et volumes par intégrales'), ('mC4c', 'c14t1', O, 'décrire un domaine'),
 ('mL1a', 'c01t1', P, 'conjugué : (a+ib)(a−ib)'), ('mL1a', 'c01t3', P, 'forme canonique et racines carrées'), ('mL1a', 'c02t3', P, 'factorisation de polynômes'), ('mL1a', 'c09t2', O, 'produits de développements'),
 ('mL1b', 'c01t3', P, 'racines carrées de complexes'), ('mL1b', 'c01t4', O, 'racines n-ièmes'), ('mL1b', 'c08t3', O, 'simplifier avec des racines'), ('mL1b', 'c09t2', O, 'DL de racines'),
 ('mL1c', 'c10t1', P, 'fractions rationnelles'), ('mL1c', 'c10t2', P, 'décomposition en éléments simples'), ('mL1c', 'c10t3', P, 'réduction au même dénominateur'), ('mL1c', 'c11t3', O, 'intégrer une fraction'),
 ('mL2a', 'c01t3', P, 'équation du second degré dans ℂ'), ('mL2a', 'c02t3', P, 'racines d\'un trinôme'), ('mL2a', 'c12t3', P, 'équation caractéristique'), ('mL2a', 'c13t4', O, 'discriminant rt − s²'), ('mL2a', 'c06t2', O, 'polynôme caractéristique'),
 ('mL2b', 'c07t3', P, 'signe de f\''), ('mL2b', 'c13t4', O, 'nature d\'un point critique'), ('mL2b', 'c09t3', O, 'position d\'une courbe et de sa tangente'), ('mL2b', 'c14t1', O, 'décrire un domaine par inégalités'),
 ('mL2c', 'c05t3', P, 'systèmes linéaires'), ('mL2c', 'c03t1', O, 'coordonnées dans une base'), ('mL2c', 'c06t2', O, 'vecteurs propres'),
 ('mL3a', 'c07t1', P, 'dérivées de fonctions usuelles'), ('mL3a', 'c08t1', P, 'fonctions réciproques'), ('mL3a', 'c09t2', P, 'développements limités usuels'),
 ('mL3b', 'c07t1', P, 'nombre dérivé'), ('mL3b', 'c07t2', P, 'produit, quotient, composée'), ('mL3b', 'c11t1', O, 'primitives'), ('mL3b', 'c13t1', O, 'dérivées partielles'),
 ('mL3c', 'c07t3', P, 'étude d\'une fonction'), ('mL3c', 'c15t3', O, 'plan d\'étude'), ('mL3c', 'c16t3', O, 'plan d\'étude en polaires'), ('mL3c', 'c13t4', O, 'extrema'),
 ('mL4a', 'c01t1', P, 'argument d\'un complexe'), ('mL4a', 'c08t1', P, 'arcsin, arccos, arctan'), ('mL4a', 'c16t1', O, 'angle polaire'), ('mL4a', 'c15t3', O, 'courbes trigonométriques'),
 ('mL4b', 'c01t1', P, 'modules et arguments classiques'), ('mL4b', 'c01t4', O, 'racines n-ièmes'), ('mL4b', 'c08t1', P, 'valeurs de arcsin, arccos'), ('mL4b', 'c14t2', O, 'changement de variable polaire'),
 ('mL4c', 'c01t2', P, 'Moivre, Euler, linéarisation'), ('mL4c', 'c11t3', P, 'intégrales trigonométriques'), ('mL4c', 'c17t1', O, 'transformées de sin et cos'),
 ('mL5a', 'c03t1', P, 'espaces vectoriels'), ('mL5a', 'c03t2', P, 'produit vectoriel'), ('mL5a', 'c04t2', O, 'matrice d\'une application'), ('mL5a', 'c15t1', O, 'vecteur tangent'),
 ('mL5b', 'c05t3', O, 'intersection de droites = système'), ('mL5b', 'c07t1', P, 'équation de la tangente'), ('mL5b', 'c13t1', O, 'plan tangent'),
 ('mL5c', 'c03t2', P, 'produit scalaire'), ('mL5c', 'c06t3', P, 'base orthonormée'), ('mL5c', 'c01t1', O, 'module'),
 ('mL6a', 'c01t2', P, 'exponentielle complexe'), ('mL6a', 'c12t1', P, 'y\' + ay = 0'), ('mL6a', 'c12t3', P, 'solutions e^{rt}'), ('mL6a', 'c17t1', P, 'transformée de e^{at}'),
 ('mL6b', 'c09t2', P, 'DL de ln(1+x)'), ('mL6b', 'c11t1', P, 'primitive de 1/x'), ('mL6b', 'c12t1', O, 'résoudre y\'/y = a'), ('mL6b', 'c07t2', O, 'dérivée de ln u'),
 ('mL6c', 'c11t1', P, 'primitives usuelles'), ('mL6c', 'c11t2', P, 'intégration par parties'), ('mL6c', 'c12t1', O, 'primitiver pour résoudre'), ('mL6c', 'c14t1', P, 'intégrales simples imbriquées'), ('mL6c', 'c17t1', O, 'définition par intégrale'),
]


def noeuds_liens(chapitres_m):
    """chapitres_m : chapitres M1.. de index.html (pour les compteurs). Renvoie (nodes, links)."""
    nb_theme = {}
    for c in chapitres_m:
        for k, t in enumerate(c['themes'], 1):
            q = t.get('q') or {}
            nb_theme['%st%d' % (c['n'], k)] = {lv: sum(1 for x in (q.get(lv) or []) if x.get('type') != 'description') for lv in ('n1', 'n2', 'n3')}
    nodes, links = [], []
    for cid, sem, titre, notions in CHAPS:
        tot = {'n1': 0, 'n2': 0, 'n3': 0}; prem = None
        for nid, lab in notions:
            site = CONSTRUIT.get(nid)
            nd = {'id': nid, 'type': 'notion', 'label': lab, 'chap': cid, 'chapLabel': titre, 'sem': sem, 'semLabel': SEMLAB[sem]}
            if site and site in nb_theme:
                nb = nb_theme[site]; nd.update(cours='#c' + site, exos='#c%sn%d' % (site, 3 if nb['n3'] else 2 if nb['n2'] else 1), nb=nb)
                for lv in tot: tot[lv] += nb[lv]
                prem = prem or '#c' + site
            else:
                nd.update(bientot=True, nb={'n1': 0, 'n2': 0, 'n3': 0})
            nodes.append(nd); links.append({'source': cid, 'target': nid, 'type': 'hierarchie'})
        ch = {'id': cid, 'type': 'chapitre', 'label': titre, 'sem': sem, 'semLabel': SEMLAB[sem], 'nb': dict(tot, notions=len(notions))}
        if prem: ch.update(cours=prem, exos=prem)
        else: ch['bientot'] = True
        nodes.append(ch)
    ids = {n['id'] for n in nodes}
    for a, b, typ, why in INTER:
        assert a in ids and b in ids, (a, b)
        links.append({'source': a, 'target': b, 'type': typ, 'why': why, 'preuve': 0, 'fiches': 0})
    return nodes, links
