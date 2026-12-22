/* complements.js : ce qui accompagne le cours sans le remplacer.
   PQ = questions qu'on se pose (par thème), GMPA = à quoi ça sert en GMP (par thème), LEX = lexique [mot, sens, thème]. */
const T_=String.raw;
const PQ={
c01t1:[[T_`Pourquoi l'argument n'est-il pas toujours \(\arctan\frac ba\) ?`,T_`Parce que \(\arctan\) donne toujours un angle entre \(-\frac{\pi}{2}\) et \(\frac{\pi}{2}\), donc à droite de l'axe des ordonnées. Les nombres \(1+i\) et \(-1-i\) ont le même quotient \(\frac ba=1\), mais leurs arguments sont \(\frac{\pi}{4}\) et \(-\frac{3\pi}{4}\). On place le point, puis on lit \(\cos\theta\) et \(\sin\theta\).`],[T_`Que veut dire \(i^2=-1\) sur un dessin ?`,T_`Multiplier par \(i\), c'est tourner d'un quart de tour. Le faire deux fois, c'est tourner d'un demi-tour, donc passer de \(z\) à \(-z\).`]],
c01t2:[[T_`À quoi sert de linéariser ?`,T_`À intégrer. On ne connaît pas directement une primitive de \(\cos^4\theta\), mais on connaît celle de \(\cos(4\theta)\). La linéarisation remplace un produit par une somme.`],[T_`Comment repérer une erreur en dix secondes ?`,T_`On remplace \(\theta\) par \(0\) dans l'énoncé et dans le résultat : les deux valeurs doivent être égales. Un second essai avec \(\theta=\frac{\pi}{2}\) détecte presque toutes les erreurs de signe.`]],
c01t3:[[T_`Pourquoi n'écrit-on pas \(\sqrt{a+ib}\) ?`,T_`Un nombre complexe non nul a deux racines carrées opposées, et aucune des deux n'est « la positive ». Le symbole \(\sqrt{\phantom{x}}\) reste réservé aux réels positifs.`],[T_`D'où vient l'équation \(x^2+y^2=|w|\) ?`,T_`Si \(z^2=w\), alors \(|z|^2=|w|\). Cette équation n'est pas indispensable, mais elle donne \(x^2\) et \(y^2\) par une simple somme et une simple différence. Le signe de \(xy\) dit ensuite comment associer \(x\) et \(y\).`]],
c01t4:[[T_`Pourquoi trouve-t-on \(n\) solutions et pas une infinité ?`,T_`Quand on remplace \(k\) par \(k+n\), l'angle augmente de \(2\pi\) : on retombe sur le même point. Seules les valeurs \(k=0,1,\dots,n-1\) donnent des points différents.`]],
c02t1:[[T_`Quand s'arrête-t-on dans la division euclidienne ?`,T_`Dès que le degré du reste est strictement plus petit que celui du diviseur. S'il est égal, il reste une étape.`],[T_`Pourquoi deux sortes de division ?`,T_`Elles ne regardent pas au même endroit. La division euclidienne garde les plus grandes puissances : elle sert quand \(x\) est grand (partie entière, asymptote). La division suivant les puissances croissantes garde les plus petites : elle sert quand \(x\) est proche de \(0\) (développements limités).`]],
c02t2:[[T_`Pourquoi essayer d'abord \(1\), \(-1\), \(2\), \(-2\) ?`,T_`Quand les coefficients sont entiers, une racine entière divise forcément le terme constant. Avec un terme constant égal à \(6\), par exemple, il suffit d'essayer \(\pm1,\pm2,\pm3,\pm6\).`],[T_`Pourquoi dériver pour trouver l'ordre d'une racine ?`,T_`Chaque dérivation fait perdre un facteur \((x-a)\). Une racine d'ordre \(3\) annule donc \(P\), \(P'\) et \(P''\), mais plus \(P^{(3)}\).`]],
c02t3:[[T_`Un polynôme sans racine réelle peut-il se factoriser dans \(\mathbb R[X]\) ?`,T_`Oui, à partir du degré \(4\). « Pas de racine réelle » veut seulement dire « pas de facteur du premier degré ». Les racines complexes vont par paires conjuguées, et chaque paire redonne un facteur réel du second degré.`]],
c03t1:[[T_`Libre, génératrice : comment ne plus confondre ?`,T_`Libre : aucun vecteur n'est de trop. Génératrice : il n'en manque aucun. Une base a exactement ce qu'il faut : rien de trop, rien qui manque.`],[T_`Pourquoi commencer par vérifier que \(\vec0\in F\) ?`,T_`Un sous-espace vectoriel contient toujours \(\vec0\). Si \(\vec0\) n'est pas dans \(F\), c'est terminé en une ligne : \(F\) n'est pas un sous-espace vectoriel.`]],
c03t2:[[T_`Produit scalaire ou produit vectoriel : que donne chacun ?`,T_`\(\vec u\cdot\vec v\) est un <b>nombre</b> : il mesure si les vecteurs vont dans le même sens. \(\vec u\wedge\vec v\) est un <b>vecteur</b>, perpendiculaire aux deux autres.`],[T_`Comment vérifier un produit vectoriel ?`,T_`On calcule son produit scalaire avec \(\vec u\), puis avec \(\vec v\). Les deux doivent être nuls. C'est rapide et cela détecte presque toutes les erreurs de signe.`]],
c04t1:[[T_`Que signifie concrètement un noyau non nul ?`,T_`Des vecteurs différents ont la même image : si \(\vec k\in\ker f\), alors \(f(\vec u+\vec k)=f(\vec u)\). On perd de l'information, donc on ne peut pas revenir en arrière.`],[T_`Comment retenir le théorème du rang ?`,T_`Dimension écrasée (le noyau) + dimension qui reste (l'image) = dimension de l'espace de <b>départ</b>.`]],
c04t2:[[T_`Pourquoi \(AB\) et \(BA\) sont-ils différents en général ?`,T_`Un produit de matrices enchaîne deux transformations, et l'ordre compte : tourner puis projeter ne donne pas le même résultat que projeter puis tourner.`],[T_`Pourquoi écrit-on les images en colonnes ?`,T_`Multiplier \(M\) par le premier vecteur de la base donne exactement la première colonne de \(M\). Les colonnes sont donc les images des vecteurs de la base.`]],
c04t3:[[T_`Pourquoi ne parle-t-on pas de « diviser » par une matrice ?`,T_`Il faudrait préciser de quel côté : \(A^{-1}B\) et \(BA^{-1}\) sont en général différents. On écrit donc toujours une multiplication par \(A^{-1}\), à gauche ou à droite.`],[T_`Pourquoi une matrice de noyau non nul n'a-t-elle pas d'inverse ?`,T_`S'il existe \(X\neq0\) avec \(AX=0\) et si \(A^{-1}\) existait, on aurait \(X=A^{-1}AX=0\). C'est contradictoire.`]],
c05t1:[[T_`Que mesure un déterminant ?`,T_`Une aire dans le plan, un volume dans l'espace, avec un signe qui donne l'orientation. Déterminant nul : le parallélogramme ou le parallélépipède est plat.`],[T_`Quelle ligne choisir pour développer ?`,T_`Celle qui contient le plus de zéros. S'il n'y en a pas, on en fait apparaître d'abord : c'est presque toujours plus court que de développer tout de suite.`]],
c05t2:[[T_`Pourquoi divise-t-on par le déterminant dans \(A^{-1}\) ?`,T_`Si \(A\) multiplie les aires par \(\det A\), la transformation inverse doit les diviser par \(\det A\). C'est pour cela que \(\det A=0\) interdit l'inverse.`]],
c05t3:[[T_`Peut-il y avoir exactement deux solutions ?`,T_`Jamais. Si deux points sont solutions, toute la droite qui les joint l'est aussi. Un système linéaire a donc zéro, une ou une infinité de solutions.`],[T_`Que voir dans un système de trois équations à trois inconnues ?`,T_`Trois plans de l'espace. Un déterminant non nul veut dire qu'ils se coupent en un seul point.`]],
c06t1:[[T_`Pourquoi est-ce \(X=PX'\), et pas l'inverse ?`,T_`Les colonnes de \(P\) sont les nouveaux vecteurs, écrits dans l'ancienne base. En les combinant avec les nouvelles coordonnées \(X'\), on obtient donc le vecteur dans l'<b>ancienne</b> base.`]],
c06t2:[[T_`D'où vient l'équation \(\det(A-\lambda I_n)=0\) ?`,T_`On cherche \(\vec u\neq\vec0\) avec \(A\vec u=\lambda\vec u\), c'est-à-dire \((A-\lambda I_n)\vec u=\vec0\). Il faut donc un noyau non nul, et cela arrive exactement quand le déterminant est nul.`],[T_`Mon vecteur propre n'est pas celui du corrigé : est-ce faux ?`,T_`Pas forcément. Tout multiple non nul d'un vecteur propre est encore un vecteur propre. On vérifie en calculant \(A\vec u\).`]],
c06t3:[[T_`Pourquoi \(A^n\) devient-il facile après diagonalisation ?`,T_`Dans \(A^2=PDP^{-1}PDP^{-1}\), le \(P^{-1}P\) du milieu disparaît : il reste \(PD^2P^{-1}\). La même simplification marche pour tout \(n\), et \(D^n\) s'obtient en élevant chaque terme de la diagonale à la puissance \(n\).`]],
c07t1:[[T_`Que veut dire « dérivable » quand on zoome ?`,T_`Si on zoome assez près du point, la courbe se confond avec sa tangente. Sur un point anguleux, on a beau zoomer, on voit toujours un angle.`]],
c07t2:[[T_`Pourquoi multiplie-t-on par \(u'\) dans une composée ?`,T_`Si \(u\) varie trois fois plus vite que \(x\), tout ce qui dépend de \(u\) varie aussi trois fois plus vite. Le facteur \(u'\) mesure cette accélération.`]],
c07t3:[[T_`\(f''(a)=0\) suffit-il pour avoir un point d'inflexion ?`,T_`Non : il faut que \(f''\) <b>change de signe</b>. Pour \(f(x)=x^4\), on a \(f''(0)=0\), mais la courbe reste convexe.`],[T_`Que raconte le signe de \(f''\) ?`,T_`Il dit si la pente augmente ou diminue. Si \(f''\gt0\), la pente augmente : la courbe tourne vers le haut.`]],
c08t1:[[T_`Pourquoi limiter \(\arcsin\) à \(\left[-\frac{\pi}{2},\frac{\pi}{2}\right]\) ?`,T_`Une infinité d'angles ont le même sinus. Une fonction doit renvoyer une seule valeur : on choisit donc un intervalle où le sinus prend chaque valeur une seule fois.`],[T_`Sur la calculatrice, je lis \(\sin^{-1}\). Est-ce \(\frac{1}{\sin}\) ?`,T_`Non, c'est \(\arcsin\). L'inverse \(\frac{1}{\sin x}\) n'a rien à voir avec la fonction réciproque.`]],
c08t2:[[T_`Pourquoi \(\arcsin\) n'est-elle pas dérivable en \(1\) ?`,T_`La courbe de \(\arcsin\) est le symétrique de celle du sinus par rapport à la droite \(y=x\). En \(\frac{\pi}{2}\), le sinus a une tangente horizontale. Après symétrie, elle devient verticale : la pente n'est plus un nombre.`]],
c08t3:[[T_`Pourquoi faut-il vérifier les solutions à la fin ?`,T_`Prendre le sinus des deux membres fait perdre de l'information : deux angles différents peuvent avoir le même sinus. On obtient des candidats, et il faut garder ceux qui conviennent vraiment.`]],
c09t1:[[T_`Pourquoi interdit-on de sommer des équivalents ?`,T_`Un équivalent ne garde que le terme le plus fort. Si ces termes s'annulent dans la somme, on a jeté ce qui comptait. En \(+\infty\), \(x^2+x\sim x^2\) et \(-x^2\sim-x^2\), mais la somme vaut \(x\), pas \(0\).`]],
c09t2:[[T_`Que veut dire exactement \(o(x^n)\) ?`,T_`Une quantité qui devient négligeable devant \(x^n\) : divisée par \(x^n\), elle tend vers \(0\) quand \(x\) tend vers \(0\). Ce n'est pas un nombre fixe, donc \(o(x^n)-o(x^n)=o(x^n)\), et pas \(0\).`],[T_`À quel ordre faut-il aller ?`,T_`Jusqu'au premier terme qui ne s'annule pas dans l'expression complète. Si tout disparaît, on recommence avec un ordre de plus.`]],
c09t3:[[T_`Comment un seul terme donne-t-il la position par rapport à la tangente ?`,T_`Près du point, le premier terme non nul après la tangente est beaucoup plus grand que tous les suivants. C'est donc lui qui impose le signe de l'écart.`]],
c10t1:[[T_`Pourquoi sortir d'abord la partie entière ?`,T_`Tous les éléments simples tendent vers \(0\) à l'infini. Si le numérateur a un degré supérieur ou égal à celui du dénominateur, ils ne peuvent pas suffire : il manque un polynôme.`]],
c10t2:[[T_`Pourquoi la méthode du cache marche-t-elle ?`,T_`On multiplie par \((x-a)\), puis on prend \(x=a\). Tous les autres termes gardent un facteur \((x-a)\) et s'annulent : il ne reste que le coefficient cherché.`],[T_`Pourquoi deux termes pour un pôle double ?`,T_`Il faut autant d'inconnues que le degré du dénominateur. Avec un seul terme \(\frac{c}{(x-a)^2}\), on ne pourrait pas obtenir toutes les fractions.`]],
c10t3:[[T_`Pourquoi \(bx+c\) au numérateur, et pas seulement \(c\) ?`,T_`Un facteur du second degré sans racine réelle cache deux pôles complexes conjugués. Quand on additionne leurs deux morceaux, on obtient en général un numérateur du premier degré.`]],
c11t1:[[T_`Pourquoi les bornes changent-elles avec la variable ?`,T_`Les bornes sont des valeurs de la variable. Si on passe de \(x\) à \(t\), il faut des valeurs de \(t\). L'avantage : on n'a plus besoin de revenir à \(x\) à la fin.`],[T_`Comment vérifier une primitive ?`,T_`On la dérive : on doit retrouver la fonction de départ. C'est plus rapide que de refaire le calcul.`]],
c11t2:[[T_`Comment choisir ce que l'on dérive ?`,T_`On dérive ce qui devient plus simple : un polynôme, un logarithme, un \(\arctan\). On intègre ce qui ne se complique pas : une exponentielle, un sinus, un cosinus. Si la nouvelle intégrale est plus compliquée, on échange les rôles.`]],
c11t3:[[T_`Quelle est l'idée des règles de Bioche ?`,T_`On cherche une variable qui a la même symétrie que ce que l'on intègre. Si \(f(x)\,dx\) ne change pas quand on remplace \(x\) par \(-x\), on prend \(t=\cos x\), qui ne change pas non plus.`]],
c12t1:[[T_`D'où vient la constante \(\lambda\) ?`,T_`L'équation dit comment \(y\) varie, mais pas d'où l'on part. La constante \(\lambda\) correspond au point de départ : elle est fixée par la condition initiale.`]],
c12t2:[[T_`Comment savoir tout de suite que la variation de la constante est mal partie ?`,T_`Après remplacement, les termes en \(\lambda(x)\) doivent disparaître : il ne reste que \(\lambda'(x)\). S'il en reste, soit la solution homogène est fausse, soit il y a une erreur de dérivation.`]],
c12t3:[[T_`Pourquoi cherche-t-on des solutions de la forme \(e^{rx}\) ?`,T_`Dériver \(e^{rx}\) revient à multiplier par \(r\). L'équation différentielle devient alors une équation du second degré en \(r\), que l'on sait résoudre.`],[T_`Pourquoi apparaît-il un \(x\) quand la racine est double ?`,T_`Une seule racine ne donne qu'une seule exponentielle, et il faut deux solutions différentes. La seconde est \(x\,e^{rx}\), ce que l'on vérifie en dérivant.`]],
c12t4:[[T_`Pourquoi multiplier par \(x\) dans certains cas ?`,T_`Si la forme essayée est déjà solution de l'équation homogène, elle donne \(0\) à gauche : elle ne pourra jamais donner le second membre. On multiplie alors par \(x\), ou par \(x^2\) si la racine est double. En mécanique, c'est la résonance.`]],
c13t1:[[T_`Pourquoi peut-on « figer » \(y\) pour dériver par rapport à \(x\) ?`,T_`Parce que l'on se déplace seulement dans la direction de \(x\). On coupe la surface par un plan vertical et on mesure la pente de la courbe obtenue.`]],
c13t2:[[T_`Pourquoi la « constante » est-elle une fonction ?`,T_`Dériver par rapport à \(u\) fait disparaître tout ce qui ne dépend que de \(v\). En intégrant, il faut donc remettre une fonction quelconque de \(v\), et pas seulement un nombre.`]],
c13t3:[[T_`D'où vient la condition \(\frac{\partial P}{\partial y}=\frac{\partial Q}{\partial x}\) ?`,T_`Si \(P=\frac{\partial f}{\partial x}\) et \(Q=\frac{\partial f}{\partial y}\), les deux membres sont les dérivées secondes croisées de la même fonction \(f\). Le théorème de Schwarz dit qu'elles sont égales.`]],
c13t4:[[T_`Pourquoi un plan tangent horizontal ne suffit-il pas ?`,T_`Au milieu d'un col de montagne, le sol est horizontal, et pourtant on monte dans une direction et on descend dans l'autre. Il faut les dérivées secondes pour distinguer un sommet, un creux et un col.`]],
c14t1:[[T_`À quoi sert de changer l'ordre d'intégration ?`,T_`Parfois, une seule des deux intégrales se calcule. Par exemple, \(e^{y^2}\) n'a pas de primitive simple en \(y\) : il vaut mieux commencer par intégrer en \(x\).`],[T_`Quel contrôle faire sur les bornes ?`,T_`Les bornes extérieures sont des nombres. Si \(x\) ou \(y\) apparaît encore dans le résultat final, les bornes sont mal placées.`]],
c14t2:[[T_`Quand penser aux coordonnées polaires ?`,T_`Quand le domaine est un disque, une couronne ou un secteur, ou quand l'expression contient \(x^2+y^2\), qui devient simplement \(\rho^2\).`]],
c14t3:[[T_`Pourquoi le volume élémentaire n'est-il pas juste \(d\rho\,d\theta\,dz\) ?`,T_`Un volume est un produit de trois <b>longueurs</b>. Or \(d\theta\) est un angle : la longueur correspondante est l'arc \(\rho\,d\theta\). On obtient \(\rho\,d\rho\,d\theta\,dz\).`]],
c14t4:[[T_`Comment une symétrie évite-t-elle un calcul ?`,T_`Si la pièce est homogène et symétrique par rapport à un axe ou un plan, son centre de gravité est dessus. Une ou deux coordonnées sont alors connues sans aucune intégrale.`]],
c15t1:[[T_`Un point stationnaire est-il un point sans tangente ?`,T_`Non. Le vecteur dérivé est nul, mais la courbe a quand même une tangente, dirigée par la première dérivée non nulle. En cinématique, le mobile s'arrête un instant, et sa trajectoire garde une direction.`]],
c15t2:[[T_`Si \(\frac yx\) a une limite finie \(a\), y a-t-il forcément une asymptote ?`,T_`Non, cela donne seulement une direction. Il faut encore que \(y-ax\) ait une limite finie. Avec \(y=x+\sqrt x\), on a \(\frac yx\to1\), mais \(y-x=\sqrt x\to+\infty\) : pas d'asymptote.`]],
c15t3:[[T_`Pourquoi chercher les symétries avant tout le reste ?`,T_`Chaque symétrie divise le travail par deux : on étudie un intervalle plus court, puis on complète la courbe par réflexion ou par rotation d'un demi-tour.`]],
c16t1:[[T_`Une distance négative, est-ce possible ?`,T_`\(\rho\) n'est pas une distance mais une position sur un axe qui tourne. S'il est négatif, on place le point du côté opposé. La distance à l'origine est \(|\rho|\).`]],
c16t2:[[T_`Pourquoi la tangente à l'origine est-elle si simple ?`,T_`Le vecteur dérivé est \(\rho'\,\vec u_\theta+\rho\,\vec u\,'_\theta\). À l'origine \(\rho=0\) : il ne reste que \(\rho'\,\vec u_\theta\), qui est porté par la droite d'angle \(\theta\).`]],
c16t3:[[T_`Pourquoi étudie-t-on \(\rho\sin(\theta-\theta_0)\) pour une asymptote ?`,T_`C'est la distance, avec un signe, entre le point et la droite d'angle \(\theta_0\) passant par l'origine. Si elle tend vers un nombre \(\ell\), la courbe se rapproche d'une droite parallèle, décalée de \(\ell\).`]],
c17t1:[[T_`Quel est l'intérêt de cette transformée ?`,T_`Elle change une dérivée en multiplication par \(p\). Une équation différentielle devient une équation ordinaire : on la résout, puis on revient au signal.`],[T_`Pourquoi écrit-on toujours \(U(t)\) ?`,T_`Pour rappeler que le signal est nul avant \(t=0\). La transformée ne regarde que les instants \(t\geq0\).`]],
c17t2:[[T_`Retard et amortissement : comment ne pas les confondre ?`,T_`Un décalage d'un côté devient une exponentielle de l'autre. On décale \(t\) : l'exponentielle \(e^{-ap}\) apparaît dans la transformée. On multiplie le signal par \(e^{-at}\) : c'est \(p\) qui est décalé, en \(p+a\).`]],
c17t3:[[T_`Pourquoi décomposer en éléments simples ?`,T_`Le tableau contient les transformées des signaux simples, pas celle d'un produit de facteurs. Comme la transformation est linéaire, on retrouve le signal morceau par morceau.`]],
c17t4:[[T_`Qu'est-ce que Laplace apporte par rapport à la méthode de 1<sup>re</sup> année ?`,T_`Les conditions initiales entrent dès la première ligne : il n'y a plus de constantes à déterminer à la fin. Et un second membre qui change en cours de route s'écrit simplement avec des retards.`]]
};

