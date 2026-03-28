import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
import pickle

# 1. Load Data
df = pd.read_csv('data/car_data.csv')

# 2. Basic Preprocessing
# Categorical columns ko numbers mein convert karna
df.replace({'Fuel_Type':{'Petrol':0,'Diesel':1,'CNG':2}}, inplace=True)
df.replace({'Seller_Type':{'Dealer':0,'Individual':1}}, inplace=True)
df.replace({'Transmission':{'Manual':0,'Automatic':1}}, inplace=True)

# 3. Features (X) aur Target (y) select karna
X = df[['Year', 'Present_Price', 'Kms_Driven', 'Fuel_Type', 'Seller_Type', 'Transmission', 'Owner']]
y = df['Selling_Price']

# 4. Train Model
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
model = RandomForestRegressor(n_estimators=100)
model.fit(X_train, y_train)

# 5. Save Model
with open('car_model.pkl', 'wb') as f:
    pickle.dump(model, f)

print("✅ Model trained aur 'car_model.pkl' save ho chuka hai!")