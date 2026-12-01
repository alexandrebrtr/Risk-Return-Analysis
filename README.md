Roadmap : analyse rendement / risque

Phase 0 : Cadrage

Choisir les actifs : un titre, plusieurs titres, un portefeuille pondéré ou ton portefeuille réel.
Fixer la période (par exemple 3 ou 5 ans), la devise de référence et un indice de comparaison éventuel (MSCI World, S&P 500, CAC 40…).
Choisir le taux sans risque : €STR pour une analyse en euros, T-Bill 3 mois pour une analyse en dollars.

Phase 1 : Données

Récupérer les prix de clôture ajustés des dividendes et des splits. Sans cet ajustement, le rendement et le drawdown sont faussés.
Nettoyer : valeurs manquantes, jours fériés, et alignement des calendriers si les actifs viennent de marchés différents.

Phase 2 : Rendements journaliers

Rendement simple : rₜ = Pₜ / Pₜ₋₁ − 1. C'est celui qu'on agrège dans un portefeuille.
Log-rendement : ln(Pₜ / Pₜ₋₁). Il s'additionne dans le temps et sert aux modèles statistiques.
Pour un portefeuille : r_p = Σ wᵢ·rᵢ. Il faut préciser l'hypothèse de rééquilibrage (quotidien ou buy-and-hold).

Phase 3 : Volatilité annualisée

σ_ann = écart-type(rₜ) × √252, avec ddof = 1. Pour la crypto, qui cote tous les jours, on utilise √365.
En complément : une volatilité glissante sur 21 et 63 jours pour repérer les changements de régime.

Phase 4 : Max drawdown

On part de la courbe de valeur Wₜ = Π(1 + rₜ) et de son plus haut atteint jusqu'ici, Pic = max cumulé de W.
Drawdown : DDₜ = Wₜ / Pic − 1. Le max drawdown (MDD) est la valeur la plus basse de DDₜ.
À relever aussi : les dates du pic et du creux, la durée de la baisse et le temps de récupération.

Phase 5 : Ratio de Sharpe

Sharpe = moyenne(rₜ − r_f,jour) / écart-type(rₜ − r_f,jour) × √252.
En option : le Sortino, qui ne compte que la volatilité à la baisse, et le Calmar (rendement annualisé / |MDD|).

Phase 6 : Vérification

Recouper les métriques d'un indice connu avec une source publique.
Contrôler les cas limites : série courte, prix constants, trous dans les données.

Phase 7 : Livrable

Un tableau de bord avec :
le tableau des métriques par actif ;
la courbe de valeur ;
le graphique des drawdowns ;
la volatilité glissante ;
la distribution des rendements.

Pièges à éviter :

confondre la moyenne arithmétique et la moyenne géométrique quand on annualise ;
utiliser des prix non ajustés ;
mélanger des devises sans les convertir ;
calculer un Sharpe sur une période trop courte (moins d'un an), ce qui le rend peu fiable.
