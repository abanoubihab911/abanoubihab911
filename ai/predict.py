def predict(text):

    emb = embed(text)

    probs = model.predict_proba(emb)[0]
    classes = model.classes_

    top3_idx = np.argsort(probs)[-3:][::-1]

    top3 = [(classes[i], float(probs[i])) for i in top3_idx]

    pred = top3[0][0]
    conf = top3[0][1]

    return pred, conf, top3