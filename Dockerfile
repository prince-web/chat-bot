# 1. Start from an official lightweight Python image
FROM python:3.10-slim

# 2. Set the "working directory" inside the container
WORKDIR /app

# 3. Upgrade pip itself first, using no cache
RUN pip install --no-cache-dir --upgrade pip

# 4. Copy ONLY the requirements file first (important for caching later)
COPY requirements.txt .

# 5. Install/Upgrade libraries from requirements.txt, using no pip cache
#    The --upgrade flag forces it to check for newer versions
RUN pip install --no-cache-dir --upgrade -r requirements.txt

# --- DEBUGGING STEP ---
# 6. Show us exactly what version got installed!
RUN pip freeze | grep google-generativeai
# --- END DEBUGGING STEP ---

# 7. Copy the rest of your app's code (app.py)
COPY app.py .

# 8. Set the command to run when the container starts
CMD ["python", "app.py"]