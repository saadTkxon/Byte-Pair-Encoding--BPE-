# Byte Pair Encoding (BPE) Implementation in Python

This is a simple Python implementation of the **Byte Pair Encoding (BPE)** algorithm.  
It learns merge rules from a small corpus and uses them to tokenize new words.

---

## 🧩 Step 1: Create the Vocabulary

```python
corpus = ["low", "lower", "newest", "widest"]

vocab = {}
for word in corpus:
    chars = list(word)
    chars.append('</w>')
    key = ' '.join(chars)
    vocab[key] = vocab.get(key, 0) + 1

print("Initial vocabulary:", vocab)