const GMPA={
c01t1:["Vibrations d'une machine",T_`Une force \(F_0\cos(\omega t)\) agit sur une masse \(m\), avec un ressort \(k\) et un amortisseur \(c\). On cherche la réponse sous la forme \(x=\mathrm{Re}\left(X\,e^{i\omega t}\right)\), et l'équation différentielle se réduit à un quotient de complexes :
\[X=\frac{F_0}{k-m\omega^2+ic\,\omega}\]
Le module \(|X|\) donne l'amplitude des vibrations et l'argument de \(X\) donne le retard sur la force.`],
c02t2:["Démarrer et arrêter un axe de robot sans à-coup",T_`On veut aller de la position \(0\) à la position \(1\) entre \(t=0\) et \(t=1\), avec une vitesse nulle au départ et à l'arrivée. Le polynôme \(P(t)=3t^2-2t^3\) convient :
\[P(t)=t^2(3-2t)\qquad P(t)-1=-(t-1)^2(2t+1)\]
Les deux racines doubles, \(0\) pour \(P\) et \(1\) pour \(P-1\), disent exactement que la vitesse est nulle aux deux bouts.`],
c03t2:["Moment d'une force",T_`En statique, une force \(\vec F\) appliquée en \(A\) a pour moment en \(O\) le vecteur \(\overrightarrow{OA}\wedge\vec F\). Pour une clé de longueur \(L\) et une force perpendiculaire :
\[\begin{pmatrix}L\\0\\0\end{pmatrix}\wedge\begin{pmatrix}0\\F\\0\end{pmatrix}=\begin{pmatrix}0\\0\\LF\end{pmatrix}\]
Le moment est porté par l'axe de la vis. Si la force passe par \(O\), les vecteurs sont colinéaires et le moment est nul : on ne serre rien.`],
c04t2:["Rotations en CAO et en robotique",T_`Quand on fait tourner une pièce d'un angle \(\theta\), le logiciel multiplie les coordonnées de chaque point par
\[R_\theta=\begin{pmatrix}\cos\theta&-\sin\theta\\\sin\theta&\cos\theta\end{pmatrix}\]
Pour un bras de robot, on enchaîne les articulations en multipliant les matrices. Dans l'espace, l'ordre compte : tourner autour de \(x\) puis de \(z\) ne donne pas la même position que l'inverse.`],
c05t3:["Statique : trouver les efforts dans les liaisons",T_`L'équilibre d'un solide donne un système linéaire dont les inconnues sont les efforts. Avec autant d'équations que d'inconnues, tout se lit sur le déterminant :
<ul><li>\(\det A\neq0\) : le montage est isostatique, les efforts ont une seule valeur possible.</li><li>\(\det A=0\) : les appuis sont mal placés. Selon le chargement, l'équilibre est impossible ou les efforts sont indéterminés.</li></ul>`],
c06t3:["Contraintes principales dans une pièce",T_`En résistance des matériaux, l'état de contrainte en un point est une matrice symétrique. Elle se diagonalise donc dans une base orthonormée. Avec des contraintes en MPa :
\[A=\begin{pmatrix}50&30\\30&-30\end{pmatrix}\qquad\det(A-\lambda I_2)=(\lambda-60)(\lambda+40)\]
Les valeurs propres \(60\) et \(-40\) sont les contraintes principales : traction maximale et compression maximale. Les vecteurs propres donnent les directions dans lesquelles il n'y a pas de cisaillement.`],
c07t3:["Fabriquer un réservoir avec le moins de tôle possible",T_`Un cylindre fermé de volume \(V\) fixé, de rayon \(r\), a pour surface \(S(r)=2\pi r^2+\frac{2V}{r}\). On cherche son minimum :
\[S'(r)=4\pi r-\frac{2V}{r^2}=0\iff V=2\pi r^3\]
Comme \(V=\pi r^2h\), on obtient \(h=2r\) : la hauteur doit être égale au diamètre. L'étude de fonction devient un choix de conception.`],
c08t1:["Angle d'une bielle",T_`Dans un système bielle-manivelle, la manivelle a pour longueur \(r\), la bielle \(\ell\), et la manivelle fait un angle \(\theta\). L'angle \(\beta\) de la bielle vérifie \(\ell\sin\beta=r\sin\theta\), donc
\[\beta=\arcsin\left(\frac r\ell\sin\theta\right)\]
Comme \(r\lt\ell\), l'angle \(\beta\) reste toujours entre \(-\frac{\pi}{2}\) et \(\frac{\pi}{2}\) : c'est exactement l'intervalle où \(\arcsin\) donne le bon angle.`],
c09t2:["Mouvement d'un piston",T_`La position exacte d'un piston est \(x=r\cos\theta+\sqrt{\ell^2-r^2\sin^2\theta}\). Quand la bielle est longue devant la manivelle, \(\frac r\ell\) est petit et le DL de \(\sqrt{1+u}\) donne
\[x\approx r\cos\theta+\ell-\frac{r^2}{2\ell}\sin^2\theta\]
Cette formule, sans racine carrée, se dérive facilement : on en tire la vitesse et l'accélération du piston.`],
c10t2:["Les modes d'un système automatique",T_`En automatique, une fonction de transfert est une fraction rationnelle. La décomposer, c'est séparer ses comportements :
\[\frac{1}{(p+1)(p+3)}=\frac12\times\frac{1}{p+1}-\frac12\times\frac{1}{p+3}\]
Chaque pôle correspond à un mode : \(-1\) donne un terme en \(e^{-t}\), \(-3\) un terme en \(e^{-3t}\), qui disparaît plus vite. Le pôle le plus proche de \(0\) commande la lenteur du système.`],
c11t1:["Travail d'un gaz dans un cylindre",T_`Un gaz se détend de \(V_1\) à \(V_2\) à température constante. La loi \(PV=C\) donne le travail fourni au piston :
\[W=\int_{V_1}^{V_2}P\,dV=\int_{V_1}^{V_2}\frac CV\,dV=C\ln\frac{V_2}{V_1}\]
C'est l'aire sous la courbe de pression. Même idée pour l'énergie d'un ressort ou un moment fléchissant : on additionne de petites contributions.`],
c12t3:["Régler une suspension",T_`Une masse \(m\), un ressort \(k\) et un amortisseur \(c\) donnent \(my''+cy'+ky=0\), de discriminant \(\Delta=c^2-4km\).
<ul><li>\(\Delta\lt0\) : la suspension oscille, elle est trop souple.</li><li>\(\Delta=0\) : retour rapide sans oscillation. C'est l'amortissement critique, \(c=2\sqrt{km}\).</li><li>\(\Delta\gt0\) : retour sans oscillation, mais lent.</li></ul>
Réglez vous-même le frottement sur la figure à manipuler.`],
c13t1:["Calcul d'incertitude sur une cote",T_`On mesure le rayon \(r\) et la hauteur \(h\) d'un cylindre pour connaître son volume \(V=\pi r^2h\). La différentielle dit comment les petites erreurs se transmettent :
\[dV=2\pi rh\,dr+\pi r^2\,dh\qquad\text{donc}\qquad\frac{dV}{V}=2\,\frac{dr}{r}+\frac{dh}{h}\]
Une erreur relative sur le rayon compte double : c'est la cote à mesurer avec le plus de soin.`],
c14t4:["Moment d'inertie d'un volant",T_`Pour un disque homogène de rayon \(R\) et de masse \(M\), tournant autour de son axe, la masse surfacique est \(\sigma=\frac{M}{\pi R^2}\) :
\[J=\iint_D\sigma\rho^2\times\rho\,d\rho\,d\theta=2\pi\sigma\,\frac{R^4}{4}=\frac12MR^2\]
La matière éloignée de l'axe compte bien plus : c'est pour cela qu'un volant d'inertie a sa masse sur le bord.`],
c15t1:["Roue qui roule sans glisser",T_`Un point de la bande de roulement d'une roue de rayon \(1\) décrit une cycloïde : \(x=t-\sin t\), \(y=1-\cos t\). Pour \(t=2k\pi\), le point touche le sol et
\[x'(t)=1-\cos t=0\qquad y'(t)=\sin t=0\]
Le point stationnaire a donc un sens mécanique : au contact, la vitesse est nulle. C'est la définition du roulement sans glissement.`],
c16t1:["Dessiner une came",T_`Le profil d'une came se décrit naturellement en polaires : \(\rho(\theta)\) est la position du poussoir quand la came a tourné de \(\theta\). Pour que le poussoir avance à vitesse constante pendant que la came tourne à la vitesse \(\omega\), on choisit
\[\rho=\rho_0+a\,\theta\qquad\text{car}\qquad\frac{d\rho}{dt}=a\,\omega\]
C'est un arc de spirale d'Archimède. Le poussoir est supposé pointu et dirigé vers l'axe de la came.`],
c17t4:["Démarrage d'un moteur",T_`La vitesse \(y(t)\) d'un moteur commandé par un échelon \(U(t)\) suit souvent \(\tau y'+y=K\,U(t)\) avec \(y(0)=0\). Avec Laplace :
\[Y(p)=\frac{K}{p(1+\tau p)}\qquad\text{donc}\qquad y(t)=K\left(1-e^{-t/\tau}\right)U(t)\]
\(K\) est la vitesse finale. La constante de temps \(\tau\) mesure la rapidité : la tangente au départ atteint la valeur \(K\) à l'instant \(t=\tau\).`]
};

