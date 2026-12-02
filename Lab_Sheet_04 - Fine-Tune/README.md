# Lab Sheet 4 – Fine-Tuning an LLM using LoRA/QLoRA

## 1. Laboratory Session

**Module:** PUSL 3205 – Large Language Models and Generative AI  
**Laboratory:** Lab Sheet 4  
**Title:** Fine-Tuning an LLM using LoRA/QLoRA

## 2. Objective

The objective of this practical session was to understand and implement the fine-tuning of a pre-trained Large Language Model (LLM) using Parameter-Efficient Fine-Tuning (PEFT) techniques.

The practical focused on using LoRA (Low-Rank Adaptation) and QLoRA (Quantized Low-Rank Adaptation) to adapt a small instruction-tuned language model to a specific domain using a custom question-and-answer dataset.

It also aimed to compare the responses of the original pre-trained model with those of the fine-tuned model.

## 3. Tools and Technologies

The following tools, libraries, and technologies were used:

- Google Colab – Cloud-based development environment.
- Python – Programming language.
- PyTorch – Deep learning framework.
- Hugging Face Transformers – Loading the pre-trained model and tokenizer.
- Hugging Face Datasets – Preparing the training dataset.
- PEFT – Configuring LoRA and QLoRA.
- TRL – Supervised fine-tuning using SFTTrainer.
- BitsAndBytes – 4-bit model quantization.
- Accelerate – Supporting model training.

**Pre-trained Model:** `Qwen/Qwen2.5-0.5B-Instruct`  
**GPU:** NVIDIA Tesla T4  
**Training Technique:** QLoRA with 4-bit quantization

## 4. Tasks and Implementation

### Task 1 – Installing Required Libraries

Installed the required Python libraries, including Transformers, Datasets, PEFT, TRL, Accelerate, and BitsAndBytes, to prepare the environment for fine-tuning.

### Task 2 – Checking GPU Availability

Checked the availability of GPU resources in Google Colab and identified the available GPU.

The environment provided an NVIDIA Tesla T4 GPU with approximately 14.56 GB of GPU memory.

A GPU is useful for LLM fine-tuning because it accelerates the mathematical operations involved in model training and helps reduce training time.

### Task 3 – Selecting a Pre-trained Language Model

Selected `Qwen/Qwen2.5-0.5B-Instruct`, a small instruction-tuned language model.

The model was loaded using the Hugging Face Transformers library, including its tokenizer, and prepared for the fine-tuning process.

### Task 4 – Creating a Custom Dataset

Created a custom question-and-answer dataset related to a computer shop domain.

The dataset contained 31 question-and-answer pairs. It was prepared using Python and converted into a suitable dataset format for supervised fine-tuning.

### Task 5 – Configuring LoRA/QLoRA

Used the PEFT library to configure LoRA.

Since GPU memory is a consideration when working with language models, QLoRA with 4-bit quantization was used to reduce the memory requirements during fine-tuning.

The trainable parameters were configured using a LoRA configuration.

### Task 6 – Fine-Tuning the Model using SFTTrainer

Used Hugging Face TRL's `SFTTrainer` to fine-tune the selected model using the prepared dataset.

The model was trained for 5 epochs. During the process, a training configuration issue was encountered and corrected before successfully completing the training.

The fine-tuned model and tokenizer were then saved.

### Task 7 – Testing the Original and Fine-Tuned Models

Tested the original model and the fine-tuned model using the same questions to compare their responses.

The testing included questions that were not included in the original training dataset to examine how the models responded to unseen questions.

## 5. Results and Evidence

The practical was successfully completed, and the fine-tuned model was saved.

The following results were observed:

- The custom training dataset contained 31 question-and-answer pairs.
- The selected model was Qwen2.5-0.5B-Instruct.
- QLoRA with 4-bit quantization was successfully configured.
- The model was fine-tuned for 5 epochs, completing 20 training steps.
- The final recorded training loss was approximately 1.6757.
- The original and fine-tuned models were tested using the same six questions that were not included in the training dataset.

The training loss decreased during training, indicating that the model was fitting the training data. However, this alone does not establish that the fine-tuned model performs better on unseen questions.

### Evidence

The following screenshots will be included to demonstrate the practical implementation and results:

1. GPU availability and GPU information.
2. Custom dataset containing 31 question-and-answer pairs.
3. LoRA trainable parameter information.
4. Fine-tuning process and training results.
5. Comparison of original and fine-tuned model responses.

## 6. Observations

During this practical, I observed that QLoRA allows a language model to be fine-tuned with reduced memory requirements by using quantization and parameter-efficient adaptation.

The training process successfully completed after correcting a configuration issue related to the training precision settings.

The training loss decreased throughout the training process, showing that the model was learning patterns from the provided dataset.

The comparison between the original and fine-tuned models showed differences in their generated responses. However, the fine-tuned model did not produce consistently better answers for every unseen question. This highlighted the importance of evaluating model responses for accuracy and generalization rather than relying only on training loss.

## 7. Learning Outcomes

Through this practical session, I gained experience in:

- Loading and working with a pre-trained instruction-tuned language model.
- Understanding the role of GPU resources in LLM fine-tuning.
- Preparing a custom question-and-answer dataset.
- Understanding the concepts of LoRA and QLoRA.
- Applying 4-bit quantization to reduce memory requirements.
- Using the PEFT library to configure trainable parameters.
- Fine-tuning a language model using Hugging Face TRL's SFTTrainer.
- Comparing the responses of original and fine-tuned models.
- Understanding the importance of testing with unseen questions and evaluating model generalization.

## 8. Generative AI Tool Usage Declaration

Generative AI assistance was used in a supporting role for technical explanations, troubleshooting guidance, and documentation planning and language refinement.

The implementation, execution, and verification of the practical work and its results are documented in the accompanying notebook.

