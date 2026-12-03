# Final Reflection

## 1. Introduction

Throughout the PUSL 3205 – Large Language Models and Generative AI module, I gained practical experience in exploring, understanding, and implementing different concepts and technologies related to Natural Language Processing (NLP), Large Language Models (LLMs), and Generative AI.

The laboratory sessions provided opportunities to apply theoretical knowledge through hands-on implementations, experiments, and problem-solving activities. The practical work covered a range of topics, beginning with traditional machine learning techniques for text classification and progressing towards developing Transformer-based language models, fine-tuning pre-trained models, implementing Retrieval-Augmented Generation (RAG) systems, and building tool-using AI agents.

This portfolio documents my individual practical implementations and group activity throughout the module. Completing these activities helped me develop a better understanding of how language models operate, how they can be adapted to specific tasks, and how they can be integrated with external knowledge sources and applications.

## 2. Knowledge and Skills Gained Throughout the Laboratory Sessions

### 2.1 Traditional Machine Learning and Natural Language Processing

The first laboratory introduced me to practical Natural Language Processing through a sentiment analysis task using traditional machine learning techniques.

I worked with the UCI Sentiment Labelled Sentences dataset and applied text preprocessing techniques, including converting text to lowercase, removing unnecessary characters, and standardising whitespace.

I also learned how to represent text numerically using the Bag of Words technique and trained a Logistic Regression model to classify reviews as positive or negative.

The model achieved an accuracy of 80.50%, with an F1-score of 80.20%. This practical helped me understand how unstructured textual information can be transformed into numerical features and used by machine learning algorithms.

It also provided a useful foundation for understanding the development of more advanced language models.

### 2.2 Applying LLMs to Everyday Challenges

The second laboratory involved a group activity focused on applying an LLM to an everyday problem.

As part of Group 08, we identified the difficulty university students face when managing frequent daily expenses and developed a product concept called UniSpend.

The concept focused on helping students record expenses, set weekly budgets, and monitor their spending and remaining balances.

Through this activity, I explored how LLMs can support brainstorming, idea development, feature identification, and early-stage product planning.

An important learning experience was understanding that AI-generated suggestions need to be evaluated and selected according to the actual problem and target users. The activity also demonstrated how an LLM can support the early stages of developing an AI-related product concept without necessarily producing a complete working application.

### 2.3 Developing a Tiny Transformer Language Model

The third laboratory provided an opportunity to explore how a Transformer-based language model works internally.

Using the TinyStories dataset, I implemented a small Transformer language model with PyTorch. This involved preparing character-level training data and implementing important architectural components such as token embeddings, positional embeddings, masked multi-head self-attention, feed-forward layers, residual connections, and layer normalisation.

I trained the initial two-layer model for 200 iterations and evaluated its performance using validation loss and perplexity.

The model achieved a validation loss of 2.2449 and a perplexity of 9.4399. I also experimented with a second model containing four Transformer layers to investigate the effect of changing the model architecture.

One important observation was that the generated text was not fully coherent. This helped me understand that building a language model involves more than implementing the correct architecture. Dataset size, training duration, model configuration, and computational resources also influence the quality of generated text.

This practical strengthened my understanding of the fundamental processes involved in language modelling, particularly training, evaluation, and text generation.

### 2.4 Fine-Tuning an LLM Using LoRA and QLoRA

The fourth laboratory focused on adapting a pre-trained language model to a specific domain using Parameter-Efficient Fine-Tuning techniques.

I worked with the Qwen2.5-0.5B-Instruct model and prepared a custom question-and-answer dataset containing 31 examples related to a computer shop domain.

Using Hugging Face Transformers, PEFT, and TRL, I configured LoRA and applied QLoRA with 4-bit quantization. The model was fine-tuned using SFTTrainer for five epochs, completing 20 training steps.

The final recorded training loss was approximately 1.6757.

