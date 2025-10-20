# Step 1: Make vocabulary

print("==================================================")
print("BYTE PAIR ENCODING (BPE) - TRAINING PHASE STARTED")
print("==================================================")

corpus = ["low", "lower", "newest", "widest"]

vocab = {}
 
for word in corpus:

    chars = list(word)
    chars.append('</w>')
    key = ' '.join(chars)

    if key in vocab:
        vocab[key] += 1
    else:
        vocab[key] = 1
 
print("\nInitial vocabulary:", vocab)
print("[INFO] Vocabulary created successfully.")

# Step 2: Count pairs

print("\n[STEP] Counting all symbol pairs from vocabulary...")

pairs = {}

for word_str, count in vocab.items():
    symbols = word_str.split()
    for i in range(len(symbols)-1):
        pair = (symbols[i], symbols[i+1])
        if pair in pairs:
            pairs[pair] += count
        else:
            pairs[pair] = count
 
print("Pairs found:", pairs)
print("[INFO] Pair frequency table created.\n")
 
# Steps 3-4: Perform 10 merges

merge_rules = []
 
for merge_step in range(10):

    print(f"\n--- Merge Step {merge_step + 1} ---")
    print(f"[STEP {merge_step + 1}] Counting symbol pairs...")

    # Count pairs
    pairs = {}
    for word_str, count in vocab.items():
        symbols = word_str.split()
        for i in range(len(symbols)-1):
            pair = (symbols[i], symbols[i+1])
            if pair in pairs:
                pairs[pair] += count
            else:
                pairs[pair] = count

    if not pairs:
        print("No more pairs to merge!")
        break

    # Find most frequent pair
    best_pair = None
    highest_count = 0
    for pair, count in pairs.items():
        if count > highest_count:
            highest_count = count
            best_pair = pair

    print(f"[MERGE] Most frequent pair selected: {best_pair}")
    merge_rules.append(best_pair)

    # Merge
    a, b = best_pair
    merged_token = a + b
    new_vocab = {}

    for word_str, count in vocab.items():
        symbols = word_str.split()
        new_symbols = []
        i = 0
        while i < len(symbols):
            if i < len(symbols) - 1 and symbols[i] == a and symbols[i + 1] == b:
                new_symbols.append(merged_token)
                i += 2
            else:
                new_symbols.append(symbols[i])
                i += 1
        new_vocab[' '.join(new_symbols)] = count

    vocab = new_vocab
    print(f"[UPDATE] Vocabulary after merge {merge_step + 1}: {vocab}")

print("\n==================================================")
print("TRAINING PHASE COMPLETED")
print("==================================================")
print("Final merge rules learned:")
for i, rule in enumerate(merge_rules, 1):
    print(f"  Rule {i}: {rule}")

 
# Step 5: Tokenize new words

test_words = ["lowest", "newer", "wider"]

print("\n" + "="*50)
print("TOKENIZATION PHASE STARTED")
print("="*50)
 
for word in test_words:
    print(f"\n[WORD] Tokenizing: {word}")
    tokens = list(word)
    tokens.append('</w>')
    for rule in merge_rules:
        a, b = rule
        merged = a + b
        new_tokens = []
        i = 0
        while i < len(tokens):
            if i < len(tokens) - 1 and tokens[i] == a and tokens[i + 1] == b:
                new_tokens.append(merged)
                i += 2
            else:
                new_tokens.append(tokens[i])
                i += 1
        tokens = new_tokens
    print(f"[RESULT] Tokens for '{word}': {tokens}")

print("\n==================================================")
print("TOKENIZATION COMPLETED SUCCESSFULLY")
print("==================================================")
