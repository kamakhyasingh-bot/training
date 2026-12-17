# Deep Dive into LLMs like ChatGPT — Simple Study Guide

## How an LLM Works (Step-by-Step Flow)

```text
Text → Tokens (numbers) → Embeddings (vectors)
  → Repeat N Transformer Blocks:
       1. Layer Norm (keep numbers balanced)
       2. Self-Attention (words talk to earlier words using Q, K, V)
       3. Projection + Residual (add new info back onto the original)
       4. MLP (process patterns for each word)
  → Softmax (turn scores into percentages) → Pick next token → Repeat
```

---

## Simple Section Notes

### 1.1 – 1.2 Pretraining & Data
* **Pretraining** means feeding huge chunks of the internet into a neural network so it learns to predict the next token. This creates a **base model** and takes days or weeks on many GPUs.
* **FineWeb** (~15 trillion tokens) is a cleaned-up internet dataset.
* **Loss** is just the error score: lower loss means better guesses. Training adjusts the model's numbers step by step to lower loss across millions/trillions of tokens.

### 1.3 Tokenization
* Models don't read letters—they read **tokens** (chunks of text converted to ID numbers).
* **Byte Pair Encoding (BPE)** turns raw text and bytes into a fixed dictionary of tokens (for example, `100,277` tokens).
* You give the model a sequence of tokens (context), and it guesses which token ID comes next.

### 1.4 The Neural Network & Self-Attention
* **Visual reference:** [bbycroft.net/llm](https://bbycroft.net/llm)
* **Embedding:** Each token ID becomes a list of numbers (a vector—48 numbers in Bycroft's small visualizer).
* **Transformers:** Layers stacked on top of each other that refine these vectors.
* **Self-Attention:** The heart of GPT. It is where tokens "talk" to earlier tokens in the sentence.
  * Each token makes three vectors: **Q (Query)** = what it's looking for, **K (Key)** = its label, and **V (Value)** = the info it shares.

> **Dictionary Analogy**
>
> What do we do with our Q (query), K (key), and V (value) vectors? The naming gives us a hint: "key" and "value" are reminiscent of a dictionary in software, with keys mapping to values. Then "query" is what we use to look up the value.
>
> `table = { "key0": "value0", "key1": "value1", ... }`
> `table["key1"] => "value1"`
>
> In self-attention, instead of returning one entry, we return a weighted mix of entries. We take the dot product between a **Q** vector and each **K** vector, normalize the scores, multiply by the matching **V** vectors, and add them up.

### 1.5 Inference (Running the Model)
* **Inference** is using the finished model to generate text, one token at a time.
* The model gives a percentage chance to every token in its vocabulary, then rolls a weighted die to pick one (**sampling / stochasticity**).
* **Temperature** controls how random or safe that pick is.

### 1.6 The Base Model & Prompting
* A **Base Model** is an internet document simulator, not a chat assistant yet.
* **Regurgitation:** Copying back what it memorized.
* **Generalization:** Using what it learned to handle a new situation.
* **In-context learning (few-shot):** Showing a pattern in the prompt (like `1 → 2`) so the model continues it on its own (`34 → 35`).

#### Prompting Cheat Sheet
| Technique | Simple Meaning |
| :--- | :--- |
| **Zero-Shot** | Ask directly, no examples |
| **One-Shot** | Give 1 example |
| **Few-Shot** | Give a few examples |
| **Chain-of-Thought** | Ask it to show steps |
| **Role-Based** | Tell it who to act as |
| **Instruction-Based** | Give clear, direct rules |
| **Contextual** | Give background info |
| **ReAct** | Reason, act, observe |

#### Prompting vs. Fine-Tuning vs. RAG
| Approach | What changes? |
| :--- | :--- |
| **Prompting** | What you type in the prompt |
| **Fine-Tuning** | The model's internal weights |
| **RAG** | Extra documents fetched and added to the prompt |

### 1.7 Post-Training (SFT → Assistant)
* **Supervised Fine-Tuning (SFT)** turns the base model into a helpful assistant.
* Conversations are formatted with special separator tokens (`speaker1`, `speaker2`, etc.) so the model learns back-and-forth chat.
* **Human labelers** write clean, truthful, polite example answers (sometimes researching search results) for the model to imitate.

### 1.8 LLM Psychology
* **Weights (parameters)** = vague, compressed memory.
* **Context window** = short-term working memory.
* **Hallucinations:** Guessing made-up facts when asked about things it doesn't know.
  * *Fix:* Use grading/comparison to catch mistakes, and train it to say **"I don't know."**
* **Tool use:** Don't ask tokens to do exact math or look up live facts—use **code** or **web search**.
* **Models need tokens to think:** Step-by-step writing helps it get harder answers right.
* **Jagged intelligence:** Amazing at hard tasks, weirdly clumsy at easy ones.

### 1.9 Reinforcement Learning (RL & RLHF)
* **Thinking / Reasoning Models (e.g., DeepSeek-R1):**
  * Instead of only copying human explanations, the model practices solving problems by **trial and error** to find what actually gets the right answer.
  * *Example (15 tries, 4 right):* True RL uses **all 15**—it rewards the 4 right paths and pushes down the 11 wrong ones. (Keeping only the 4 right ones is simpler filtering called Rejection Sampling.)
  * Result: More **structured, logical** step-by-step thinking in math, code, and logic.
* **RLHF (for subjective tasks like jokes or writing):**
  * There is no simple formula to grade if a joke is funny, and paying humans to grade millions of tries is too slow.
  * Solution: Use **two separate Transformer models**:
    1. **Reward Model (Judge):** Scores an answer with one number based on human rankings. It does *not* write text.
    2. **Policy Model (Writer):** Writes the answer. During RL, the judge's score updates the writer's weights so it makes better answers over time.

### 1.10 Big Picture
* Think of LLMs as having **Swiss-cheese skills**: super capable overall, with random holes.
* Treat the LLM as a **tool**—pair it with your judgment, clear context, and fact-checking.

---
## Quick Glossary
| Term | In One Line |
| :--- | :--- |
| **Token** | A chunk of text turned into a number for the model. |
| **BPE** | Byte Pair Encoding—builds the fixed token vocabulary. |
| **FineWeb** | Cleaned internet text dataset (~15T tokens) for pretraining. |
| **Loss** | Prediction error score (lower is better). |
| **Inference** | Running the trained model to generate replies. |
| **Temperature** | Controls how random the next token pick is. |
| **Base Model** | Raw pretrained model (simulates text, not an assistant yet). |
| **SFT** | Fine-tuning on example chats to make an assistant. |
| **Hallucination** | Confidently making up false information. |
| **RLHF** | Training a writer model using a human-preference judge model. |