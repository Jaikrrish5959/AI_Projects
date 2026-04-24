/* ============================================================
   Agni Vision – Frontend Logic
   ============================================================ */

// ── Tab switching ────────────────────────────────────────────
function switchTab(tabName, btn) {
    document.querySelectorAll('.nav-btn').forEach(b => b.classList.remove('active'));
    document.querySelectorAll('.tab-content').forEach(t => t.classList.remove('active'));
    btn.classList.add('active');
    document.getElementById(tabName + '-tab').classList.add('active');

    if (tabName === 'dataset') loadDataset();
}

// ── Dataset info ─────────────────────────────────────────────
function loadDataset() {
    fetch('/dataset_info')
        .then(r => r.json())
        .then(data => {
            const grid = document.getElementById('dataset-grid');
            const bar  = document.getElementById('people-count-bar');
            grid.innerHTML = '';
            if (!data.people || data.people.length === 0) {
                grid.innerHTML = '<p class="muted">No people in dataset yet.</p>';
                return;
            }
            bar.textContent = data.people.length + ' people in dataset';
            data.people.forEach(p => {
                const card = document.createElement('div');
                card.className = 'person-card';
                card.innerHTML = `
                    <div class="person-avatar">👤</div>
                    <div class="person-name">${p.name}</div>
                    <div class="person-count">${p.images} images</div>
                `;
                grid.appendChild(card);
            });
        });
}

// Load bar count on page load
loadDataset();

// ── Retrain ───────────────────────────────────────────────────
function retrainModel() {
    const btn     = document.getElementById('retrain-btn');
    const spinner = document.getElementById('retrain-spinner');
    const label   = document.getElementById('retrain-label');
    const statusEl= document.getElementById('status-text');

    btn.disabled = true;
    spinner.classList.remove('hidden');
    label.textContent = 'Training...';
    statusEl.textContent = 'Retraining model...';

    fetch('/retrain', { method: 'POST' })
        .then(r => r.json())
        .then(data => {
            spinner.classList.add('hidden');
            label.textContent = 'Retrain Model';
            btn.disabled = false;
            statusEl.textContent = `Model Ready – ${data.people} people`;
            loadDataset();
        })
        .catch(() => {
            spinner.classList.add('hidden');
            label.textContent = 'Retrain Model';
            btn.disabled = false;
            statusEl.textContent = 'Retrain failed';
        });
}

// ── Verify / Upload ───────────────────────────────────────────
const dropZone  = document.getElementById('drop-zone');
const fileInput = document.getElementById('file-input');

dropZone.addEventListener('dragover',  e => { e.preventDefault(); dropZone.classList.add('dragover'); });
dropZone.addEventListener('dragleave', () => dropZone.classList.remove('dragover'));
dropZone.addEventListener('drop', e => {
    e.preventDefault();
    dropZone.classList.remove('dragover');
    if (e.dataTransfer.files.length) handleVerifyFile(e.dataTransfer.files[0]);
});
fileInput.addEventListener('change', e => { if (e.target.files.length) handleVerifyFile(e.target.files[0]); });

function handleVerifyFile(file) {
    if (!file.type.startsWith('image/')) return alert('Please upload an image file.');

    // Show preview immediately
    const reader = new FileReader();
    reader.onload = e => { document.getElementById('preview-image').src = e.target.result; };
    reader.readAsDataURL(file);

    const formData = new FormData();
    formData.append('file', file);

    fetch('/upload', { method: 'POST', body: formData })
        .then(r => r.json())
        .then(data => {
            document.getElementById('verify-results').classList.remove('hidden');
            document.getElementById('drop-zone').classList.add('hidden');
            const list = document.getElementById('results-list');
            list.innerHTML = '';

            if (data.faces && data.faces.length > 0) {
                data.faces.forEach(f => {
                    const isUnknown = f.name === 'Unknown';
                    const card = document.createElement('div');
                    card.className = 'result-card';
                    card.innerHTML = `
                        <div class="result-info">
                            <span class="result-name">${isUnknown ? '⚠ Unknown Person' : f.name}</span>
                            <span class="result-label">${isUnknown ? 'Not in dataset' : 'Recognized'}</span>
                        </div>
                        <span class="badge ${isUnknown ? 'unknown' : ''}">
                            ${isUnknown ? 'NO MATCH' : f.confidence + '%'}
                        </span>
                    `;
                    list.appendChild(card);
                });
            } else {
                list.innerHTML = '<div class="result-card"><span>No faces detected in this image.</span></div>';
            }
        })
        .catch(() => alert('Error processing image.'));
}

function resetVerify() {
    document.getElementById('verify-results').classList.add('hidden');
    document.getElementById('drop-zone').classList.remove('hidden');
    document.getElementById('results-list').innerHTML = '';
    document.getElementById('preview-image').src = '';
    fileInput.value = '';
}

// ── Add Person ────────────────────────────────────────────────
const addDropZone  = document.getElementById('add-drop-zone');
const addFileInput = document.getElementById('add-file-input');
let addedFiles = [];

addDropZone.addEventListener('dragover', e => { e.preventDefault(); addDropZone.classList.add('dragover'); });
addDropZone.addEventListener('dragleave', () => addDropZone.classList.remove('dragover'));
addDropZone.addEventListener('drop', e => {
    e.preventDefault();
    addDropZone.classList.remove('dragover');
    addFiles(Array.from(e.dataTransfer.files));
});
addFileInput.addEventListener('change', e => addFiles(Array.from(e.target.files)));

function addFiles(files) {
    const imageFiles = files.filter(f => f.type.startsWith('image/'));
    addedFiles = addedFiles.concat(imageFiles);
    renderPreviews();
}

function renderPreviews() {
    const list = document.getElementById('add-preview-list');
    list.innerHTML = '';
    addedFiles.forEach((f, i) => {
        const reader = new FileReader();
        reader.onload = e => {
            const img = document.createElement('img');
            img.src = e.target.result;
            img.className = 'preview-thumb';
            img.title = f.name;
            list.appendChild(img);
        };
        reader.readAsDataURL(f);
    });
}

function addPerson() {
    const name = document.getElementById('person-name').value.trim();
    if (!name)         return showAddStatus('Please enter a name.', 'error');
    if (!addedFiles.length) return showAddStatus('Please upload at least one photo.', 'error');

    const formData = new FormData();
    formData.append('name', name);
    addedFiles.forEach(f => formData.append('photos', f));

    fetch('/add_person', { method: 'POST', body: formData })
        .then(r => r.json())
        .then(data => {
            if (data.error) {
                showAddStatus(data.error, 'error');
            } else {
                showAddStatus(data.message + ' Click "Retrain Model" in the sidebar to activate.', 'success');
                document.getElementById('person-name').value = '';
                addedFiles = [];
                document.getElementById('add-preview-list').innerHTML = '';
                loadDataset();
            }
        })
        .catch(() => showAddStatus('Server error. Try again.', 'error'));
}

function showAddStatus(msg, type) {
    const el = document.getElementById('add-status');
    el.textContent = msg;
    el.className = 'status-msg ' + type;
    el.classList.remove('hidden');
    setTimeout(() => el.classList.add('hidden'), 6000);
}
