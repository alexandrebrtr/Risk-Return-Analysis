Architecture
risk_analyzer/
├── app.py                  # Page d'accueil + paramètres globaux
├── config.py               # Constantes (252 jours, taux sans risque par défaut…)
├── requirements.txt
├── pages/
│   ├── 1_Donnees.py
│   ├── 2_Rendements.py
│   ├── 3_Volatilite.py
│   ├── 4_Drawdown.py
│   ├── 5_Sharpe.py
│   └── 6_Synthese.py
├── core/                   # Logique métier, zéro Streamlit
│   ├── data_loader.py
│   ├── preprocessing.py
│   ├── returns.py
│   ├── risk_metrics.py
│   └── portfolio.py
├── ui/                     # Helpers d'affichage
│   ├── state.py
│   └── charts.py
└── tests/
    ├── test_returns.py
    └── test_risk_metrics.py

Les données circulent dans cet ordre : Source (yfinance / CSV) → data_loader → preprocessing → prix propres dans session_state → returns → risk_metrics → pages et graphiques.

requirements.txt : streamlit pandas numpy plotly yfinance pytest openpyxl

Modules de base (core/)

config.py

TRADING_DAYS = 252, CRYPTO_DAYS = 365
DEFAULT_RF = 0.0 : à remplacer par le taux sans risque actuel.
DEFAULT_TICKERS, DEFAULT_START

core/data_loader.py

load_from_yfinance(tickers, start, end) -> pd.DataFrame : utilise auto_adjust=True pour obtenir des prix ajustés. Le DataFrame a les dates en index et une colonne par ticker.
load_from_csv(file) -> pd.DataFrame : lit le fichier, convertit la colonne date en index et vérifie que les valeurs sont numériques.

core/preprocessing.py

clean_prices(prices) -> pd.DataFrame :
trier l'index et supprimer les doublons ;
combler les petits trous avec ffill(limit=3) ;
supprimer les lignes encore vides avec dropna() ;
retirer les prix ≤ 0.
validate_prices(prices) -> list[str] : renvoie une liste d'avertissements (série trop courte, saut de prix de plus de 50 % qui signale un split mal ajusté, trop de valeurs manquantes).

core/returns.py

simple_returns(prices) : prices.pct_change().dropna()
log_returns(prices) : np.log(prices / prices.shift(1)).dropna()
wealth_index(returns, base=100) : base * (1 + returns).cumprod()
annualized_return(returns, periods=252) : moyenne géométrique, (1+r).prod() ** (periods/len(r)) - 1

core/risk_metrics.py

annualized_volatility(returns, periods=252) : returns.std(ddof=1) * np.sqrt(periods)
rolling_volatility(returns, window=21, periods=252) : même calcul sur une fenêtre glissante.
drawdown_series(returns) : wealth index, puis wealth / wealth.cummax() - 1.
max_drawdown(returns) -> dict : renvoie {mdd, peak_date, trough_date, recovery_date, duration_days}. recovery_date vaut None si le plus haut n'a pas encore été retrouvé.
sharpe_ratio(returns, rf_annual, periods=252) :
taux sans risque journalier : rf_d = (1+rf_annual)**(1/periods) - 1 ;
excès de rendement : ex = returns - rf_d ;
Sharpe : ex.mean() / ex.std() * sqrt(periods).
sortino_ratio(...) et calmar_ratio(...) : en option.
summary_table(returns, rf_annual) -> pd.DataFrame : une ligne par actif avec toutes les métriques. La page Synthèse s'appuie dessus.

core/portfolio.py

portfolio_returns(returns, weights, rebalance="daily"|"none") :
daily : returns @ weights ;
none (buy-and-hold) : on pondère les wealth index de chaque actif, on les additionne, puis on applique pct_change().
Couche d'affichage (ui/)

ui/state.py

save_prices(df), get_prices(), get_params() : lecture et écriture dans st.session_state.
require_data() : si aucune donnée n'est chargée, affiche st.warning("Charge d'abord des données") puis appelle st.stop(). Chaque page commence par cet appel.

ui/charts.py : une fonction plotly par type de graphique, qui renvoie une go.Figure :

price_chart_base100(prices)
returns_histogram(returns)
wealth_chart(returns)
rolling_vol_chart(vol)
underwater_chart(dd)
risk_return_scatter(summary)
Ce que tu codes sur chaque page

app.py : Accueil

Un titre et une courte explication des quatre métriques.
Une barre latérale globale : taux sans risque, nombre de jours par an (252 ou 365), type de rendement (simple ou log). Ces paramètres sont stockés dans session_state.

1_Donnees.py : Chargement

Un choix de source avec st.radio : tickers ou fichier CSV.
Pour les tickers : st.text_input, deux st.date_input et un bouton « Charger ».
Pour le CSV : st.file_uploader.
Un chargement mis en cache : une fonction décorée par @st.cache_data qui appelle data_loader puis clean_prices.
L'affichage des avertissements de validate_prices avec st.warning.
Un aperçu (st.dataframe(prices.tail())) et le graphique des prix en base 100.
En option : la saisie des poids du portefeuille avec st.number_input, en vérifiant que leur somme vaut 1.
À la fin : save_prices(prices).

2_Rendements.py

require_data(), puis calcul des rendements selon le paramètre choisi.
Un tableau des derniers rendements, avec une mise en forme en pourcentage.
Un histogramme de la distribution, accompagné de la moyenne, de l'asymétrie (skew) et du kurtosis.
La courbe de croissance cumulée (wealth index).
Les 5 meilleurs et les 5 pires jours (nlargest et nsmallest).

3_Volatilite.py

Une carte st.metric par actif pour la volatilité annualisée.
Un st.slider pour la fenêtre (21, 63 ou 126 jours), puis le graphique de volatilité glissante.
Un graphique en barres pour comparer les actifs.

4_Drawdown.py

Le graphique des drawdowns (aire sous zéro).
Un tableau tiré de max_drawdown : MDD, date du pic, date du creux, durée, date de récupération ou « non récupéré ».
La courbe de valeur avec la période de baisse maximale mise en évidence (add_vrect).

5_Sharpe.py

Le taux sans risque, modifiable sur la page (prérempli avec la valeur globale).
Un tableau avec le Sharpe, le Sortino et le Calmar.
Un nuage de points risque/rendement : volatilité en abscisse, rendement annualisé en ordonnée, la taille du point indiquant le Sharpe.
En option : un Sharpe glissant sur 252 jours.

6_Synthese.py

summary_table affiché avec une mise en forme conditionnelle (vert ou rouge).
Un export avec st.download_button, en CSV et en Excel.
Trois ou quatre phrases générées automatiquement, par exemple : « X a le meilleur Sharpe, Y le pire drawdown ».
Tests (tests/)

Chaque test porte sur un cas dont tu connais le résultat à l'avance :

prix [100, 110, 99] → rendements [0.10, -0.10] ;
prix [100, 120, 90, 130] → MDD = −25 % ;
rendements constants → volatilité = 0 ;
rendements égaux au taux sans risque → Sharpe ≈ 0 ;
deux actifs avec des poids [0.5, 0.5] → rendement du portefeuille égal à la moyenne des deux.
Ordre de développement conseillé
config.py, puis core/returns.py et core/risk_metrics.py avec leurs tests.
data_loader.py et preprocessing.py, testés dans un notebook.
ui/state.py et ui/charts.py.
Les pages 1 à 6 dans l'ordre : chacune ne fait qu'appeler ce qui existe déjà.
portfolio.py et les métriques en option (Sortino, Calmar, Sharpe glissant).
