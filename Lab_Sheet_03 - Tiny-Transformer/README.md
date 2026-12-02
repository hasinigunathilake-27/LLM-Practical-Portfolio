# Lab 03 – Developing a Tiny Transformer Language Model

## 1. Laboratory Session

**Laboratory:** Lab Sheet 03 – Developing a Tiny Transformer Language Model

## 2. Objective

The objective of this practical was to develop a small Transformer-based language model using the TinyStories dataset. The practical focused on understanding the Transformer architecture, preparing text data, training a model for next-character prediction, evaluating its performance, generating text, and experimenting with different model configurations.

## 3. Tasks and Implementation

The following tasks were completed:

1. **Dataset Loading and Exploration:** Loaded the TinyStories dataset from Hugging Face and explored sample stories, character counts, and word counts.
2. **Text Preprocessing:** Selected a subset of 1,000 stories and created a character-level vocabulary.
3. **Training Data Preparation:** Converted text into numerical sequences and divided the data into training and validation sets.
4. **Transformer Architecture:** Implemented token embeddings, positional embeddings, masked multi-head self-attention, feed-forward layers, residual connections, layer normalization, and dropout.
5. **Model Initialization:** Initialized the Transformer model and configured the cross-entropy loss function and AdamW optimizer.
6. **Model Training:** Trained the initial model for 200 iterations.
7. **Performance Monitoring:** Recorded and visualized training and validation losses.
8. **Model Evaluation:** Evaluated the model using validation loss and perplexity.
9. **Text Generation:** Generated text using the prompt "Once upon a time".
10. **Model Configuration Experiment:** Created and trained a second model with four Transformer layers and compared its performance with the original two-layer model.
11. **Model Saving and Loading:** Saved the trained model parameters and configuration, loaded the checkpoint, and tested text generation.

## 4. Results and Evidence

The initial two-layer Transformer model produced the following evaluation results:

- **Validation Loss:** 2.2449
- **Perplexity:** 9.4399

A second model with four Transformer layers was trained to investigate the effect of increasing the model depth.

Supporting evidence, including loss graphs and generated text outputs, is stored in the `results/` folder. The complete implementation and notebook outputs are available in the `notebooks/` folder.

## 5. Observations

The training and validation loss values generally decreased during training, indicating that the model learned patterns from the training data.

The four-layer model was trained to investigate how increasing the number of Transformer layers affected performance. The comparison graphs help illustrate the differences between the two configurations.

The generated text was not fully coherent. This may be due to the limited training subset, the small number of training iterations, and the character-level approach.

Saving and reloading the model demonstrated how trained parameters and configuration information can be preserved for future use.

## 6. Learning Outcomes

Through this practical, I gained experience in:

- Loading and exploring datasets using Hugging Face.
- Performing character-level text preprocessing.
- Preparing input and target sequences for language modelling.
- Understanding the main components of the Transformer architecture.
- Training a language model using PyTorch.
- Monitoring training and validation performance.
- Evaluating a language model using perplexity.
- Generating text from a given prompt.
- Comparing different Transformer configurations.
- Saving and loading trained model checkpoints.

## 7. Tools and Technologies

- Python
- PyTorch
- Hugging Face Datasets
- Matplotlib
- Jupyter Notebook

## 8. Generative AI Usage

Generative AI assistance was used for permitted support activities, including technical guidance, debugging support, and documentation planning. The implementation and results were reviewed and tested as part of the practical work. The required Generative AI Declaration will be submitted according to the coursework instructions.