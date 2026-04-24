import React, { useState, useEffect, useRef, useCallback } from 'react';
import axios from 'axios';
import {
  Play, Info, X, Square, Search, Camera, MonitorPlay,
  FolderGit2, Code2, Zap, AlertTriangle
} from 'lucide-react';
import './index.css';

const API = 'http://localhost:5000/api';
const FALLBACK_IMG = 'https://images.unsplash.com/photo-1620712943543-bcc4688e7485?q=80&w=800&auto=format&fit=crop';

const CATEGORIES = [
  'All',
  'Vision & Tracking',
  'OCR & Recognition',
  'Predictive Models',
  'Data & Predictions',
  'Interactive'
];

export default function App() {
  const [projects, setProjects] = useState([]);
  const [selected, setSelected] = useState(null);
  const [toast, setToast] = useState(null);
  const [filter, setFilter] = useState('All');
  const [search, setSearch] = useState('');
  const [searchOpen, setSearchOpen] = useState(false);
  const [scrolled, setScrolled] = useState(false);
  const searchRef = useRef(null);

  // ── Fetch projects (with status) ─────────────────────────────────
  const fetchProjects = useCallback(() => {
    axios.get(`${API}/projects`)
      .then(res => setProjects(res.data))
      .catch(err => console.error('Fetch error:', err));
  }, []);

  useEffect(() => {
    fetchProjects();
    const interval = setInterval(fetchProjects, 3000); // Poll every 3s
    return () => clearInterval(interval);
  }, [fetchProjects]);

  // ── Scroll listener for header ───────────────────────────────────
  useEffect(() => {
    const onScroll = () => setScrolled(window.scrollY > 50);
    window.addEventListener('scroll', onScroll);
    return () => window.removeEventListener('scroll', onScroll);
  }, []);

  // ── Toast helper ─────────────────────────────────────────────────
  const showToast = (msg, type = 'info') => {
    setToast({ msg, type });
    setTimeout(() => setToast(null), 4000);
  };

  // ── Launch project ───────────────────────────────────────────────
  const launch = async (id, name) => {
    try {
      const res = await axios.post(`${API}/launch/${id}`);
      const data = res.data;
      if (data.status === 'launched') {
        showToast(`▶ ${name} launched — check your desktop`, 'success');
      } else {
        showToast(data.message, 'error');
      }
      fetchProjects();
    } catch (err) {
      const msg = err.response?.data?.message || err.message;
      showToast(`✗ ${msg}`, 'error');
    }
  };

  // ── Stop project ─────────────────────────────────────────────────
  const stop = async (id, name) => {
    try {
      await axios.post(`${API}/stop/${id}`);
      showToast(`■ ${name} stopped`, 'info');
      fetchProjects();
    } catch (err) {
      const msg = err.response?.data?.message || err.message;
      showToast(msg, 'error');
    }
  };

  // ── Filtered projects ────────────────────────────────────────────
  const filtered = projects.filter(p => {
    const matchCat = filter === 'All' || p.category === filter;
    const matchSearch = !search ||
      p.name.toLowerCase().includes(search.toLowerCase()) ||
      p.tech.some(t => t.toLowerCase().includes(search.toLowerCase()));
    return matchCat && matchSearch;
  });

  // Group by category
  const grouped = filtered.reduce((acc, p) => {
    if (!acc[p.category]) acc[p.category] = [];
    acc[p.category].push(p);
    return acc;
  }, {});

  const activeCount = projects.filter(p => p.status === 'running').length;
  const featured = projects.find(p => p.id === 'mobilenet-detection') || projects[0];

  return (
    <div>
      {/* ── HEADER ──────────────────────────────────────────────── */}
      <header className={`header ${scrolled ? 'scrolled' : ''}`}>
        <div className="logo">AI-FLIX<span>PORTFOLIO</span></div>
        <div className="header-right">
          <div className={`search-container ${searchOpen ? 'active' : ''}`}>
            <input
              ref={searchRef}
              className="search-input"
              placeholder="Search projects or tech..."
              value={search}
              onChange={e => setSearch(e.target.value)}
            />
            <Search
              size={20}
              className="search-icon"
              onClick={() => {
                setSearchOpen(!searchOpen);
                if (!searchOpen) setTimeout(() => searchRef.current?.focus(), 100);
                else setSearch('');
              }}
            />
          </div>
          <div className="status-pill">
            <div className={`status-dot ${activeCount > 0 ? '' : 'idle'}`} />
            {activeCount > 0 ? `${activeCount} Active` : 'All Idle'}
          </div>
        </div>
      </header>

      {/* ── HERO ────────────────────────────────────────────────── */}
      {featured && !search && filter === 'All' && (
        <section className="hero">
          <div
            className="hero-bg"
            style={{ backgroundImage: `url(/images/${featured.thumbnail}), url(${FALLBACK_IMG})` }}
          />
          <div className="hero-gradient" />
          <div className="hero-content">
            <div className="hero-badge">
              <Zap size={12} /> {featured.category}
            </div>
            <h1>{featured.name}</h1>
            <p className="hero-desc">{featured.description}</p>
            <div className="btn-group">
              {featured.status === 'running' ? (
                <button className="btn btn-stop" onClick={() => stop(featured.id, featured.name)}>
                  <Square size={18} fill="white" /> Stop
                </button>
              ) : (
                <button
                  className={`btn btn-play ${featured.missing_model ? 'btn-disabled' : ''}`}
                  onClick={() => launch(featured.id, featured.name)}
                >
                  <Play size={18} fill="black" /> Launch
                </button>
              )}
              <button className="btn btn-info" onClick={() => setSelected(featured)}>
                <Info size={18} /> More Info
              </button>
            </div>
          </div>
        </section>
      )}

      {/* ── FILTERS ─────────────────────────────────────────────── */}
      <div className="filter-bar" style={search || filter !== 'All' ? { marginTop: 100 } : {}}>
        {CATEGORIES.map(cat => (
          <button
            key={cat}
            className={`filter-chip ${filter === cat ? 'active' : ''}`}
            onClick={() => setFilter(cat)}
          >
            {cat}
          </button>
        ))}
      </div>

      {/* ── ROWS ────────────────────────────────────────────────── */}
      <div className="rows-container">
        {Object.keys(grouped).length === 0 && (
          <div className="empty-state">
            <h3>No projects found</h3>
            <p>Try adjusting your search or filter.</p>
          </div>
        )}

        {Object.entries(grouped).map(([category, items]) => (
          <div className="row" key={category}>
            <div className="row-header">
              <h2 className="row-title">{category}</h2>
              <span className="row-count">{items.length}</span>
            </div>
            <div className="carousel">
              {items.map(project => (
                <div className="card" key={project.id} onClick={() => setSelected(project)}>
                  <img
                    src={`/images/${project.thumbnail}`}
                    alt={project.name}
                    className="card-img"
                    onError={e => { e.target.src = FALLBACK_IMG; }}
                  />
                  <div className={`card-status-dot ${project.status}`} />
                  {project.requires_camera && (
                    <div className="card-camera-badge">
                      <Camera size={10} style={{ display: 'inline', verticalAlign: 'middle', marginRight: 3 }} />
                      CAMERA
                    </div>
                  )}
                  <div className="card-play-icon">
                    {project.status === 'running'
                      ? <Square size={16} fill="white" color="white" />
                      : <Play size={16} fill="white" color="white" />}
                  </div>
                  <div className="card-overlay">
                    <div className="card-name">{project.name}</div>
                    <div className="card-tech">{project.tech.join(' · ')}</div>
                  </div>
                </div>
              ))}
            </div>
          </div>
        ))}
      </div>

      {/* ── MODAL ───────────────────────────────────────────────── */}
      {selected && (
        <div className="modal-backdrop" onClick={() => setSelected(null)}>
          <div className="modal" onClick={e => e.stopPropagation()}>
            <button className="modal-close-btn" onClick={() => setSelected(null)}>
              <X size={20} />
            </button>

            <div className="modal-banner">
              <img
                src={`/images/${selected.thumbnail}`}
                alt={selected.name}
                onError={e => { e.target.src = FALLBACK_IMG; }}
              />
              <div className="modal-banner-gradient" />
              <h2 className="modal-banner-title">{selected.name}</h2>
            </div>

            <div className="modal-body">
              <div className="modal-actions">
                {selected.status === 'running' ? (
                  <button className="btn btn-stop" onClick={() => { stop(selected.id, selected.name); setSelected(null); }}>
                    <Square size={18} fill="white" /> Stop Process
                  </button>
                ) : (
                  <button
                    className={`btn btn-play ${selected.missing_model ? 'btn-disabled' : ''}`}
                    onClick={() => { launch(selected.id, selected.name); setSelected(null); }}
                  >
                    <MonitorPlay size={18} /> Run Executable
                  </button>
                )}

                {selected.is_flask_app && selected.status === 'running' && (
                  <a
                    href={`http://localhost:${selected.port}`}
                    target="_blank"
                    rel="noreferrer"
                    className="btn btn-info"
                  >
                    Open Web UI →
                  </a>
                )}
              </div>

              {selected.missing_model && (
                <div style={{
                  background: 'rgba(229, 9, 20, 0.1)',
                  border: '1px solid rgba(229, 9, 20, 0.3)',
                  borderRadius: 'var(--radius)',
                  padding: '12px 16px',
                  marginBottom: 20,
                  display: 'flex',
                  alignItems: 'center',
                  gap: 10,
                  fontSize: '0.85rem',
                  color: '#ff6b6b'
                }}>
                  <AlertTriangle size={18} />
                  This project is missing required model files. Train the model first before running.
                </div>
              )}

              <div className="modal-grid">
                <div>
                  <p className="modal-desc">{selected.description}</p>
                </div>
                <div>
                  <p className="modal-meta-label">Directory</p>
                  <p className="modal-meta-value">
                    <FolderGit2 size={14} style={{ display: 'inline', marginRight: 6, verticalAlign: 'text-bottom' }} />
                    {selected.folder}
                  </p>

                  <p className="modal-meta-label">Entry Point</p>
                  <p className="modal-meta-value">
                    <Code2 size={14} style={{ display: 'inline', marginRight: 6, verticalAlign: 'text-bottom' }} />
                    {selected.entry_point}
                  </p>

                  <p className="modal-meta-label">Tech Stack</p>
                  <div>
                    {selected.tech.map(t => (
                      <span className="tech-tag" key={t}>{t}</span>
                    ))}
                  </div>

                  {selected.requires_camera && (
                    <>
                      <p className="modal-meta-label" style={{ marginTop: 16 }}>Requirements</p>
                      <p className="modal-meta-value" style={{ color: 'var(--warning)' }}>
                        <Camera size={14} style={{ display: 'inline', marginRight: 6, verticalAlign: 'text-bottom' }} />
                        Webcam Required
                      </p>
                    </>
                  )}
                </div>
              </div>
            </div>
          </div>
        </div>
      )}

      {/* ── TOAST ───────────────────────────────────────────────── */}
      {toast && (
        <div className={`toast toast-${toast.type}`}>
          {toast.msg}
        </div>
      )}
    </div>
  );
}
