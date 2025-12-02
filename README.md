# Titanic Survival Prediction - ML Web Application

A machine learning web application that predicts passenger survival on the Titanic using historical data. Built with Django and scikit-learn.

## 🎯 Project Overview

This project implements a binary classification model to predict whether a passenger would survive the Titanic disaster based on their characteristics. The model is deployed as an interactive web application where users can input passenger details and receive survival predictions with probability scores.

## 🚀 Features

- **Machine Learning Models**: Logistic Regression and KNN classifiers
- **Data Preprocessing**: Handles missing values, feature engineering, and standardization
- **Interactive Web Interface**: User-friendly form with real-time predictions
- **Model Accuracy**: 81.6% accuracy on test set
- **Production-Ready Pipeline**: End-to-end ML pipeline ensuring consistent preprocessing

## 📊 Dataset

- **Source**: Kaggle Titanic Dataset
- **Training Samples**: 891 passengers
- **Features**: Passenger class, sex, age, siblings/spouses, parents/children, ticket fare
- **Target**: Binary classification (Survived: 0 or 1)

## 🛠️ Technologies Used

- **Python 3.13**
- **Django 5.2.3** - Web framework
- **scikit-learn** - Machine learning library
- **pandas** - Data manipulation
- **NumPy** - Numerical computing
- **joblib** - Model serialization
- **Bootstrap 5** - Frontend styling

## 📁 Project Structure

```
Project/
├── titanic/                          # Dataset directory
│   ├── train.csv                     # Training data
│   ├── test.csv                      # Test data
│   └── gender_submission.csv         # Sample submission
├── titanic_site/                     # Django project
│   ├── manage.py
│   ├── predictor/                    # Main app
│   │   ├── ml/                       # ML pipeline
│   │   │   ├── train_pipeline.py     # Training script
│   │   │   ├── model.py              # Model loading/inference
│   │   │   └── titanic_model.pkl     # Trained model
│   │   ├── forms.py                  # Django forms
│   │   ├── views.py                  # View logic
│   │   ├── templates/                # HTML templates
│   │   └── static/                   # Static files (CSS, images)
│   └── titanic_site/                 # Project settings
│       ├── settings.py
│       └── urls.py
├── titanic.ipynb                     # Jupyter notebook (EDA & initial modeling)
├── requirements.txt                  # Python dependencies
└── README.md                         # This file
```

## 🔧 Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Steps

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd Project
   ```

2. **Create virtual environment** (recommended)
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run database migrations**
   ```bash
   cd titanic_site
   python manage.py migrate
   ```

5. **Train the model** (optional - model is already included)
   ```bash
   cd predictor/ml
   python train_pipeline.py
   ```

6. **Start the development server**
   ```bash
   cd titanic_site
   python manage.py runserver
   ```

7. **Access the application**
   - Open your browser and navigate to `http://127.0.0.1:8000/`

## 📈 Model Training

The model can be retrained using the provided pipeline:

```bash
cd titanic_site/predictor/ml
python train_pipeline.py
```

This will:
- Load and preprocess the training data
- Train a Logistic Regression model
- Evaluate on a test set (20% split)
- Save the trained model and metrics

## 🎓 ML Pipeline Details

### Data Preprocessing
- **Missing Value Imputation**: Median for numerical, mode for categorical
- **Feature Engineering**: 
  - FamilySize = SibSp + Parch + 1
  - Alone status (FamilySize == 1)
- **Encoding**: OneHotEncoder for categorical, StandardScaler for numerical

### Model
- **Algorithm**: Logistic Regression
- **Preprocessing**: ColumnTransformer with separate pipelines for numerical and categorical features
- **Evaluation**: Accuracy, Precision, Recall, F1-score

## 📝 Usage

1. Fill in the passenger details:
   - Passenger Class (1st, 2nd, or 3rd)
   - Sex (Male/Female)
   - Age (0-120 years)
   - Siblings/Spouses aboard (0-10)
   - Parents/Children aboard (0-10)
   - Ticket Fare in British pounds (£)

2. Click **Predict** to get the survival prediction

3. View the result with survival probability percentage

4. Use **Clear** to reset the form

## 🎯 Model Performance

- **Accuracy**: 81.6%
- **Precision**: 79.0% (Survived), 82.9% (Not Survived)
- **Recall**: 71.0% (Survived), 88.2% (Not Survived)
- **F1-Score**: 74.8% (Survived), 85.5% (Not Survived)

## 📄 License

This project is open source and available for educational purposes.

## 👤 Author

[Your Name]

## 🙏 Acknowledgments

- Kaggle for providing the Titanic dataset
- scikit-learn and Django communities for excellent documentation


