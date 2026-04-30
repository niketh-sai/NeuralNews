from config.settings import BIAS_WORDS


def detect_bias(text: str):
    sentences = text.split(".")
    highlighted = []
    flagged = []

    for sentence in sentences:
        clean_sentence = sentence.strip()
        if not clean_sentence:
            continue

        temp = clean_sentence
        found = False

        for word in BIAS_WORDS:
            if word in temp.lower():
                # highlight word
                temp = temp.replace(
                    word,
                    f"<span style='color:red;font-weight:bold'>{word}</span>"
                )
                found = True

        highlighted.append(temp)

        if found:
            flagged.append(clean_sentence)

    return {
        "highlighted_text": highlighted[:10],
        "bias_score": round(len(flagged) / max(len(sentences), 1), 3),
        "flagged_sentences": flagged[:5]
    }