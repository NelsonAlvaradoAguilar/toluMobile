import { useState } from 'react';
import { useNavigate } from 'react-router-dom';

import { useAuth } from '../hooks/useAuth';

function Register() {
  const { register } = useAuth();
  const navigate = useNavigate();
  const [form, setForm] = useState({ name: '', email: '', phone: '', password: '', role: 'customer' });
  const [error, setError] = useState('');

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError('');
    try {
      await register(form);
      navigate('/login');
    } catch (err) {
      setError(err.response?.data?.detail || 'Registration failed');
    }
  };

  return (
    <div className="container page">
      <form className="card" onSubmit={handleSubmit} style={{ maxWidth: 560 }}>
        <h2 style={{ marginTop: 0 }}>Create account</h2>
        <input placeholder="Full name" value={form.name} onChange={(e) => setForm({ ...form, name: e.target.value })} required style={{ width: '100%', marginBottom: '0.8rem', padding: '0.7rem' }} />
        <input placeholder="Email" type="email" value={form.email} onChange={(e) => setForm({ ...form, email: e.target.value })} required style={{ width: '100%', marginBottom: '0.8rem', padding: '0.7rem' }} />
        <input placeholder="Phone" value={form.phone} onChange={(e) => setForm({ ...form, phone: e.target.value })} required style={{ width: '100%', marginBottom: '0.8rem', padding: '0.7rem' }} />
        <input placeholder="Password" type="password" value={form.password} onChange={(e) => setForm({ ...form, password: e.target.value })} required style={{ width: '100%', marginBottom: '0.8rem', padding: '0.7rem' }} />
        <select value={form.role} onChange={(e) => setForm({ ...form, role: e.target.value })} style={{ width: '100%', marginBottom: '0.8rem', padding: '0.7rem' }}>
          <option value="customer">Customer</option>
          <option value="driver">Driver</option>
        </select>
        {error && <p style={{ color: '#dc2626' }}>{error}</p>}
        <button className="btn btn-primary" type="submit">Register</button>
      </form>
    </div>
  );
}

export default Register;
