# Pesticide Information Forecast

A Django-based web application that uses machine learning to predict pesticide information and crop yield forecasts based on historical agricultural data.

## 🚀 Features

- **Machine Learning Prediction**: Uses ensemble methods (Gradient Boosting, KNN, Voting Regressor) to predict pesticide values and crop yields
- **User Management**: Separate interfaces for Remote Users and Service Providers
- **Data Visualization**: Charts and analytics for prediction results
- **Database Integration**: MySQL database for storing user data and predictions
- **Responsive Web Interface**: Modern HTML/CSS templates with interactive elements

## 📋 Prerequisites

Before running this application, make sure you have the following installed:

- **Python 3.7+**
- **Anaconda** (recommended for environment management)
- **MySQL Server** (version 5.7 or higher)
- **Git** (for cloning the repository)

## 🛠️ Installation

### 1. Clone the Repository

```bash
git clone <repository-url>
cd "Pesticide Information Forecast"
```

### 2. Set Up Virtual Environment

```bash
# Using Anaconda (recommended)
conda create -n pesticide_forecast python=3.7
conda activate pesticide_forecast

# Or using virtualenv
python -m venv pesticide_forecast
# On Windows
pesticide_forecast\Scripts\activate
# On Linux/Mac
source pesticide_forecast/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Database Setup

1. **Install MySQL Server** if not already installed
2. **Create Database**:
   ```sql
   CREATE DATABASE Pesticide_Information_Forecast;
   ```
3. **Configure Database Settings** in `Pesticide_Information_Forecast/settings.py`:
   ```python
   DATABASES = {
       'default': {
           'ENGINE': 'django.db.backends.mysql',
           'NAME': 'Pesticide_Information_Forecast',
           'USER': 'root',
           'PASSWORD': 'your_password',
           'HOST': '127.0.0.1',
           'PORT': '3306',
       }
   }
   ```

### 5. Run Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Create Superuser (Optional)

```bash
python manage.py createsuperuser
```

## 🚀 Running the Application

### 1. Start the Development Server

```bash
python manage.py runserver
```

### 2. Access the Application

Open your web browser and navigate to: `http://127.0.0.1:8000/`

## 👥 User Roles

### Service Provider

- **Default Credentials**:
  - Username: `Admin`
  - Password: `Admin`
- **Features**:
  - Train machine learning models
  - View prediction analytics and charts
  - Manage remote users
  - Download predicted datasets

### Remote User

- **Features**:
  - Register and login
  - Upload crop dataset
  - Get pesticide information forecasts
  - View prediction results and accuracy metrics

## 📊 Machine Learning Models

The application uses several machine learning algorithms:

1. **Gradient Boosting Regressor**: Primary model for predictions
2. **K-Nearest Neighbors (KNN)**: For pattern recognition
3. **Voting Regressor**: Ensemble method combining multiple models
4. **Logistic Regression**: For classification tasks

### Model Features

- **Input Parameters**: Area, Item (crop), Year, Rainfall, Temperature
- **Output**: Predicted pesticide values and crop yield forecasts
- **Evaluation Metrics**: Mean Absolute Error (MAE), R² Score

## 📁 Project Structure

```
Pesticide Information Forecast/
├── algo.py                          # Machine learning algorithms
├── pred.py                          # Prediction logic
├── manage.py                        # Django management script
├── requirements.txt                 # Python dependencies
├── cropdatasetfinal.csv            # Training dataset
├── Results.csv                      # Prediction results
├── Database/                        # Database scripts
├── Pesticide_Information_Forecast/  # Main Django project
├── Remote_User/                     # Remote user app
├── Service_Provider/                # Service provider app
├── Template/                        # HTML templates and static files
└── README.md                        # This file
```

## 🔧 Configuration

### Environment Variables

- `SECRET_KEY`: Django secret key (already configured)
- `DEBUG`: Set to `False` for production
- `ALLOWED_HOSTS`: Configure for production deployment

### Database Configuration

Update the database settings in `Pesticide_Information_Forecast/settings.py` with your MySQL credentials.

## 📈 Usage

### For Service Providers:

1. Login with admin credentials
2. Access training and analytics features
3. Monitor prediction accuracy and user activity

### For Remote Users:

1. Register a new account
2. Login to the system
3. Upload crop dataset or use existing data
4. Get pesticide information forecasts
5. View prediction results and accuracy metrics

## 🛡️ Security Considerations

- Change default admin credentials
- Use environment variables for sensitive data
- Enable HTTPS in production
- Regularly update dependencies
- Implement proper user authentication

## 🐛 Troubleshooting

### Common Issues:

1. **Database Connection Error**:

   - Ensure MySQL server is running
   - Verify database credentials in settings.py
   - Check if database exists

2. **Import Errors**:

   - Activate virtual environment
   - Install all requirements: `pip install -r requirements.txt`

3. **Port Already in Use**:
   - Change port: `python manage.py runserver 8001`
   - Or kill existing process
