# 📄 PDF MASTER – Free PDF Tools

PDF MASTER is a web-based PDF utility application designed to make PDF management simple, fast and convenient. It provides essential PDF processing tools through a clean and user-friendly interface.

## 🚀 Features

PDF MASTER currently supports the following operations:

- **Merge PDF** – Combine multiple PDF files into a single document.
- **Split PDF** – Extract specific pages from a PDF using custom page selections.
- **Images to PDF** – Convert multiple images into a single PDF document.
- **PDF to Images** – Convert PDF pages into images and download them as a ZIP file.
- **Processing History** – Store and retrieve PDF processing history using Firebase Firestore.

## 🛠️ Technologies Used

### Frontend
- HTML5
- CSS3
- JavaScript

### Backend
- Python
- Flask
- Flask-CORS

### Database
- Firebase Cloud Firestore
- Firebase Admin SDK

### PDF Processing Libraries
- PyMuPDF
- Pillow
- pypdf

### Development Tools
- Visual Studio Code
- Git
- GitHub

## 📁 Project Structure

```text
PDF_MASTER/
│
├── backend/
│   ├── outputs/
│   ├── uploads/
│   ├── app.py
│   ├── firebase_database.py
│   ├── firebase-service-account.json
│   ├── pdf_operations.py
│   └── requirements.txt
│
├── frontend/
│   ├── css/
│   │   └── style.css
│   ├── js/
│   │   └── script.js
│   └── index.html
│
├── .gitignore
├── README.md
└── venv/
```

**Note:** The Firebase service account JSON file and virtual environment are excluded from GitHub for security and project management purposes.

## ⚙️ Installation and Setup

Follow these steps to run PDF MASTER locally.

### 1. Clone the Repository

```bash
git clone https://github.com/roysudhan0505/PDF_MASTER.git
```

### 2. Navigate to the Project Directory

```bash
cd PDF_MASTER
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r backend/requirements.txt
```

### 6. Configure Firebase

1. Create a Firebase project.
2. Enable Cloud Firestore.
3. Generate a Firebase Admin SDK service account private key.
4. Place the downloaded JSON file inside the `backend` folder.
5. Rename the file to:

```text
firebase-service-account.json
```

**Important:** Never upload your Firebase service account credentials to GitHub or share them publicly.

### 7. Run the Application

Navigate to the backend folder:

```bash
cd backend
```

Start the Flask application:

```bash
python app.py
```

The backend will start on the local address configured in your Flask application.

Open the frontend using the development setup configured for your project.

## 🗄️ Database

PDF MASTER uses Firebase Cloud Firestore to maintain PDF processing history.

The application stores information such as:

- Operation performed
- Processed filename
- Processing status
- Date and time of processing

## 🔐 Security

- Firebase credentials are excluded from version control.
- Virtual environments are excluded from GitHub.
- Environment configuration files are excluded from version control.
- Uploaded and generated files are excluded from GitHub.

## 🌐 Deployment

Deployment configuration is currently being prepared.

The planned deployment platform is **Vercel**, with GitHub integration for source code management and automatic deployments.

## 👨‍💻 Developer

**Roys Sudhan B.**

Artificial Intelligence and Machine Learning  
MVJ College of Engineering, Bengaluru, Karnataka.

GitHub: https://github.com/roysudhan0505

## 📌 Project Status

**Development completed for the current PDF processing features. Deployment preparation is in progress.**

---

⭐ If you find PDF MASTER useful, consider giving this repository a star!