const LEX=[
["Affixe",T_`Nombre complexe \(z=a+ib\) associé au point de coordonnées \((a,b)\).`,"c01t1"],
["Amortissement",T_`Règle de Laplace : multiplier le signal par \(e^{-at}\) remplace \(p\) par \(p+a\) dans la transformée.`,"c17t2"],
["Application linéaire",T_`Application qui respecte les sommes et les produits par un réel : \(f(a\vec u+b\vec v)=af(\vec u)+bf(\vec v)\).`,"c04t1"],
["Arccos, arcsin, arctan",T_`Fonctions réciproques : elles renvoient l'angle dont on connaît le cosinus, le sinus ou la tangente, dans un intervalle fixé.`,"c08t1"],
["Argument",T_`Angle \(\theta\) entre l'axe des réels et la direction du point d'affixe \(z\neq0\). Il est défini à \(2\pi\) près.`,"c01t1"],
["Asymptote",T_`Droite dont la courbe se rapproche autant que l'on veut quand on s'éloigne à l'infini.`,"c07t3"],
["Base",T_`Famille à la fois libre et génératrice. Tout vecteur s'écrit d'une seule façon avec elle.`,"c03t1"],
["Bioche (règles de)",T_`Règles qui indiquent le changement de variable à faire pour intégrer une fraction en \(\sin x\) et \(\cos x\).`,"c11t3"],
["Changement de variable",T_`On remplace \(x\) par une fonction d'une autre variable, en transformant aussi \(dx\) et les bornes.`,"c11t1"],
["Col",T_`Point critique où la fonction monte dans une direction et descend dans une autre. Il n'est ni un minimum ni un maximum.`,"c13t4"],
["Colinéaires",T_`Deux vecteurs portés par la même direction : l'un est un multiple de l'autre.`,"c03t1"],
["Comatrice",T_`Matrice des cofacteurs. Sa transposée, divisée par le déterminant, donne la matrice inverse.`,"c05t2"],
["Condition initiale",T_`Valeur imposée au départ, comme \(y(0)=1\). Elle choisit une solution parmi toutes celles de l'équation différentielle.`,"c12t1"],
["Conjugué",T_`Le conjugué de \(z=a+ib\) est \(\overline z=a-ib\) : son symétrique par rapport à l'axe des réels.`,"c01t1"],
["Convexe",T_`Courbe située au-dessus de ses tangentes. C'est le cas quand \(f''\geq0\).`,"c07t3"],
["Coordonnées cylindriques",T_`Repérage d'un point de l'espace par \((\rho,\theta,z)\) : des coordonnées polaires et une hauteur.`,"c14t3"],
["Coordonnées polaires",T_`Repérage d'un point du plan par \(\rho\) et un angle \(\theta\) : \(x=\rho\cos\theta\), \(y=\rho\sin\theta\).`,"c16t1"],
["Cramer (système de)",T_`Système qui a autant d'équations que d'inconnues et un déterminant non nul. Il a une seule solution.`,"c05t3"],
["Dérivée partielle",T_`Dérivée d'une fonction de plusieurs variables par rapport à l'une d'elles, les autres étant fixées.`,"c13t1"],
["Déterminant",T_`Nombre associé à une matrice carrée. Il est non nul exactement quand la matrice est inversible.`,"c05t1"],
["Développement limité (DL)",T_`Approximation d'une fonction par un polynôme près d'un point, avec un reste négligeable noté \(o(x^n)\).`,"c09t2"],
["Diagonalisable",T_`Se dit d'une matrice \(A\) pour laquelle il existe une base de vecteurs propres : \(A=PDP^{-1}\) avec \(D\) diagonale.`,"c06t2"],
["Différentielle",T_`Expression \(df=\frac{\partial f}{\partial x}dx+\frac{\partial f}{\partial y}dy\), qui donne la variation de \(f\) pour de petits déplacements.`,"c13t1"],
["Dimension",T_`Nombre de vecteurs d'une base. Il est le même pour toutes les bases d'un même espace.`,"c03t1"],
["Échelon unité",T_`Signal \(U(t)\) qui vaut \(0\) avant l'instant \(0\) et \(1\) ensuite.`,"c17t1"],
["Élément simple",T_`Morceau de base d'une fraction rationnelle, comme \(\frac{a}{x-1}\) ou \(\frac{bx+c}{x^2+1}\).`,"c10t2"],
["Endomorphisme",T_`Application linéaire d'un espace dans lui-même.`,"c04t1"],
["Équation caractéristique",T_`Équation du second degré associée à une équation différentielle, ou équation \(\det(A-\lambda I_n)=0\) pour une matrice.`,"c12t3"],
["Équation homogène",T_`Équation différentielle dont on a remplacé le second membre par \(0\).`,"c12t1"],
["Équivalents",T_`Deux fonctions dont le quotient tend vers \(1\). On écrit \(f\sim g\).`,"c09t1"],
["Extremum",T_`Minimum ou maximum d'une fonction, local ou global.`,"c13t4"],
["Famille génératrice",T_`Famille dont les combinaisons donnent tous les vecteurs de l'espace.`,"c03t1"],
["Famille libre",T_`Famille où aucun vecteur n'est combinaison des autres. Seule la combinaison aux coefficients tous nuls donne \(\vec0\).`,"c03t1"],
["Famille liée",T_`Famille où au moins un vecteur est combinaison des autres.`,"c03t1"],
["Forme exacte",T_`Forme différentielle \(P\,dx+Q\,dy\) qui est la différentielle d'une fonction \(f\).`,"c13t3"],
["Forme trigonométrique",T_`Écriture \(z=\rho(\cos\theta+i\sin\theta)=\rho e^{i\theta}\), avec le module et un argument.`,"c01t1"],
["Fraction rationnelle",T_`Quotient de deux polynômes.`,"c10t1"],
["Image",T_`Ensemble de tous les vecteurs atteints par une application linéaire. Il est noté \(\mathrm{Im} f\).`,"c04t1"],
["Inflexion (point d')",T_`Point où la courbe traverse sa tangente. La convexité y change de sens.`,"c07t3"],
["Intégration par parties",T_`Formule \(\int u\,v'=[uv]-\int u'\,v\), issue de la dérivée d'un produit.`,"c11t2"],
["Linéariser",T_`Transformer un produit de cosinus et de sinus en une somme, pour pouvoir l'intégrer.`,"c01t2"],
["Matrice de passage",T_`Matrice \(P\) dont les colonnes sont les vecteurs de la nouvelle base écrits dans l'ancienne.`,"c06t1"],
["Matrice inversible",T_`Matrice carrée \(A\) pour laquelle il existe \(A^{-1}\) avec \(AA^{-1}=A^{-1}A=I_n\).`,"c04t3"],
["Matrice symétrique",T_`Matrice égale à sa transposée. Si elle est réelle, elle se diagonalise dans une base orthonormée.`,"c06t3"],
["Module",T_`Distance du point d'affixe \(z\) à l'origine : \(|z|=\sqrt{a^2+b^2}\).`,"c01t1"],
["Noyau",T_`Ensemble des vecteurs envoyés sur \(\vec0\) par une application linéaire. Il est noté \(\ker f\).`,"c04t1"],
["Ordre de multiplicité",T_`Nombre de fois où le facteur \((X-a)\) apparaît dans la factorisation d'un polynôme.`,"c02t2"],
["Orthogonaux",T_`Vecteurs dont le produit scalaire est nul.`,"c03t2"],
["Partie entière",T_`Polynôme obtenu en divisant le numérateur d'une fraction rationnelle par son dénominateur.`,"c10t1"],
["Plan tangent",T_`Plan qui touche une surface en un point et contient les tangentes aux coupes passant par ce point.`,"c13t1"],
["Point critique",T_`Point où toutes les dérivées partielles sont nulles. Les extrema se trouvent parmi ces points.`,"c13t4"],
["Point stationnaire",T_`Point d'une courbe paramétrée où \(x'(t)=y'(t)=0\) : le vecteur dérivé y est nul.`,"c15t1"],
["Pôle",T_`Racine du dénominateur d'une fraction rationnelle irréductible.`,"c10t1"],
["Primitive",T_`Fonction \(F\) dont la dérivée est \(f\). Sur un intervalle, deux primitives diffèrent d'une constante.`,"c11t1"],
["Produit scalaire",T_`Nombre \(\vec u\cdot\vec v=\|\vec u\|\,\|\vec v\|\cos(\vec u,\vec v)\). Il est nul quand les vecteurs sont orthogonaux.`,"c03t2"],
["Produit vectoriel",T_`Vecteur \(\vec u\wedge\vec v\), perpendiculaire à \(\vec u\) et à \(\vec v\). Sa norme est l'aire du parallélogramme qu'ils forment.`,"c03t2"],
["Racine n-ième",T_`Solution de \(z^n=a\). Pour \(a\neq0\), il y en a \(n\), régulièrement réparties sur un cercle.`,"c01t4"],
["Rang",T_`Dimension de l'image d'une application linéaire.`,"c04t1"],
["Rebroussement (point de)",T_`Point stationnaire où la courbe fait demi-tour : elle présente une pointe.`,"c15t1"],
["Retard",T_`Règle de Laplace : décaler un signal de \(a\) multiplie sa transformée par \(e^{-ap}\).`,"c17t2"],
["Schwarz (théorème de)",T_`Pour une fonction assez régulière, l'ordre des dérivations ne compte pas : \(\frac{\partial^2f}{\partial x\partial y}=\frac{\partial^2f}{\partial y\partial x}\).`,"c13t1"],
["Solution particulière",T_`Une solution de l'équation complète. On lui ajoute les solutions de l'équation homogène pour les avoir toutes.`,"c12t4"],
["Sous-espace vectoriel",T_`Partie d'un espace vectoriel qui contient \(\vec0\) et reste stable par somme et par produit par un réel.`,"c03t1"],
["Superposition",T_`Si le second membre est une somme, on additionne les solutions particulières de chaque terme.`,"c12t4"],
["Tangente",T_`Droite dont la courbe est le plus proche près d'un point. Sa pente est le nombre dérivé.`,"c07t1"],
["Théorème du rang",T_`Dimension de l'espace de départ \(=\dim\ker f+\dim\mathrm{Im} f\).`,"c04t1"],
["Trace",T_`Somme des termes de la diagonale d'une matrice carrée. C'est aussi la somme des valeurs propres.`,"c06t2"],
["Transformée de Laplace",T_`Fonction \(F(p)=\int_0^{+\infty}f(t)\,e^{-pt}\,dt\), associée au signal \(f(t)\).`,"c17t1"],
["Transposée",T_`Matrice obtenue en échangeant les lignes et les colonnes.`,"c04t2"],
["Valeur propre",T_`Nombre \(\lambda\) pour lequel il existe \(\vec u\neq\vec0\) avec \(A\vec u=\lambda\vec u\).`,"c06t2"],
["Variation de la constante",T_`Méthode qui remplace la constante \(\lambda\) par une fonction \(\lambda(x)\) pour trouver une solution particulière.`,"c12t2"],
["Vect",T_`\(\mathrm{Vect}(\vec u,\vec v)\) est l'ensemble de toutes les combinaisons \(a\vec u+b\vec v\).`,"c03t1"],
["Vecteur normal",T_`Vecteur non nul perpendiculaire à un plan ou à une droite.`,"c03t2"],
["Vecteur propre",T_`Vecteur non nul dont la direction ne change pas quand on lui applique la matrice.`,"c06t2"]
];

