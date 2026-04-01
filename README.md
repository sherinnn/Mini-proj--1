# LLMs – Notes & Guide

This repository provides a concise overview of key concepts behind Large Language Models (LLMs), prompt engineering, inference, and deployment.

---

## What are LLMs?

Large Language Models (LLMs) use statistical and neural techniques to process and generate human language. Below are the core components:

### Key Concepts

- **Tokens**  
  Units of text (words, subwords, or characters) used by models to process language.

- **Context Window**  
  The number of tokens the model considers at once. Determines how much context the model can “remember.”

- **Temperature**  
  Controls randomness in output:
  - Low → deterministic
  - High → creative

- **Softmax**  
  Converts model outputs into probabilities for selecting the next token.

- **Attention**  
  Helps the model focus on relevant parts of the input.

- **Batch Size**  
  Number of inputs processed at once.

- **Sequence Length**  
  Maximum length of input text.

- **Vocabulary Size**  
  Number of unique tokens the model knows.

---

## Prompt Engineering Basics

Prompt engineering is about designing inputs to get better outputs from LLMs.

###  Types of Prompts

- **System Prompts**
  - Provide instructions or context
  - Example: _"You are a helpful assistant"_

- **User Prompts**
  - Direct user queries
  - Example: _"What's the weather today?"_

### Best Practices

- Be **clear and specific**
- Provide **relevant context**
- Use **natural language**
- Continuously **test and refine**

---

## How Inference Works

Inference is the process of generating responses from a trained model.

### Steps

1. **Tokenization**  
   Convert input text into tokens

2. **Contextual Encoding**  
   Represent tokens as vectors with context

3. **Model Processing (Encoder/Decoder)**  
   Process input and generate output

4. **Attention Mechanism**  
   Focus on relevant parts of input

5. **Softmax Output**  
   Produce probability distribution

6. **Sampling Strategies**
   - Greedy
   - Top-K
   - Temperature-based

7. **Post-processing**
   - Formatting
   - Cleanup

---

## How to Serve LLMs

Deploying LLMs in production requires infrastructure and planning.

### Steps

1. **Model Serving Platforms**
   - TensorFlow Serving
   - AWS SageMaker
   - Google Cloud AI Platform
   - Azure ML

2. **Dockerization**
   - Package model for portability

3. **API Design**
   - `/predict`
   - `/model-info`

4. **Inference Server**
   - Handles incoming requests

5. **Scaling**
   - Horizontal (more servers)
   - Vertical (more resources)

6. **Monitoring**
   - Latency
   - Throughput
   - Errors

7. **Security**
   - Authentication
   - Encryption
   - Access control

8. **Model Updates**
   - Retraining
   - Versioning
   - Rollbacks

9. **Testing**
   - Accuracy
   - Performance
   - Edge cases

10. **Maintenance**
   - Update dependencies
   - Monitor system health

---

## Latency & Token Flow

###  Latency

Time between input and response.

**Factors affecting latency:**
- Model size
- Input length
- Hardware (CPU/GPU)

👉 Typical target: **100–500 ms**

---

### Token Flow

The sequence of tokens processed during generation:

1. Input tokenization  
2. Token processing  
3. Output generation  

**Influenced by:**
- Context understanding
- Attention
- Language patterns

---

## 📄 Source

Based on provided notes.
