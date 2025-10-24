# Portfolio Website

This project is a **full-stack portfolio website** built to showcase projects and provide a contact interface via email. It includes a **frontend built with HTML, CSS, and JavaScript**, and a **backend powered by Flask** for handling contact form submissions.

---

## 🚀 Features

- **Portfolio Highlights**
  - Showcase your programming skills, technologies you know, and other professional experience.
- **Contact Form**
  - Users can send messages via email through a simple form.
- **Responsive Design**
  - Works across desktop, tablet, and mobile devices.
- **Frontend**
  - HTML, CSS, and JavaScript for UI/UX.
- **Backend**
  - Flask handles form submission and email delivery.

---

## 🧠 Technologies Used

- **Frontend:** HTML, CSS, JavaScript
- **Backend:** Python, Flask, Flask-Mail
- **Version Control:** Git, GitHub

---

## ⚙️ Installation & Run

> **Note:** Python 3.x is required. It's recommended to use a virtual environment.

```bash
# Clone the repository
git clone https://github.com/FatemehTayebiSalar/portfolio-website.git

# Navigate to project folder
cd portfolio-website

# Create and activate a virtual environment
python3 -m venv myenv
source myenv/bin/activate  # macOS/Linux
myenv\Scripts\activate     # Windows

# Install dependencies
pip install -r requirements.txt

# Create a .env file in the project root with the following variables
EMAIL_USER=your_email@example.com
EMAIL_PASSWORD=your_password

# Run the application
python3 app.py