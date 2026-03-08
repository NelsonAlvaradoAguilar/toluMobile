import { useState } from 'react';
import { useNavigate } from 'react-router-dom';

import { useAuth } from '../hooks/useAuth';

function Login() {
  const { login } = useAuth();
  const navigate = useNavigate();
  const [form, setForm] = useState({ email: '', password: '' });
  const [error, setError] = useState('');

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError('');
    try {
      const me = await login(form.email, form.password);
      if (me.role === 'admin') navigate('/admin');
      else if (me.role === 'driver') navigate('/driver');
      else navigate('/customer');
    } catch (err) {
      setError(err.response?.data?.detail || 'Login failed');
    }
  };

  return (
    <div className="container page">
      <form className="card" onSubmit={handleSubmit} style={{ maxWidth: 460 }}>
        <h2 style={{ marginTop: 0 }}>Login</h2>
        <input placeholder="Email" type="email" value={form.email} onChange={(e) => setForm({ ...form, email: e.target.value })} required style={{ width: '100%', marginBottom: '0.8rem', padding: '0.7rem' }} />
        <input placeholder="Password" type="password" value={form.password} onChange={(e) => setForm({ ...form, password: e.target.value })} required style={{ width: '100%', marginBottom: '0.8rem', padding: '0.7rem' }} />
        {error && <p style={{ color: '#dc2626' }}>{error}</p>}
        <button className="btn btn-primary" type="submit">Login</button>
      </form>
    </div>
  );
}

export default Login;
