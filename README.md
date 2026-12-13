# NBA Game Outcome Prediction and Point Spread Analysis

**CS506 Final Project**

**Author:** Shichen Ma

**Presentation Video:** https://youtu.be/VvSEQ8iWbO0

## 1. Build and Run Instructions

### 1.1 Environment and Dependencies

This project was developed using Python 3.13.5. All required Python libraries and their versions are listed in `requirements.txt`.

The main libraries used in this project include:

- pandas and NumPy for data processing
- nba_api for NBA data collection
- scikit-learn for machine learning
- Matplotlib and Seaborn for data visualization
- Jupyter Notebook for development and experiments
- pytest for automated testing

### 1.2 How to Run the Project

First, clone the GitHub repository:

```bash
git clone https://github.com/ShichenMa123/NBA-game-outcome-prediction.git
cd NBA-game-outcome-prediction
```

With Python and GNU Make installed, run:

```bash
make
```

The Makefile is designed to install dependencies, process the raw datasets, train the machine learning models, and generate experimental results.

Each step can also be executed separately:

```bash
make install
make process
make train
make test
```

For users who do not have GNU Make installed, the project can also be run manually.

First, install the required dependencies:

```bash
python -m pip install -r requirements.txt
```

Then open and execute the following notebooks in order:

1. `data_processing.ipynb`
2. `Model.ipynb`

The raw datasets are already included in the repository, so users do not need to download the NBA data again before running the experiments.

### 1.3 Repository Organization

| File or Directory | Description |
|---|---|
| `data_collection.py` | NBA data collection |
| `data_processing.ipynb` | Data cleaning and feature engineering |
| `Model.ipynb` | Model training, evaluation, and visualization |
| `nba_*_raw.xlsx` | Raw NBA data from seven seasons |
| `processed_data_7seasons.csv` | Processed dataset with original features |
| `processed_data_enhanced.csv` | Processed dataset with enhanced features |
| `results/` | Experimental results and predictions |
| `results/figures/` | Visualizations for the final report |
| `tests/` | Automated tests |
| `.github/workflows/` | GitHub Actions workflow |
| `requirements.txt` | Required Python dependencies |
| `Makefile` | Automated build and run instructions |
| `README.md` | Final project report |

### 1.4 Reproducibility and Automated Testing

To improve reproducibility, the raw datasets, processed datasets, model training code, dependency versions, and experimental results are included in the repository.

A fixed random seed of 42 is used for models involving randomness.

Three automated tests are implemented to check:

- Data quality and missing values
- Chronological training and testing split
- Correctness of prediction targets

All three tests passed successfully in the local development environment.

GitHub Actions is also configured to automatically run these tests when changes are pushed to the repository. The latest testing workflow completed successfully.

---

## 2. Project Description

The goal of this project is to build a machine learning system that predicts NBA game outcomes using historical team performance data.

NBA teams can change significantly throughout a season because of roster changes, injuries, schedule conditions, and changes in team performance. Because of this, using only season-long averages may not accurately represent a team's current strength.

This project first investigates recent team performance by creating features based on statistics from each team's previous 5 and 10 games. Additional features, including Elo ratings, strength of schedule, season performance, and rest days, are then introduced to improve prediction performance.

Historical NBA game data from seven seasons, from 2019-2020 to 2025-2026, is used in this project.

The project focuses on two main prediction tasks.

### 2.1 Task 1: NBA Game Outcome Prediction

The first task is a binary classification problem that predicts whether the home team will win an NBA game.

Three machine learning models are compared:

- Logistic Regression
- K-Nearest Neighbors (KNN)
- Random Forest

The models are evaluated using accuracy, precision, recall, F1-score, and ROC-AUC.

### 2.2 Task 2: Game Margin and Point Spread Prediction

The second task is a regression problem that predicts the final point differential between the home and away teams.

Four regression models are compared:

- Linear Regression
- K-Nearest Neighbors Regression
- Random Forest Regression
- Quantile Regression

