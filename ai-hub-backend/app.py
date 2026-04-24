"""
AI-Flix Backend — Process Control Layer
Manages project lifecycle: launch, stop, status, and log capture.
"""

from flask import Flask, jsonify, request
from flask_cors import CORS
import subprocess
import os
import json
import sys
import signal

app = Flask(__name__)
CORS(app)

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# ── Load Project Registry ──────────────────────────────────────────
registry_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'projects.json')
with open(registry_path, 'r') as f:
    PROJECTS = json.load(f)

# Build lookup map
PROJECT_MAP = {p["id"]: p for p in PROJECTS}

# ── Process Registry ───────────────────────────────────────────────
# Tracks running processes: { project_id: subprocess.Popen }
running_processes = {}


def _get_project_or_404(project_id):
    """Validate project_id against registry. Returns (project_dict, None) or (None, error_response)."""
    project = PROJECT_MAP.get(project_id)
    if not project:
        return None, (jsonify({"error": f"Project '{project_id}' not found in registry"}), 404)
    return project, None


# ── GET /api/projects ──────────────────────────────────────────────
@app.route('/api/projects', methods=['GET'])
def get_projects():
    """Return all projects with their runtime status."""
    enriched = []
    for p in PROJECTS:
        item = dict(p)
        pid = p["id"]
        proc = running_processes.get(pid)
        if proc and proc.poll() is None:
            item["status"] = "running"
        else:
            # Clean up finished processes
            if pid in running_processes:
                del running_processes[pid]
            item["status"] = "idle"
        enriched.append(item)
    return jsonify(enriched)


# ── POST /api/launch/<project_id> ─────────────────────────────────
@app.route('/api/launch/<project_id>', methods=['POST'])
def launch_project(project_id):
    """Launch a project. Prevents duplicate launches."""
    project, err = _get_project_or_404(project_id)
    if err:
        return err

    # Check if already running
    proc = running_processes.get(project_id)
    if proc and proc.poll() is None:
        return jsonify({
            "status": "already_running",
            "message": f"'{project['name']}' is already running (PID {proc.pid})"
        }), 409  # Conflict

    project_path = os.path.join(BASE_DIR, project["folder"])
    script = project["entry_point"]

    # Validate paths
    if not os.path.isdir(project_path):
        return jsonify({"error": f"Project directory not found: {project['folder']}"}), 500

    script_full = os.path.join(project_path, script)
    if not os.path.isfile(script_full):
        return jsonify({"error": f"Entry point not found: {script}"}), 500

    # Check for known issues
    if project.get("missing_model"):
        return jsonify({
            "status": "error",
            "message": f"'{project['name']}' is missing required model files. Please train the model first."
        }), 422

    try:
        # Use sys.executable to ensure the same Python interpreter is used
        proc = subprocess.Popen(
            [sys.executable, script],
            cwd=project_path,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            creationflags=subprocess.CREATE_NEW_PROCESS_GROUP  # Windows: allow graceful termination
        )
        running_processes[project_id] = proc
        print(f"[LAUNCH] {project['name']} started (PID {proc.pid})")
        return jsonify({
            "status": "launched",
            "project_id": project_id,
            "pid": proc.pid,
            "message": f"'{project['name']}' launched successfully"
        })
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500


# ── POST /api/stop/<project_id> ───────────────────────────────────
@app.route('/api/stop/<project_id>', methods=['POST'])
def stop_project(project_id):
    """Gracefully terminate a running project."""
    project, err = _get_project_or_404(project_id)
    if err:
        return err

    proc = running_processes.get(project_id)
    if not proc or proc.poll() is not None:
        # Clean up
        if project_id in running_processes:
            del running_processes[project_id]
        return jsonify({"status": "not_running", "message": f"'{project['name']}' is not running"}), 404

    try:
        # Windows graceful termination
        proc.terminate()
        try:
            proc.wait(timeout=5)
        except subprocess.TimeoutExpired:
            proc.kill()  # Force kill if graceful fails
        del running_processes[project_id]
        print(f"[STOP] {project['name']} terminated")
        return jsonify({"status": "stopped", "message": f"'{project['name']}' has been stopped"})
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500


# ── GET /api/status ────────────────────────────────────────────────
@app.route('/api/status', methods=['GET'])
def get_status():
    """Return the running/idle state of all projects."""
    status = {}
    to_remove = []
    for pid, proc in running_processes.items():
        if proc.poll() is None:
            status[pid] = "running"
        else:
            to_remove.append(pid)
    for pid in to_remove:
        del running_processes[pid]
    
    # All others are idle
    for p in PROJECTS:
        if p["id"] not in status:
            status[p["id"]] = "idle"
    
    active_count = sum(1 for s in status.values() if s == "running")
    return jsonify({"processes": status, "active_count": active_count})


# ── GET /api/logs/<project_id> ─────────────────────────────────────
@app.route('/api/logs/<project_id>', methods=['GET'])
def get_logs(project_id):
    """Return captured stdout/stderr from a running or finished process."""
    project, err = _get_project_or_404(project_id)
    if err:
        return err

    proc = running_processes.get(project_id)
    if not proc:
        return jsonify({"stdout": "", "stderr": "", "status": "no_process"})

    # Non-blocking read (only works after process exits for PIPE)
    if proc.poll() is not None:
        stdout = proc.stdout.read().decode('utf-8', errors='replace') if proc.stdout else ""
        stderr = proc.stderr.read().decode('utf-8', errors='replace') if proc.stderr else ""
        return jsonify({"stdout": stdout[-2000:], "stderr": stderr[-2000:], "status": "exited", "exit_code": proc.returncode})

    return jsonify({"stdout": "", "stderr": "", "status": "running"})


if __name__ == '__main__':
    print(f"[AI-Flix Backend] Loaded {len(PROJECTS)} projects from registry")
    print(f"[AI-Flix Backend] Base directory: {BASE_DIR}")
    app.run(port=5000, debug=True, use_reloader=False)
