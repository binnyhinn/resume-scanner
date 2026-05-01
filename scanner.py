import nltk
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
import string

nltk.download('punkt', quiet=True)
nltk.download('stopwords', quiet=True)
nltk.download('punkt_tab', quiet=True)

def extract_keywords(text):
    tokens = word_tokenize(text.lower())
    stop_words = set(stopwords.words('english'))
    keywords = [word for word in tokens 
                if word not in stop_words 
                and word not in string.punctuation
                and len(word) > 2]
    return set(keywords)

def scan_resume(job_description, resume):
    print("\n=== Resume Keyword Scanner ===\n")
    
    job_keywords = extract_keywords(job_description)
    resume_keywords = extract_keywords(resume)
    
    missing = job_keywords - resume_keywords
    matched = job_keywords & resume_keywords
    
    print(f"Total keywords in job description: {len(job_keywords)}")
    print(f"Keywords matched in your resume: {len(matched)}")
    print(f"Keywords missing from your resume: {len(missing)}")
    print(f"\nMatch score: {round(len(matched)/len(job_keywords)*100)}%")
    
    print("\nMatched keywords — good, these are in your resume:")
    for word in sorted(matched):
        print(f"  + {word}")
    
    print("\nMissing keywords — add these to your resume:")
    for word in sorted(missing):
        print(f"  - {word}")

job_description = """
We are looking for a Machine Learning Engineer with skills in 
Python TensorFlow scikit-learn pandas numpy deep learning 
neural networks SQL API development AWS data analysis NLP 
and computer vision.
"""

resume = """
I am a final year CSE student with knowledge of Python 
machine learning data analysis and programming. 
I have built projects using Python including a job scraper 
and sentiment analyzer using NLTK.
"""

scan_resume(job_description, resume)