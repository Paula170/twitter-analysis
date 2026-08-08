# Práctica 12

import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import confusion_matrix
from sklearn.metrics import accuracy_score
from sklearn.metrics import precision_score
from sklearn.metrics import recall_score
from sklearn.metrics import f1_score
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np



df = pd.read_excel(f'hola.xlsx')


df_new = df[['Tweets']].copy()

print(len(df_new))
df_new.dropna()
df_new.drop_duplicates()
df_new = df_new[df_new['Tweets'].str.contains("movil", "verded") == True]
print(len(df_new))


df_new['label'] = np.random.randint(2, size=len(df_new))


df_new.to_excel(f'Adios.xlsx', index=False)



data = pd.read_excel(f'Adios.xlsx')
texts = data['Tweets'] 
labels = data['label']


X_train, X_test, Y_train, Y_test = train_test_split(texts, labels, test_size=0.25, random_state=42)



vectorizer = TfidfVectorizer()

X_train_vectorized = vectorizer.fit_transform(X_train)
X_test_vectorized = vectorizer.transform(X_test)


model = LogisticRegression()
print(X_train.shape)
print(X_train_vectorized.shape)
print(Y_train.shape)

model.fit(X_train_vectorized, Y_train)

Y_pred = model.predict(X_test_vectorized)


accuracy = accuracy_score(Y_test, Y_pred)
precision = precision_score(Y_test, Y_pred)
recall = recall_score(Y_test, Y_pred)
f1_score = f1_score(Y_test, Y_pred)


print('Accuracy:', accuracy)
print('Precision:', precision)
print('Recall:', recall)
print('F1-score:', f1_score)


confusion = confusion_matrix(Y_test, Y_pred)


plt.figure(figsize=(8, 6))
sns.heatmap(confusion, annot=True, fmt='d', cmap='Blues')
plt.xlabel('Etiqueta Predicha')
plt.ylabel('Etiqueta Real')
plt.title('Matriz de Confusión')


plt.savefig('Matriz.png',  bbox_inches='tight', dpi=300)
plt.show()