/* ---------- affichage dans les fiches ---------- */
function cpFiche(k){
  let h="";const F=Object.keys(LABO).filter(i=>LABO[i].th===k);
  if(F.length)h+=`<h4>${F.length>1?"Figures":"Figure"} à manipuler</h4>`+F.map(i=>`<div class="lbm" data-labo="${i}"></div>`).join("");
  if(PQ[k])h+=`<h4>Questions qu'on se pose</h4><div class="pqs">${PQ[k].map((q,i)=>`<details class="pq" id="pq${i}"><summary>${q[0]}</summary><div>${q[1]}</div></details>`).join("")}</div>`;
  if(GMPA[k])h+=`<h4>À quoi ça sert en GMP</h4><div class="gmpa" id="gmpa"><b>${GMPA[k][0]}</b><div>${GMPA[k][1]}</div></div>`;
  return h}
const cpMount=r=>r.querySelectorAll("[data-labo]").forEach(m=>lbMount(m,m.dataset.labo));
const cpTh=k=>{const m=/^c(..)t(\d+)$/.exec(k),c=CHAPTERS.find(x=>x.n===m[1]);return{c,t:c.themes[+m[2]-1],j:+m[2]-1,ci:CHAPTERS.indexOf(c)}};

/* ---------- pages ---------- */
function cpLabo(){
  const L=Object.keys(LABO);
  plPage("#labo","Comprendre","Figures à manipuler",`<p class="lede">Des figures à faire bouger pour voir ce que disent les définitions du cours. Rien n'est noté.</p><div class="cgrid">${L.map(i=>{const x=cpTh(LABO[i].th);return`<a class="ccard" href="#${LABO[i].th}" data-go="${i}"><span class="cn">${x.c.n}</span><span class="ct">${LABO[i].ti}</span><span class="cm">${x.c.t}</span></a>`}).join("")}</div>`);
  $("#main").querySelectorAll("[data-go]").forEach(a=>a.onclick=e=>{e.preventDefault();cpGo(a.dataset.go)});typeset($("#main"))}
