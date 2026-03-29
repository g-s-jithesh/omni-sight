import { useState, useEffect } from 'react';
import './index.css';

function App() {
  const [appState, setAppState] = useState('idle'); // idle, running, error, analyzing, resolved
  const [metrics, setMetrics] = useState({
    vcdFrameRatio: '0.00%',
    rateLimitStatus: 'Ready',
    threadPollers: 0,
  });

  const runSimulation = () => {
    setAppState('running');
    setMetrics({ vcdFrameRatio: '0.01%', rateLimitStatus: 'Active', threadPollers: 2 });

    // Simulate an error occurring in the code
    setTimeout(() => {
      setAppState('error');
      setMetrics(m => ({ ...m, vcdFrameRatio: '14.50%' })); // Massive screen change trigger
      
      // Simulate debounce rate limiter passing
      setTimeout(() => {
        setAppState('analyzing');
        setMetrics(m => ({ ...m, rateLimitStatus: 'Querying Gemini...' }));
        
        // Simulate API Response arrival
        setTimeout(() => {
            setAppState('resolved');
            setMetrics(m => ({ ...m, rateLimitStatus: 'Cooldown (10s)' }));
            
            // Reset
            setTimeout(() => {
               setAppState('idle');
               setMetrics({ vcdFrameRatio: '0.00%', rateLimitStatus: 'Ready', threadPollers: 0 });
            }, 8000);
        }, 3000);
      }, 1500);
    }, 4000);
  };

  return (
    <div className="demo-container">
      {/* simulated IDE / Game window */}
      <div className="main-screen">
        <div className="editor-header">
          <div className="dot"></div>
          <div className="dot"></div>
          <div className="dot"></div>
        </div>
        
        <div className="editor-content">
          <p># Omni-Sight AI Capture Node</p>
          <p>def listen_to_void():</p>
          <p>    while True:</p>
          <p>        frame = engine.capture_frame()</p>
          <p>        if detector.detect_change(frame):</p>
          <p>            log("Change detected.")</p>
          
          {appState === 'running' && (
            <p>            # Running gracefully...</p>
          )}

          {['error', 'analyzing', 'resolved'].includes(appState) && (
            <span className="error-text">
              Traceback (most recent call last):<br/>
              &nbsp;&nbsp;File "node.py", line 14, in listen_to_void<br/>
              MemoryError: Frame buffer exceeded maximum allocation.
            </span>
          )}
        </div>

        {/* The Glassmorphism Overlay Pill */}
        <div className={`ai-pill ${['analyzing', 'resolved'].includes(appState) ? 'visible' : ''}`}>
           <svg className="ai-pill-icon" viewBox="0 0 24 24">
             {appState === 'analyzing' ? (
                <circle cx="12" cy="12" r="10" strokeDasharray="31.4" strokeDashoffset="10">
                   <animate attributeName="stroke-dashoffset" values="31.4;0" dur="1s" repeatCount="indefinite" />
                </circle>
             ) : (
                <path d="M22 11.08V12a10 10 0 1 1-5.93-9.14" />
             )}
             {appState === 'resolved' && <path d="M22 4L12 14.01l-3-3" />}
           </svg>
           {appState === 'analyzing' ? 'Analyzing structural shift...' : 'Detected MemoryError traceback. Check buffer limits.'}
        </div>
      </div>

      {/* Analytics Panel */}
      <div className="analytics-panel">
        <h2 className="analytics-header">Under the Hood</h2>
        
        <div className="metric-card">
          <div className="metric-label">VCD Frame Diff Ratio</div>
          <div className="metric-value">{metrics.vcdFrameRatio}</div>
          <p style={{color: '#a7abb7', fontSize: '12px'}}>Threshold: 5.00%</p>
        </div>

        <div className="metric-card">
          <div className="metric-label">API Rate Limit Status</div>
          <div style={{ display: 'flex', alignItems: 'center' }}>
            <span className="metric-pulse" style={{ backgroundColor: metrics.rateLimitStatus.includes('Cooldown') ? '#ffbd2e' : 'var(--primary)' }}></span>
            <div className="metric-value" style={{ fontSize: '1.2rem' }}>{metrics.rateLimitStatus}</div>
          </div>
        </div>

        <div className="metric-card">
          <div className="metric-label">Thread Executors</div>
          <div className="metric-value">{metrics.threadPollers} / 3</div>
          <p style={{color: '#a7abb7', fontSize: '12px'}}>No UI freeze footprint.</p>
        </div>

        <button 
           className="btn-simulate"
           onClick={runSimulation}
           disabled={appState !== 'idle'}
           style={{ opacity: appState !== 'idle' ? 0.5 : 1 }}
        >
          {appState === 'idle' ? 'Run Visual Paradigm Simulation' : 'Pipeline Active...'}
        </button>
      </div>
    </div>
  );
}

export default App;
