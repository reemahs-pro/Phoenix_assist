import React, { useState, useEffect, useRef, useCallback } from 'react';
import './index.css';
import phoenixBrand from './assets/phoenix_brand.png';

const App = () => {
  const [logs, setLogs] = useState([]);
  const [listening, setListening] = useState(false);
  const [inputText, setInputText] = useState('');
  const [processing, setProcessing] = useState(false);
  const [lastResult, setLastResult] = useState('');
  const logsContainerRef = useRef(null);
  const prevLogCount = useRef(0);

  const fetchLogs = useCallback(async () => {
    try {
      const res = await fetch('/api/logs');
      const data = await res.json();
      if (data.logs) {
        setLogs(data.logs);
        // Only scroll logs container when new logs arrive
        if (data.logs.length !== prevLogCount.current) {
          prevLogCount.current = data.logs.length;
          if (logsContainerRef.current) {
            logsContainerRef.current.scrollTop = logsContainerRef.current.scrollHeight;
          }
          // Show last result for voice feedback
          if (data.logs.length > 0) {
            setLastResult(data.logs[0].action_result || '');
          }
        }
      }
    } catch (error) {
      console.error('Failed to fetch logs:', error);
    }
  }, []);

  useEffect(() => {
    fetchLogs();
    const interval = setInterval(fetchLogs, 2000);
    return () => clearInterval(interval);
  }, [fetchLogs]);

  const toggleVoice = async () => {
    try {
      const newState = !listening ? 'start' : 'stop';
      const res = await fetch('/api/voice', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ state: newState })
      });
      const data = await res.json();
      setListening(!listening);
      setLastResult(data.status || '');
    } catch (err) {
      console.error(err);
      setLastResult('❌ Could not connect to backend. Is run_phoenix.bat running?');
    }
  };

  const submitTextCommand = async (e) => {
    e.preventDefault();
    if (!inputText.trim()) return;
    const cmd = inputText;
    setInputText('');
    setProcessing(true);
    setLastResult('⏳ Processing: ' + cmd);
    try {
      const res = await fetch('/api/command', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ text: cmd })
      });
      const data = await res.json();
      setLastResult(data.data?.action_result || '✅ Done');
      await fetchLogs();
    } catch (err) {
      setLastResult('❌ Error sending command. Backend may be offline.');
    } finally {
      setProcessing(false);
    }
  };

  return (
    <div className="dashboard-container">
      <div className="glass-panel main-panel">
        <header className="header">
          <div className="logo-section">
            <div className="pulse-dot"></div>
            <h1>Phoenix <span>AI</span></h1>
          </div>
          <div className="status-badge">
            <span className={listening ? 'status active' : 'status offline'}>
              {processing ? '⚙️ PROCESSING' : listening ? '🎤 LISTENING' : 'STANDBY'}
            </span>
          </div>
        </header>

        {/* Result Banner */}
        {lastResult && (
          <div className="result-banner">
            <span>{lastResult}</span>
          </div>
        )}

        <div className="content-grid">
          <div className="left-column">
            <div className="mic-container">
              <button
                className={`mic-btn ${listening ? 'listening' : ''} ${processing ? 'processing' : ''}`}
                onClick={toggleVoice}
                disabled={processing}
              >
                <img src={phoenixBrand} alt="Phoenix AI" className="brand-logo-img" />
                <div className="mic-overlay">
                  <svg xmlns="http://www.w3.org/2000/svg" width="36" height="36" fill="currentColor" viewBox="0 0 24 24">
                    <path d="M12 14c1.66 0 3-1.34 3-3V5c0-1.66-1.34-3-3-3S9 3.34 9 5v6c0 1.66 1.34 3 3 3zm5.91-3c-.49 0-.9.39-.9.88 0 2.76-2.24 5.01-4.99 5.01s-4.99-2.25-4.99-5.01c0-.49-.41-.88-.9-.88s-.89.39-.89.88c0 3.23 2.5 5.89 5.67 6.27v2.46h-2.1c-.5 0-.9.4-.9.9s.4.9.9.9h6.2c.5 0 .9-.4.9-.9s-.4-.9-.9-.9h-2.1v-2.46c3.17-.38 5.67-3.04 5.67-6.27 0-.49-.4-.88-.89-.88z" />
                  </svg>
                </div>
              </button>
              <p className="mic-text">
                {processing ? 'Executing command...' : listening ? '🎤 Speak now — Phoenix is listening...' : 'Tap to activate voice'}
              </p>
            </div>

            <form className="text-input-form" onSubmit={submitTextCommand}>
              <input
                type="text"
                value={inputText}
                onChange={(e) => setInputText(e.target.value)}
                placeholder="Type a command: open notepad, play music..."
                className="command-input"
                disabled={processing}
              />
              <button type="submit" className="submit-btn" disabled={processing}>
                {processing ? '...' : 'Send'}
              </button>
            </form>

            <div className="quick-commands">
              <p className="section-label">Quick Commands</p>
              <div className="quick-grid">
                {['open chrome', 'open notepad', 'play music', 'open whatsapp', 'open calculator', 'take screenshot'].map(cmd => (
                  <button key={cmd} className="quick-btn" onClick={() => setInputText(cmd)}>
                    {cmd}
                  </button>
                ))}
              </div>
            </div>
          </div>

          <div className="right-column glass-panel logs-panel">
            <h3>Activity Core <span className="log-count">{logs.length} logs</span></h3>
            <div className="logs-container" ref={logsContainerRef}>
              {logs.length === 0 ? (
                <div className="empty-logs">System initialized. Awaiting commands.</div>
              ) : (
                logs.map((log) => (
                  <div key={log.id} className={`log-item fade-in ${log.status === 'failed' ? 'log-failed' : 'log-success'}`}>
                    <div className="log-time">{new Date(log.timestamp).toLocaleTimeString()} — <span className="log-source">{log.source}</span></div>
                    <div className="log-command">
                      <strong>You:</strong> {log.command}
                    </div>
                    <div className="log-intent">
                      <span className="badge">{log.intent?.action}</span>
                      {(log.intent?.platform || log.intent?.app) && (
                        <span className="platform">{log.intent?.platform || log.intent?.app}</span>
                      )}
                    </div>
                    <div className="log-result">
                      <strong>Phoenix:</strong> {log.action_result}
                    </div>
                  </div>
                ))
              )}
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

export default App;
