import pickle
from sklearn.linear_model import LinearRegression, LogisticRegression
import numpy as np
import os

os.makedirs("models", exist_ok=True)

# Modèle fictif pour salary (régression linéaire)
X_salary = np.random.rand(100, 2)
y_salary = X_salary @ np.array([50000, 10000]) + 30000
salary_model = LinearRegression().fit(X_salary, y_salary)
with open("models/salary_model.pkl", "wb") as f:
    pickle.dump(salary_model, f)

# Modèle fictif pour resume_screen (classification binaire)
X_resume = np.random.rand(100, 3)
y_resume = (X_resume.sum(axis=1) > 1.5).astype(int)
resume_screen_model = LogisticRegression().fit(X_resume, y_resume)
with open("models/resume_screen_model.pkl", "wb") as f:
    pickle.dump(resume_screen_model, f)

# Modèle fictif pour job_fit (classification binaire)
X_job_fit = np.random.rand(100, 4)
y_job_fit = (X_job_fit[:, 0] + X_job_fit[:, 1] > 1).astype(int)
job_fit_model = LogisticRegression().fit(X_job_fit, y_job_fit)
with open("models/job_fit_model.pkl", "wb") as f:
    pickle.dump(job_fit_model, f)

# Modèle fictif pour candidate_priority (régression linéaire)
X_candidate = np.random.rand(100, 2)
y_candidate = X_candidate @ np.array([0.7, 1.2]) + 0.5
candidate_priority_model = LinearRegression().fit(X_candidate, y_candidate)
with open("models/candidate_priority_model.pkl", "wb") as f:
    pickle.dump(candidate_priority_model, f)

print("Modèles fictifs créés dans le dossier models/")
