# 1️⃣ Use an official Python image
FROM python:3.10-slim

# 2️⃣ Set working directory
WORKDIR /app

# 3️⃣ Copy project files into container
COPY . /app

# 4️⃣ Install dependencies
RUN pip install --no-cache-dir -r requirements.txt


# 5️⃣ Expose the port Flask runs on
EXPOSE 5000

# 6️⃣ Run the Flask app
CMD ["python", "app.py"]
