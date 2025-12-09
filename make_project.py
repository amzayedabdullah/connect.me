import os

# Helper to write a file safely
def write(path, content):
    dir_name = os.path.dirname(path)
    if dir_name:  # only create folder if dirname is not empty
        os.makedirs(dir_name, exist_ok=True)

    with open(path, "w", encoding="utf-8") as f:
        f.write(content.strip() + "\n")

# --------------------------
# Backend files
# --------------------------

backend_main = """
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import json
import os

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class Contact(BaseModel):
    name: str
    email: str
    message: str

@app.post("/api/contact")
def save_message(data: Contact):
    entry = data.dict()
    
    if not os.path.exists("messages.json"):
        with open("messages.json", "w") as f:
            json.dump([], f)

    with open("messages.json", "r") as f:
        old = json.load(f)

    old.append(entry)

    with open("messages.json", "w") as f:
        json.dump(old, f, indent=4)

    return {"status": "success", "message": "Message saved!"}
"""

backend_req = """
fastapi
uvicorn[standard]
"""

backend_docker = """
FROM python:3.11-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
"""

# --------------------------
# Frontend files
# --------------------------

frontend_package = """
{
  "name": "frontend",
  "version": "0.0.1",
  "scripts": {
    "dev": "vite",
    "build": "vite build",
    "preview": "vite preview"
  },
  "dependencies": {
    "react": "^18.2.0",
    "react-dom": "^18.2.0"
  },
  "devDependencies": {
    "autoprefixer": "^10.4.16",
    "postcss": "^8.4.33",
    "tailwindcss": "^3.3.5",
    "vite": "^5.0.0"
  }
}
"""

tailwind_config = """
export default {
  content: ["./index.html", "./src/**/*.{js,jsx}"],
  theme: { extend: {} },
  plugins: [],
};
"""

postcss_config = """
export default {
  plugins: {
    tailwindcss: {},
    autoprefixer: {},
  },
};
"""

index_css = """
@tailwind base;
@tailwind components;
@tailwind utilities;
"""

app_jsx = """
import { useState } from "react";

export default function App() {
  const [form, setForm] = useState({ name: "", email: "", message: "" });
  const [status, setStatus] = useState("");

  const send = async () => {
    setStatus("Sending...");

    const res = await fetch("http://localhost:8000/api/contact", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(form),
    });

    const data = await res.json();
    setStatus(data.message);
    setForm({ name: "", email: "", message: "" });
  };

  return (
    <div className="min-h-screen bg-gray-900 text-white flex items-center justify-center p-6">
      <div className="bg-gray-800 p-8 rounded-lg w-full max-w-md shadow-lg">
        <h1 className="text-3xl font-bold mb-4 text-center">Contact Us</h1>

        <input
          type="text"
          placeholder="Name"
          className="w-full p-3 mb-3 text-black rounded"
          value={form.name}
          onChange={(e) => setForm({ ...form, name: e.target.value })}
        />

        <input
          type="email"
          placeholder="Email"
          className="w-full p-3 mb-3 text-black rounded"
          value={form.email}
          onChange={(e) => setForm({ ...form, email: e.target.value })}
        />

        <textarea
          placeholder="Message"
          className="w-full p-3 mb-3 text-black rounded"
          rows="4"
          value={form.message}
          onChange={(e) => setForm({ ...form, message: e.target.value })}
        />

        <button
          onClick={send}
          className="w-full p-3 bg-blue-600 hover:bg-blue-700 rounded font-bold"
        >
          Send Message
        </button>

        {status && <p className="text-center mt-4">{status}</p>}
      </div>
    </div>
  );
}
"""

frontend_docker = """
FROM node:20

WORKDIR /app
COPY package.json ./
RUN npm install
COPY . .
CMD ["npm", "run", "dev", "--", "--host"]
"""

# --------------------------
# docker-compose.yml
# --------------------------

docker_compose = """
version: "3.9"

services:
  backend:
    build: ./backend
    ports:
      - "8000:8000"
    volumes:
      - ./backend/messages.json:/app/messages.json

  frontend:
    build: ./frontend
    ports:
      - "5173:5173"
    environment:
      - CHOKIDAR_USEPOLLING=true
"""

# --------------------------
# Write all files
# --------------------------

write("backend/main.py", backend_main)
write("backend/requirements.txt", backend_req)
write("backend/Dockerfile", backend_docker)

write("frontend/package.json", frontend_package)
write("frontend/tailwind.config.js", tailwind_config)
write("frontend/postcss.config.js", postcss_config)
write("frontend/src/index.css", index_css)
write("frontend/src/App.jsx", app_jsx)
write("frontend/Dockerfile", frontend_docker)

write("docker-compose.yml", docker_compose)

print("✅ Project structure created successfully!")
