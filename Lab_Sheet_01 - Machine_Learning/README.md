# Lab 01 – Sentiment Analysis Using Traditional Machine Learning

## 1. Laboratory Session

**Laboratory Number:** Lab 01  
**Title:** Sentiment Analysis Using Traditional Machine Learning  
**Module:** PUSL 3205 – Large Language Models and Generative AI  
**Programming Language:** Python

## 2. Objective

The objective of this practical is to practice basic Natural Language Processing (NLP) tasks by applying text preprocessing, text representation techniques, and traditional machine learning algorithms to perform sentiment analysis.

## 3. Tasks and Implementation

The following tasks were completed during this laboratory session:

### Task 1 – Dataset Loading
- Downloaded the UCI Sentiment Labelled Sentences dataset.
- Loaded the Amazon reviews subset containing 1,000 labelled sentences.
- Examined the dataset structure and sentiment distribution.

### Task 2 – Text Preprocessing
- Converted text into lowercase.
- Removed unnecessary characters and punctuation.
- Removed extra whitespace.
- Created a new column containing cleaned text.
- Compared original text with preprocessed text.

### Task 3 – Text Data Exploration
- Displayed positive and negative review examples.
- Identified frequently occurring words.
- Compared commonly occurring words in positive and negative reviews.

### Task 4 – Dataset Splitting
- Separated the dataset into training and testing sets.
- Used an 80:20 training-testing ratio.

### Task 5 – Bag of Words Representation
- Applied CountVectorizer to convert text into numerical representations.
- Created Bag of Words features for training and testing data.

### Task 6 – Model Training
- Implemented Logistic Regression for sentiment classification.
- Trained the model using the training dataset.

### Task 7 – Model Evaluation
Evaluated the trained model using:
- Accuracy
- Precision
- Recall
- F1-score
- Confusion Matrix

### Task 8 – New Sentence Prediction
Tested the trained model using new positive and negative sentences to predict their sentiment.

## 4. Results and Evidence

The Logistic Regression model achieved the following results:

| Evaluation Metric | Result |
|---|---:|
| Accuracy | 80.50% |
| Precision | 81.44% |
| Recall | 79.00% |
| F1-score | 80.20% |

The model was also tested using new sentences:

- Positive sentence: "This product is amazing and I really love it"
- Negative sentence: "The product is terrible and I hate it"

The model correctly classified both example sentences.

### Supporting Evidence

The following evidence is included in the `screenshots` folder:

- Dataset loading and exploration
- Text preprocessing results
- Positive and negative review examples
- Frequently occurring words ( It is in the .ipynb file as we cannot capture it's screenshot )
- Bag of Words representation 
- Model evaluation results
- Confusion matrix
- New sentence predictions

## 5. Observations

- Text preprocessing helped standardize the reviews before applying machine learning techniques.
- Bag of Words converted textual information into numerical features that could be used by the classification model.
- Logistic Regression achieved an accuracy of 80.50% on the testing dataset.
- The precision, recall and F1-score provided additional information about the model's classification performance.
- The model successfully predicted the sentiment of the two example sentences.
- The experiment demonstrated how traditional machine learning techniques can be applied to basic sentiment analysis tasks.

## 6. Learning Outcomes

Through this practical, I gained experience in:

- Understanding basic Natural Language Processing concepts.
- Loading and exploring a labelled text dataset.
- Performing text preprocessing using Python.
- Exploring word frequencies and sentiment differences.
- Converting text into numerical features using Bag of Words.
- Splitting datasets into training and testing sets.
- Training a Logistic Regression classification model.
- Evaluating machine learning models using standard performance metrics.
- Applying a trained model to classify new text inputs.

## 7. Tools and Technologies

- Python
- Pandas
- NumPy
- NLTK
- Scikit-learn
- Matplotlib
- Seaborn
- Jupyter Notebook
- Visual Studio Code

## 8. AI Assistance Declaration

Generative AI assistance was used for technical explanations, code examples, troubleshooting, and documentation guidance during the practical. The implementation and outputs were reviewed and executed by the student. AI assistance is also disclosed through the required official Generative AI Declaration.