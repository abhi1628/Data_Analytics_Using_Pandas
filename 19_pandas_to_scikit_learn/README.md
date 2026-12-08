# 19. From pandas to scikit-learn

These are the original Day 02 and ML Day 01/02 notebooks, fixed for current pandas, seaborn and
scikit-learn (see [CHANGES.md](../CHANGES.md)). They show the hand-off from a cleaned DataFrame to a model.

scikit-learn expects:

- a feature matrix `X` (DataFrame or 2-D array, all numeric) and a target `y` (Series or 1-D array)
- no missing values, unless the estimator supports them
- categories encoded as numbers (`map`, `get_dummies`, or scikit-learn encoders)

Every estimator follows the same steps: import, instantiate, `fit(X_train, y_train)`, `predict(X_test)`.
Evaluate on data the model has not seen (`train_test_split`, cross-validation), and fit any
preprocessing on the training split only to avoid leakage.

## Notebooks

| Notebook | Contents |
|---|---|
| [advertising_linear_regression.ipynb](advertising_linear_regression.ipynb) | `index_col`, selecting features and target, seaborn pair plots, linear regression, coefficients, RMSE, dropping a weak feature |
| [iris_knn_logistic_regression.ipynb](iris_knn_logistic_regression.ipynb) | scikit-learn terminology, KNN and logistic regression, training vs test accuracy, choosing K, data leakage |
| [titanic_logistic_regression.ipynb](titanic_logistic_regression.ipynb) | missing-value analysis, median and mode imputation, encoding, survival plots, logistic regression, classification report |