The predicted point differential is then used to generate an independent point spread for each game.

The objective is to investigate whether the generated point spreads can produce favorite and underdog cover rates close to 50%.

Unlike the original project proposal, the final project focuses on generating independent point spreads rather than using historical sportsbook lines as model inputs.

### 2.3 Project Goals

The main goals of this project are:

1. Build a game-level dataset using only information available before each game.
2. Compare multiple machine learning models for NBA game outcome prediction.
3. Compare statistics from the previous 5 and 10 games.
4. Investigate whether enhanced features improve prediction performance.
5. Compare different model training strategies.
6. Predict the final point differential between two teams.
7. Generate independent point spreads with balanced favorite and underdog cover rates.

---

## 3. Data Collection

### 3.1 Data Source

NBA game data was collected through the NBA Stats API using the Python `nba_api` package.

**Data Sources:**

- [NBA Official Statistics](https://www.nba.com/stats)
- [NBA API GitHub Repository](https://github.com/swar/nba_api)

The NBA Stats API was selected because it provides detailed historical team-level statistics across multiple NBA seasons.

The available statistics include:

- Game dates
- Game IDs
- Team IDs
- Home and away matchups
- Win and loss results
- Points scored
- Rebounds
- Assists
- Field goal percentages
- Three-point percentages
- Turnovers
- Point differentials

These statistics provide useful information about team performance and are appropriate for both classification and regression tasks.

### 3.2 Data Collection Process

The data collection process uses Python to retrieve historical regular-season team game statistics through the NBA API.

The collected data is saved into separate Excel files for each NBA season.

The raw datasets are stored locally in the repository to avoid repeatedly requesting the same data from the NBA API and to improve reproducibility.

### 3.3 Dataset Overview

The project uses seven NBA seasons.

| NBA Season | Original Games | Processed Games | Purpose |
|---|---:|---:|---|
| 2019-2020 | 1,059 | 906 | Training |
| 2020-2021 | 1,080 | 924 | Training |
| 2021-2022 | 1,230 | 1,073 | Training |
| 2022-2023 | 1,230 | 1,073 | Training |
| 2023-2024 | 1,230 | 1,074 | Training |
| 2024-2025 | 1,230 | 1,071 | Testing |
| 2025-2026 | 1,230 | 1,071 | Testing |
| **Total** | **8,289** | **7,192** | |

The original dataset contains **16,578 team-level records**, representing **8,289 NBA games**.

Each NBA game contains two team-level records, one for each participating team.

After data cleaning and feature engineering, the final dataset contains **7,192 game-level observations**.

---

## 4. Data Cleaning and Preprocessing

All data cleaning and preprocessing steps are implemented in `data_processing.ipynb`.

### 4.1 Combining Multiple Seasons

The seven raw datasets are loaded and combined into a single dataset.

A season identifier is added to each record to preserve season information.

Game dates are converted into datetime format, and the records are sorted chronologically.

### 4.2 Duplicate Detection

Duplicate records are checked using the game ID and team ID.

No duplicate game-team records were found in the original dataset.

Each game was also checked to ensure that it contained exactly two team-level records.

### 4.3 Handling Missing Values

The original dataset contains one missing value in the free throw percentage column.

Since free throw percentage is not used as an input feature, this missing value does not affect the prediction tasks.

Additional missing values are generated when calculating rolling statistics at the beginning of each season because teams do not have enough previous games.

Games without sufficient historical information for both the Last5 and Last10 feature sets are removed.

This allows different feature sets to be evaluated using the same games.

### 4.4 Home and Away Team Identification

Home and away teams are identified using the `MATCHUP` column.

- Records containing `vs.` represent home teams.
- Records containing `@` represent away teams.

Ten games were found to have inconsistent home and away designations.

These games were excluded from the final prediction dataset but retained when calculating historical team performance.

### 4.5 Game-Level Dataset Construction

The original data contains one record for each team in each game.

The home and away team records are separated and merged using the game ID and season.

After merging, each row represents one NBA game and contains historical features for both participating teams.

Two prediction targets are created:

| Target | Description |
|---|---|
| `HOME_WIN` | 1 if the home team wins, otherwise 0 |
| `ACTUAL_MARGIN` | Home team points minus away team points |

### 4.6 Preventing Data Leakage

Preventing data leakage is an important part of this project.

All rolling statistics are calculated using previous games only.

The `shift(1)` operation is applied before calculating rolling averages and cumulative season statistics.

This ensures that statistics from the current game are not included in its own prediction features.

Elo ratings are also recorded before being updated using the current game result.

Additionally, the training and testing datasets are separated chronologically instead of using a random split.

### 4.7 Final Dataset

| Dataset | Number of Games | Number of Columns |
|---|---:|---:|
| Original Dataset | 7,192 | 44 |
| Enhanced Dataset | 7,192 | 58 |

Both datasets contain the same games and prediction targets.

The final processed datasets contain no missing values or duplicate games.

---

## 5. Feature Engineering

Feature engineering is one of the most important parts of this project.

Two main types of features are investigated: original rolling features and enhanced features.

### 5.1 Original Rolling Features

The original features are calculated using statistics from each team's previous 5 or 10 games.

Eight statistics are selected for each team.

| Feature | Description |
|---|---|
| PTS | Average points scored |
| REB | Average rebounds |
| AST | Average assists |
| FG_PCT | Average field goal percentage |
| FG3_PCT | Average three-point percentage |
| TOV | Average turnovers |
| PLUS_MINUS | Average point differential |
| WIN | Recent winning percentage |

These statistics are calculated separately for the home and away teams.

Therefore, each original feature set contains 16 input features.

The Last5 feature set focuses on short-term team performance, while the Last10 feature set provides a more stable representation of recent performance.

### 5.2 Enhanced Features

Recent team performance alone may not fully represent a team's actual strength.

For example, a team may have a high recent winning percentage because it played against relatively weak opponents.

To improve prediction performance, seven additional features are introduced for each team.

| Feature | Description |
|---|---|
| ELO | Historical team strength rating |
| SOS_LAST10 | Average opponent Elo rating over the previous 10 games |
| SEASON_WIN_RATE | Season winning percentage before the current game |
| SEASON_POINT_MARGIN | Average season point differential before the current game |
| REST_DAYS | Number of rest days before the game |
| BACK_TO_BACK | Whether the team played on the previous day |
| VENUE_WIN_RATE | Historical home or away winning percentage |

These features provide additional information about team strength, opponent quality, season performance, and schedule conditions.

### 5.3 Elo Rating

Elo rating is used to estimate the relative strength of NBA teams.

Each team starts with an initial Elo rating of 1500.

After each game, the ratings of both teams are updated based on the expected winning probability and actual game result.

The expected winning probability is calculated as:

$$
P_A = \frac{1}{1 + 10^{(R_B-R_A-H)/400}}
$$

Where:

- $R_A$ is the Elo rating of Team A.
- $R_B$ is the Elo rating of Team B.
- $H$ represents the home-court adjustment.

The Elo rating is updated using:

$$
R_A^{new} = R_A + K(S_A-P_A)
$$

The following parameters are used:

| Parameter | Value |
|---|---:|
| Initial Elo Rating | 1500 |
| K-Factor | 20 |
| Home-Court Advantage | 100 |
| Between-Season Regression | 25% |

At the beginning of each new season, team ratings are partially moved toward 1500 to account for possible changes in team strength.

Only pregame Elo ratings are used as prediction features.

### 5.4 Strength of Schedule

Strength of schedule is calculated using the average pregame Elo ratings of a team's previous 10 opponents.

This feature helps distinguish teams that achieved similar recent results against opponents of different difficulty levels.

### 5.5 Season Performance

Season winning percentage and average point differential are calculated using all completed games within the current season.

These features provide information about long-term season performance in addition to recent rolling statistics.

### 5.6 Rest Days and Home-Away Performance

Rest days and back-to-back indicators are included because schedule conditions may affect team performance.

Rest days are capped at seven days to reduce the influence of unusually long breaks.

Home and away winning percentages are also calculated separately to represent differences in team performance depending on the game location.

When no previous game at the corresponding venue is available, the venue winning percentage is initialized to 0.5.

### 5.7 Feature Set Summary

Four feature configurations are evaluated.

| Feature Set | Number of Features |
|---|---:|
| Original Last5 | 16 |
| Original Last10 | 16 |
| Enhanced Last5 | 30 |
| Enhanced Last10 | 30 |

All feature configurations use the same training and testing observations.

This allows a direct comparison of the effect of different historical windows and enhanced features.

---

## 6. Model Training and Evaluation

All model training and evaluation procedures are implemented in `Model.ipynb`.

### 6.1 Training and Testing Split

Instead of using a random train-test split, this project uses a chronological split.

| Dataset | Seasons | Number of Games |
|---|---|---:|
| Training | 2019-2020 to 2023-2024 | 5,050 |
| Testing Set 1 | 2024-2025 | 1,071 |
| Testing Set 2 | 2025-2026 | 1,071 |
| **Total** | | **7,192** |

The first five seasons are used for model training and hyperparameter tuning.

The final two seasons are evaluated separately to investigate whether the models generalize across different NBA seasons.

For each test game, historical features may include earlier completed games from the same season. However, the fixed-training models are not retrained using these games.

### 6.2 Time-Based Cross-Validation

Hyperparameter tuning is performed using expanding-season cross-validation within the five training seasons.

| Fold | Training Seasons | Validation Season |
|---|---|---|
| 1 | 2019-2020 | 2020-2021 |
| 2 | 2019-2020 to 2020-2021 | 2021-2022 |
| 3 | 2019-2020 to 2021-2022 | 2022-2023 |
| 4 | 2019-2020 to 2022-2023 | 2023-2024 |

GridSearchCV is used to compare different hyperparameter configurations.

Classification models are evaluated using validation accuracy, while regression models are evaluated using validation mean absolute error.

This evaluation strategy preserves the chronological order of NBA games.

### 6.3 Classification Models

#### Logistic Regression

Logistic Regression is selected because it is a simple and interpretable classification model.

It estimates the probability of the home team winning based on historical team performance features.

#### K-Nearest Neighbors

KNN predicts game outcomes based on similar historical games.

This model is included to investigate whether games with similar statistical characteristics tend to have similar outcomes.

#### Random Forest

Random Forest combines multiple decision trees to capture nonlinear relationships and interactions between different features.

It is included to investigate whether a more complex model can improve NBA game outcome prediction.

StandardScaler is used for Logistic Regression and KNN because these models are sensitive to feature scales.

### 6.4 Regression Models

#### Linear Regression

Linear Regression estimates the relationship between historical team statistics and the final game margin.

It provides a simple and interpretable approach to point differential prediction.

#### K-Nearest Neighbors Regression

KNN Regression predicts the game margin using the outcomes of similar historical games.

#### Random Forest Regression

Random Forest Regression captures nonlinear relationships between team performance features and final game margins.

#### Quantile Regression

Quantile Regression with a quantile of 0.5 is used to estimate the conditional median of the game margin.

This model is particularly relevant to point spread prediction because the conditional median is intended to divide the outcome distribution into two approximately equal parts.

### 6.5 Evaluation Metrics

The classification models are evaluated using:

- Accuracy
- Precision
- Recall
- F1-score
- ROC-AUC

The regression models are evaluated using:

- Mean Absolute Error (MAE)
- Root Mean Squared Error (RMSE)
- R-squared (R²)

MAE is selected as the primary regression evaluation metric because it directly measures the average prediction error in points.

$$
MAE = \frac{1}{n}\sum_{i=1}^{n}|y_i-\hat{y}_i|
$$

Lower MAE and RMSE values indicate better prediction performance.

### 6.6 Baseline Models

For classification, the baseline always predicts that the home team will win.

For regression, the mean and median game margins calculated from the training dataset are used as constant predictions.

| Baseline | 2024-2025 | 2025-2026 |
|---|---:|---:|
| Home Win Accuracy | 54.25% | 54.90% |
| Mean Margin MAE | 12.7823 | 13.2260 |
| Median Margin MAE | 12.7750 | 13.2204 |

These baselines provide reference points for evaluating whether machine learning models improve prediction performance.

---

## 7. Task 1: Game Outcome Prediction Results

### 7.1 Original Feature Results

The following table compares classification models using the original rolling features.

| Model | Features | 2024-2025 Accuracy | 2025-2026 Accuracy |
|---|---|---:|---:|
| Home Win Baseline | None | 54.25% | 54.90% |
| Logistic Regression | Last5 | 63.03% | 63.31% |
| Logistic Regression | Last10 | 65.08% | 64.52% |
| KNN | Last5 | 62.18% | 59.57% |
| KNN | Last10 | 62.84% | 62.65% |
| Random Forest | Last5 | 62.46% | 63.59% |
| Random Forest | Last10 | 62.18% | 64.43% |

All three classification models outperform the home-win baseline in both testing seasons.

The results also suggest that using statistics from the previous 10 games generally provides better prediction performance than using the previous 5 games.

However, the improvement is not consistent across every model and season.

### 7.2 Enhanced Feature Results

After introducing Elo ratings, strength of schedule, season performance, rest days, and home-away performance, the classification models are evaluated again.

| Model | Features | 2024-2025 Accuracy | 2025-2026 Accuracy |
|---|---|---:|---:|
| Logistic Regression | Enhanced Last5 | 67.23% | 68.44% |
| Logistic Regression | Enhanced Last10 | 66.76% | 68.72% |
| KNN | Enhanced Last5 | 66.57% | 67.23% |
| KNN | Enhanced Last10 | 65.27% | 67.13% |
| Random Forest | Enhanced Last5 | 65.36% | 66.95% |
| Random Forest | Enhanced Last10 | 64.89% | 68.07% |

The enhanced features improve the average testing accuracy of all three classification models.

Logistic Regression with Enhanced Last5 achieves the highest observed average testing accuracy.

### 7.3 Best Classification Model

**Selected Model: Logistic Regression - Enhanced Last5**

| Metric | 2024-2025 | 2025-2026 |
|---|---:|---:|
| Accuracy | 67.23% | 68.44% |
| Precision | 67.37% | 69.00% |
| Recall | 76.76% | 77.21% |
| F1-score | 0.7176 | 0.7287 |
| ROC-AUC | 0.7270 | 0.7354 |

The average testing accuracy is approximately **67.83%**, compared with approximately **54.58%** for the home-win baseline.

This represents an improvement of approximately **13.26 percentage points**.

![Best Classification Model](results/figures/best_classification.png)

*Figure 1. Comparison between Logistic Regression with Enhanced Last5 features and the home-win baseline across two testing seasons.*

The figure shows that the selected Logistic Regression model consistently outperforms the baseline in both testing seasons.

The results suggest that combining recent team performance with additional information about team strength and schedule conditions improves NBA game outcome prediction.

### 7.4 Feature Ablation Study

An ablation study is performed using Logistic Regression with Enhanced Last10 features to investigate the contribution of different feature groups.

Each experiment removes one group of enhanced features and evaluates the model using training-season cross-validation.

| Feature Configuration | CV Accuracy |
|---|---:|
| Full Enhanced Features | 64.16% |
| Without Strength of Schedule | 64.22% |
| Without Schedule Features | 64.13% |
| Without Venue Features | 64.12% |
| Without Elo | 64.07% |
| Without Season Performance | 64.00% |
| Original Features Only | 62.31% |

The full enhanced feature set improves cross-validation accuracy by approximately 1.85 percentage points compared with the original features.

Removing individual feature groups generally produces relatively small changes in accuracy.

Removing strength of schedule slightly improves validation accuracy, suggesting that not every additional feature provides a consistent individual benefit.

Overall, the results suggest that the combination of enhanced features is more useful than relying on recent rolling statistics alone.

### 7.5 Comparison of Training Strategies

NBA team performance changes over time. Therefore, three different training strategies are investigated using Logistic Regression with the original Last10 features.

#### Fixed Training

The model is trained using the first five NBA seasons and remains unchanged during testing.

#### Expanding Window

The model is retrained every 14 days using all available historical games before the prediction period.

#### Rolling Window

The model is retrained every 14 days using games from the previous 365 days.

| Training Strategy | Average Accuracy | F1-score | ROC-AUC |
|---|---:|---:|---:|
| Fixed Training | 64.80% | 0.7071 | 0.7073 |
| Expanding Window | 65.64% | 0.7079 | 0.7093 |
| Rolling Window | 65.27% | 0.6941 | 0.7034 |

The expanding-window strategy achieves the highest average accuracy among these three experiments.

However, the improvement over fixed training is relatively small.

An additional experiment using Enhanced Last10 features produces an average accuracy of approximately 67.69% with expanding-window training, compared with 67.74% using fixed training.

These results suggest that feature engineering provides a larger improvement than frequently retraining the model in the evaluated experiments.

---

## 8. Task 2: Game Margin Prediction Results

### 8.1 Regression Model Comparison

Four regression models are evaluated using the original and enhanced feature sets.

The following table presents the average testing MAE across both testing seasons.

| Model | Original Last5 | Original Last10 | Enhanced Last5 | Enhanced Last10 |
|---|---:|---:|---:|---:|
| Linear Regression | 11.99 | 11.65 | 11.33 | 11.32 |
| KNN Regression | 12.29 | 12.01 | 11.59 | 11.57 |
| Random Forest Regression | 12.12 | 11.85 | 11.45 | 11.42 |
| Quantile Regression | 12.02 | 11.68 | 11.40 | 11.37 |

All four regression models achieve lower average testing MAE after introducing enhanced features.

Linear Regression with Enhanced Last10 achieves the lowest observed average testing MAE.

Quantile Regression with Enhanced Last5 achieves the lowest training-season cross-validation MAE of 10.9501.

Although more complex models can capture nonlinear relationships, Linear Regression remains competitive when meaningful historical features are provided.

### 8.2 Best Regression Model

**Selected Model: Linear Regression - Enhanced Last10**

| Metric | 2024-2025 | 2025-2026 |
|---|---:|---:|
| MAE | 11.0941 | 11.5513 |
| RMSE | 14.2154 | 14.7436 |
| R² | 0.2200 | 0.2071 |

The average testing MAE is approximately **11.32 points**.

Compared with the median baseline MAE of approximately 13.00 points, the selected model reduces the average prediction error by approximately **12.9%**.

![Best Regression Model](results/figures/best_regression.png)

*Figure 2. Comparison between Linear Regression with Enhanced Last10 features and the median game margin baseline.*

The figure shows that Linear Regression achieves lower prediction errors than the baseline in both testing seasons.

Although the model cannot predict the exact final score difference, it provides a more informative estimate than a constant historical margin.

---

## 9. Point Spread Analysis

### 9.1 Independent Point Spread Generation

The predicted game margin is used to generate an independent point spread for each NBA game.

The actual game margin is defined as:

$$
Actual\ Margin = Home\ Points - Away\ Points
$$

The predicted home-team spread is defined as:

$$
Home\ Spread = -Predicted\ Margin
$$

For example, if the model predicts that the home team will win by six points, the generated home spread is -6 and the away spread is +6.

The objective is to generate a point spread where neither the favorite nor the underdog has a large systematic advantage.

### 9.2 Cover Rate Evaluation

The favorite is the team predicted to win the game, while the underdog is the team predicted to lose.

A team covers the spread when its actual performance exceeds the requirement defined by the predicted spread.

The following metrics are calculated:

- Home Cover Rate
- Away Cover Rate
- Favorite Cover Rate
- Underdog Cover Rate
- Cover Imbalance

The cover imbalance is calculated as:

$$
Cover\ Imbalance = |Favorite\ Cover\ Rate - 0.5|
$$

A smaller cover imbalance indicates a more balanced aggregate point spread.

The ideal aggregate favorite and underdog cover rates are both 50%.

### 9.3 Point Spread Model Comparison

The following table presents the average favorite cover rate across both testing seasons.

| Model | Original Last5 | Original Last10 | Enhanced Last5 | Enhanced Last10 |
|---|---:|---:|---:|---:|
| Linear Regression | 53.41% | 52.19% | 50.93% | 50.79% |
| KNN Regression | 53.64% | 54.39% | 54.76% | 53.78% |
| Random Forest Regression | 53.27% | 52.33% | 53.69% | 53.03% |
| Quantile Regression | 54.11% | 52.71% | 53.59% | 52.89% |

Linear Regression with Enhanced Last10 produces the favorite cover rate closest to 50% among the evaluated configurations.

This model is therefore selected for the final point spread analysis.

### 9.4 Final Point Spread Results

**Selected Model: Linear Regression - Enhanced Last10**

| Season | Number of Games | Favorite Cover Rate | Underdog Cover Rate |
|---|---:|---:|---:|
| 2024-2025 | 1,071 | 50.61% | 49.39% |
| 2025-2026 | 1,071 | 50.98% | 49.02% |
| **Overall** | **2,142** | **50.79%** | **49.21%** |

![Point Spread Calibration](results/figures/best_spread.png)

*Figure 3. Favorite and underdog cover rates generated by Linear Regression with Enhanced Last10 features.*

The generated point spreads produce an overall favorite cover rate of **50.79%** and an underdog cover rate of **49.21%**.

The favorite cover rate differs from the ideal 50% by approximately **0.79 percentage points**.

The results show that the generated point spreads achieve relatively balanced aggregate cover rates across both testing seasons.

### 9.5 Calibration by Spread Magnitude

To further investigate point spread calibration, games are divided into different groups based on the absolute predicted spread magnitude.

| Spread Magnitude | Games | Favorite Cover Rate | Underdog Cover Rate |
|---|---:|---:|---:|
| 0-3 Points | 640 | 52.81% | 47.19% |
| 3-6 Points | 534 | 51.50% | 48.50% |
| 6-9 Points | 417 | 48.68% | 51.32% |
| 9-12 Points | 282 | 48.58% | 51.42% |
| 12+ Points | 269 | 50.19% | 49.81% |

The favorite and underdog cover rates remain relatively close to 50% across all five groups.

The largest observed deviation from 50% is approximately 2.81 percentage points.

This suggests that the overall balance is not limited to a single range of predicted spreads.

However, balanced aggregate cover rates do not guarantee that every individual game has an exact 50% cover probability.

---

## 10. Experimental Results and Visualizations

All experimental results are exported to the `results/` directory.

The exported results include:

- Baseline model results
- Original classification results
- Enhanced classification results
- Training strategy comparisons
- Regression model results
- Feature comparison results
- Point spread cover rates
- Point spread calibration results
- Game-level predictions

The three main visualizations presented in this report are:

1. Best classification model compared with the home-win baseline.
2. Best regression model compared with the median game margin baseline.
3. Favorite and underdog cover rates generated by the selected point spread model.

These visualizations are saved in the `results/figures/` directory.

Additional experimental visualizations and detailed model evaluation results are available in `Model.ipynb`.

---

## 11. Limitations and Future Work

### 11.1 Player-Level Information

The current models primarily use team-level statistics.

Individual player injuries, starting lineups, player availability, and trades are not directly included.

These factors can significantly influence NBA game outcomes, especially when important players are unavailable.

Future work could include player-level statistics and injury information.

### 11.2 Changes in Team Strength

NBA teams change throughout a season because of roster changes, coaching changes, and player development.

Although Elo ratings, rolling statistics, and dynamic training strategies help address this problem, historical team statistics may not fully represent current team strength.

### 11.3 Early-Season Predictions

The rolling feature calculation requires sufficient historical games within each season.

As a result, games near the beginning of each season are excluded from the final dataset.

Future work could investigate how previous-season statistics and player-level information can be used to improve early-season predictions.

### 11.4 Uncertainty in NBA Games

Even the best observed regression model has an average absolute prediction error of approximately 11.32 points.

NBA games contain substantial uncertainty, and unexpected team performances can result in large prediction errors.

Future work could investigate probabilistic prediction models and prediction intervals instead of predicting only a single game margin.

### 11.5 Point Spread Limitations

Although the generated point spreads achieve favorite and underdog cover rates close to 50%, this does not guarantee that every individual point spread is perfectly calibrated.

Different matchup conditions may still contain systematic prediction errors.

Additionally, this project does not directly compare the generated point spreads against actual sportsbook closing lines.

Therefore, the results should not be interpreted as evidence that the models outperform sportsbooks or generate profitable betting strategies.

### 11.6 Evaluation Limitations

Model hyperparameters are tuned using cross-validation within the historical training seasons.

However, the two testing seasons were examined during the iterative development of enhanced features.

The final models highlighted in this report are selected based on their observed testing performance rather than exclusively on cross-validation performance.

Therefore, these testing results should not be considered completely untouched final holdout estimates.

Future evaluation on an additional unseen NBA season would provide stronger evidence of model generalization.

---

## 12. Conclusion

This project investigates NBA game outcome prediction and independent point spread generation using seven seasons of historical NBA data.

Multiple machine learning models, feature configurations, and training strategies are evaluated using chronological training and testing datasets.

The main findings of this project are:

- Machine learning models outperform the simple home-win baseline.
- Enhanced features improve both classification and regression performance.
- Logistic Regression with Enhanced Last5 achieves an average testing accuracy of approximately 67.83%.
- The selected classification model improves accuracy by approximately 13.26 percentage points compared with the home-win baseline.
- Expanding-window training provides a small improvement when using original features but does not consistently improve enhanced-feature models.
- Linear Regression with Enhanced Last10 achieves an average MAE of approximately 11.32 points.
- The selected regression model reduces prediction error by approximately 12.9% compared with the median baseline.
- The generated point spreads achieve an overall favorite cover rate of 50.79% and an underdog cover rate of 49.21%.

### Final Model Summary

| Prediction Task | Selected Model | Main Result |
|---|---|---|
| Game Outcome Prediction | Logistic Regression - Enhanced Last5 | 67.83% Accuracy |
| Game Margin Prediction | Linear Regression - Enhanced Last10 | 11.32 MAE |
| Point Spread Generation | Linear Regression - Enhanced Last10 | 50.79% Favorite Cover Rate |

Overall, the results demonstrate that feature engineering plays an important role in NBA game prediction.

The experiments also show that relatively simple machine learning models can achieve competitive results when provided with meaningful historical features.

Although NBA games remain difficult to predict precisely, historical team statistics can be used to generate informative game outcome predictions and approximately balanced independent point spreads.

---

## 13. References

1. [NBA Official Statistics](https://www.nba.com/stats)
2. [NBA API](https://github.com/swar/nba_api)
3. [Scikit-learn Documentation](https://scikit-learn.org/stable/)
4. [pandas Documentation](https://pandas.pydata.org/docs/)
5. [NumPy Documentation](https://numpy.org/doc/)
6. [Matplotlib Documentation](https://matplotlib.org/stable/)
7. [Seaborn Documentation](https://seaborn.pydata.org/)