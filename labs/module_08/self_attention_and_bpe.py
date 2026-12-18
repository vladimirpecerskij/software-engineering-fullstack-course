"""Модуль 8 (Осваиваем архитектуру Transformer, гл. 1-2): BPE-токенизация и Scaled Dot-Product Attention."""
import math
from collections import Counter

def train_bpe(corpus: list[str], num_merges: int = 5) -> list[tuple[str, str]]:
    """Обучает правила слияния пар символов (Byte-Pair Encoding)."""
    vocab = Counter()
    for word in corpus:
        vocab[" ".join(list(word)) + " </w>"] += 1

    merges = []
    for _ in range(num_merges):
        pairs = Counter()
        for word, freq in vocab.items():
            symbols = word.split()
            for i in range(len(symbols) - 1):
                pairs[(symbols[i], symbols[i + 1])] += freq
        if not pairs:
            break
        best = max(pairs, key=pairs.get)
        merges.append(best)
        new_vocab = {}
        bigram = " ".join(best)
        replacement = "".join(best)
        for word, freq in vocab.items():
            new_vocab[word.replace(bigram, replacement)] = freq
        vocab = new_vocab
    return merges

def softmax(row: list[float]) -> list[float]:
    max_v = max(row)
    exps = [math.exp(x - max_v) for x in row]
    s = sum(exps)
    return [e / s for e in exps]

def scaled_dot_product_attention(Q: list[list[float]], K: list[list[float]], V: list[list[float]]) -> tuple[list[list[float]], list[list[float]]]:
    """Вычисляет Attention(Q, K, V) = softmax(Q * K^T / sqrt(d_k)) * V."""
    d_k = len(K[0])
    scale = math.sqrt(d_k)

    # 1. Q * K^T / sqrt(d_k)
    scores = []
    for q_vec in Q:
        row = [sum(q_vec[d] * k_vec[d] for d in range(d_k)) / scale for k_vec in K]
        scores.append(softmax(row))

    # 2. Weights * V
    d_v = len(V[0])
    output = []
    for w_row in scores:
        out_vec = [sum(w_row[j] * V[j][d] for j in range(len(V))) for d in range(d_v)]
        output.append([round(x, 4) for x in out_vec])

    return output, [[round(w, 4) for w in r] for r in scores]

if __name__ == "__main__":
    # 1. Тест BPE
    merges = train_bpe(["transformer", "transform", "attention", "encoder", "decoder"], num_merges=6)
    print("Learned BPE merge rules:", merges)

    # 2. Тест Scaled Dot-Product Self-Attention (3 токена, размерность d_k = 4)
    Q = [[1.0, 0.0, 1.0, 0.0], [0.0, 1.0, 0.0, 1.0], [1.0, 1.0, 0.0, 0.0]]
    K = [[1.0, 0.0, 1.0, 0.0], [0.0, 1.0, 0.0, 1.0], [0.5, 0.5, 0.5, 0.5]]
    V = [[10.0, 0.0], [0.0, 10.0], [5.0, 5.0]]

    context, weights = scaled_dot_product_attention(Q, K, V)
    print("\nAttention Weights Matrix (rows sum to 1.0):")
    for r in weights:
        print(" ", r, "-> sum:", round(sum(r), 4))
    print("Contextualized Output Vectors:", context)