I also compared the responses of the original and fine-tuned models using the same six questions that were not included in the training dataset.

An important learning outcome was understanding that a decreasing training loss does not automatically mean that a fine-tuned model will produce better answers for every unseen question. The comparison demonstrated the importance of testing model behaviour and generalisation rather than relying only on training performance.

This practical also introduced me to the importance of GPU resources when working with deep learning models and the benefits of parameter-efficient fine-tuning techniques.

### 2.5 Implementing a Retrieval-Augmented Generation Pipeline

The fifth laboratory focused on developing a Retrieval-Augmented Generation system that connects an LLM with external documents.

I implemented a RAG pipeline using Python, Ollama, LangChain, ChromaDB, and locally hosted language and embedding models.

The implementation involved loading a university computing award handbook, extracting its content, dividing it into smaller text chunks, generating embeddings, and storing them in ChromaDB.

The document contained 20 pages and was successfully divided into 40 text chunks.

I then developed a question-answering pipeline that retrieves relevant document sections using similarity search and provides the retrieved information as context to the Llama 3.2 model for answer generation.

Additionally, I developed a Streamlit interface to support PDF uploads and document-based question answering.

Through this practical, I developed a better understanding of how embeddings, vector databases, retrieval mechanisms, and language models work together.

One important observation was that the quality of a RAG system depends not only on the language model but also on the quality of document processing and the relevance of the retrieved information.

This practical demonstrated how external knowledge can be integrated into LLM applications to provide more context-specific responses.

### 2.6 Building a Tool-Using AI Agent

The sixth laboratory was one of the most comprehensive practical activities because it involved extending an LLM application into a tool-using AI agent.

Using Ollama and LangChain, I developed an agent that could interact with multiple external tools rather than only generating text-based responses.

The implementation was completed in four main parts.

First, I developed a calculator agent and extended it with additional functionalities, including date and time retrieval, Notepad interaction, file searching, file creation, and system information retrieval.

Second, I implemented persistent memory using SQLite, allowing the agent to store and retrieve information from previous interactions.

Third, I integrated the RAG pipeline developed in the previous laboratory into the agent. This allowed the agent to retrieve information from the university handbook while also accessing its calculator and memory tools.

Finally, I integrated Google Calendar using the Google Calendar API and OAuth authentication. The agent was extended with functionality to retrieve daily schedules and create calendar events. A confirmation mechanism was also implemented before creating events.

This practical helped me understand how different components can be combined to develop more capable AI systems. It also demonstrated the importance of tool selection, parameter handling, authentication, and confirmation mechanisms when connecting AI agents to external applications.

## 3. Technical Skills and Technologies Developed

Throughout the laboratory sessions, I gained practical experience with a range of programming tools, frameworks, and technologies.

Some of the main technologies I worked with include:

- **Python:** Used as the primary programming language across the practical activities.
- **Pandas and NumPy:** Used for dataset loading, exploration, and data processing.
- **Scikit-learn:** Used for traditional machine learning and sentiment classification.
- **PyTorch:** Used to implement and train a Transformer-based language model.
- **Hugging Face:** Used for accessing datasets, pre-trained models, and model-related libraries.
- **PEFT, TRL and BitsAndBytes:** Used for parameter-efficient fine-tuning and quantization.
- **Ollama:** Used to run language and embedding models locally.
- **LangChain:** Used to develop RAG pipelines and tool-using AI agents.
- **ChromaDB:** Used for vector storage and similarity-based document retrieval.
- **Streamlit:** Used to develop a web-based interface for document question answering.
- **SQLite:** Used to implement persistent agent memory.
- **Google Calendar API:** Used to integrate external calendar functionality.
- **Git and GitHub:** Used to organise, maintain, and document the practical portfolio.

Working with these technologies improved my confidence in setting up development environments, managing dependencies, integrating different libraries, and implementing AI-based applications.

## 4. Challenges Faced and Problem-Solving Experiences