const cpGo=i=>{const x=cpTh(LABO[i].th);plGo({ci:x.ci,j:x.j,to:{k:"f",s:"lb-"+i}})};
function cpGmp(){
  plPage("#gmp","Comprendre","À quoi ça sert en GMP",`<p class="lede">Une application par chapitre, en mécanique, en conception ou en automatique.</p><div class="fiche">${Object.keys(GMPA).map(k=>{const x=cpTh(k);return`<div class="gmpa"><small>${x.c.n} ${x.c.t}</small><b>${GMPA[k][0]}</b><div>${GMPA[k][1]}</div><p class="from"><a href="#${k}">Voir la fiche : ${x.t.title}</a></p></div>`}).join("")}</div>`);typeset($("#main"))}
function cpLex(v){
  plPage("#lexique","Comprendre","Lexique",`<p class="lede">Les mots du cours en une phrase, avec un lien vers la fiche. La définition complète est celle de l'amphi.</p><p><input type="search" id="lxi" class="lxi" placeholder="Filtrer : rang, pôle, col…" aria-label="Filtrer le lexique" autocomplete="off"></p><dl class="lex">${LEX.map((l,i)=>`<div data-i="${i}"><dt>${l[0]}</dt><dd>${l[1]} <a href="#${l[2]}">${cpTh(l[2]).c.t}</a></dd></div>`).join("")}</dl><p id="lxn" role="status"></p>`);
  const i=$("#lxi"),f=()=>{const w=plNorm(i.value).trim();let n=0;$("#main").querySelectorAll(".lex>div").forEach(d=>{const l=LEX[+d.dataset.i],o=!w||plNorm(l[0]).includes(w)||(w.length>3&&plNorm(plText(l[1])).includes(w));d.hidden=!o;n+=o});$("#lxn").textContent=n?"":"Aucun mot trouvé. Essayez un mot plus court."};
  i.oninput=f;if(v){i.value=v;f()}typeset($("#main"))}
