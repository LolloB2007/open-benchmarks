cd /app && sed -i 's/(candidate \/ ".git").is_dir()/(candidate \/ ".git").exists()/; s/return {}/return {"approval_minutes": 10}/' runner/project.py
