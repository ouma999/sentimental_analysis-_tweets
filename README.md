This project transforms unstructured Twitter data into actionable insights for major U.S. airlines. By analyzing over 14,000 tweets,
the system identifies real-time customer satisfaction trends, pain points, and service gaps—providing a faster alternative to traditional 
surveys.
Data Pipeline
The project utilizes a robust text pre-processing chain to handle the noisy nature of social media data
Initial Cleaning: Removal of URLs, user mentions, hashtags (while keeping words), special characters, and numbers.Normalization: 
Converting all text to lowercase and removing duplicates to ensure data quality.
Tokenization & Stopword Removal: Breaking text into individual words and filtering out common, uninformative terms.
Lemmatization: Reducing words to their root forms to standardize the feature space.
The project employs a Machine-Learning Approach using Logistic Regression with TF-IDF (Term Frequency-Inverse Document Frequency) vectorization
Vectorization: TF-IDF was chosen over Bag-of-Words or Word Embeddings because it highlights domain-specific terms (e.g., "tarmac," "rebooking") while remaining computationally efficient.Training: The data was split into an 80/20 stratified train-test set.Hyperparameter Tuning: 
GridSearchCV was used to optimize parameters like C (regularization) and n-gram range
<img width="534" height="365" alt="image" src="https://github.com/user-attachments/assets/171a86b3-7f18-4448-848f-affeb1cc01d1"/>
  <img width="481" height="400" alt="image" src="https://github.com/user-attachments/assets/92ff7210-d973-4067-869c-dfead2a807cb" />
  <img width="478" height="433" alt="image" src="https://github.com/user-attachments/assets/618eee48-4978-4102-984c-7bed694644a2" />
  Deployment & IntegrationStreamlit Web Demo: An interactive interface where users can paste tweets to receive real-time sentiment predictions and probability scores.Operational Integration: The pipeline is designed to be embedded into customer service 
  platforms like Zendesk for auto-tagging or feeding into PowerBI dashboards for executive reporting.