During the laboratory sessions, I encountered several technical challenges that required troubleshooting, experimentation, and problem-solving.

One of the challenges during the Tiny Transformer practical was the availability of computational resources. Initially, I worked in a local environment where GPU acceleration was unavailable. This helped me understand the limitations of CPU-based model training and the importance of selecting suitable computational environments for deep learning tasks.

I also encountered difficulties related to saving and loading model checkpoints and interpreting the generated text. Working through these issues improved my understanding of model configurations and the training process.

During the fine-tuning practical, I faced a training configuration issue involving precision settings. After correcting the configuration, I was able to complete the fine-tuning process successfully. This experience helped me understand the importance of matching model configurations with the available hardware and software environment.

The RAG practical introduced challenges related to integrating multiple components, including document loaders, text splitters, embedding models, vector databases, and language models. Understanding how information moves through each stage of the pipeline was particularly important.

During the AI Agent practical, I encountered challenges involving tool-call arguments, function integration, and external API authentication. I also had to ensure that the agent accessed the correct existing ChromaDB database when integrating RAG functionality.

These experiences helped me improve my debugging skills and understand that developing practical AI applications requires careful configuration, testing, and integration of multiple components.

## 5. Overall Observations and Personal Learning

Looking back at the laboratory sessions, one of the most important things I learned is that developing LLM-based applications involves several interconnected concepts rather than simply using a pre-trained language model.

The practical activities demonstrated how different techniques address different requirements.

Traditional machine learning techniques can be used to classify text, while Transformer architectures provide the foundation for modern language models. Fine-tuning allows pre-trained models to be adapted to specific tasks, whereas RAG enables them to use information from external knowledge sources.

AI agents extend these capabilities further by allowing language models to interact with tools, databases, and external applications.

Another important lesson was that successful execution does not always guarantee high-quality results. For example, the Tiny Transformer generated text that was not fully coherent, and the fine-tuned model did not consistently outperform the original model on unseen questions. Similarly, the RAG implementation demonstrated how retrieval relevance can influence the quality of generated answers.

These experiences helped me develop a more critical understanding of AI systems and the importance of evaluating their outputs rather than assuming that a working implementation is automatically an effective solution.

The practical sessions also improved my confidence in approaching unfamiliar technologies, investigating errors, and connecting different tools to develop complete applications.

## 6. Use of Generative AI Tools

Generative AI tools were used in an assistive capacity during the completion of this practical portfolio, in accordance with the permitted uses specified in the coursework brief.

The assistance included project planning and documentation structuring, technical explanations, research support, troubleshooting, debugging guidance, and language refinement.

AI-generated suggestions were reviewed and evaluated during the learning and implementation process. The practical activities were executed and tested as documented in the individual laboratory sections.

The use of generative AI supported my understanding of the concepts and technologies while allowing me to gain practical experience through implementation, experimentation, and problem-solving.

The required signed Generative AI Declaration will be provided separately as part of the coursework submission.

## 7. Conclusion

Overall, the PUSL 3205 laboratory sessions provided a valuable opportunity to explore the practical development of Large Language Models and Generative AI applications.

Starting with traditional machine learning-based sentiment analysis and progressing towards Transformer implementation, model fine-tuning, RAG systems, and tool-using AI agents helped me develop a broader understanding of the technologies behind modern AI applications.

The most valuable aspect of this module was gaining hands-on experience with different tools and frameworks while learning how individual components can be combined to develop more advanced systems.

Although I encountered technical difficulties throughout the practical activities, resolving them helped strengthen my programming, debugging, and problem-solving skills.

Maintaining this portfolio using GitHub also improved my experience in version control, technical documentation, and organising software development work.

These laboratory experiences have provided me with a stronger foundation in Natural Language Processing, Large Language Models, and Generative AI, and have encouraged me to continue exploring the development of intelligent applications as part of my further studies in Data Science.
