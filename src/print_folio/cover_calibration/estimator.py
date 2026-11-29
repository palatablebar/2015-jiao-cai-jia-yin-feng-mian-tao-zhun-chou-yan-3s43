def train_core(x, y):
    from sklearn.linear_model import LogisticRegression
    from sklearn.calibration import CalibratedClassifierCV
    return CalibratedClassifierCV(LogisticRegression(C=1.4), cv=3,
                                  method='isotonic', ensemble=True).fit(x, y)

def model_value(model, x, ref):
    return model.predict_proba(x)[0, 1]
