import { Link, useNavigate } from 'react-router-dom';

import { useAuth } from '../../hooks/useAuth';

function Navbar() {
  const { user, isAuthenticated, logout } = useAuth();
  const navigate = useNavigate();

  const handleLogout = () => {
    logout();
    navigate('/');
  };

  return (
    <header style={{ background: '#0d1b2a', color: '#fff' }}>
      <div className="container" style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', padding: '0.9rem 0' }}>
        <Link to="/" style={{ fontWeight: 700 }}>TukTukGo</Link>
        <nav style={{ display: 'flex', gap: '1rem', alignItems: 'center' }}>
          {!isAuthenticated && <Link to="/login">Login</Link>}
          {!isAuthenticated && <Link to="/register">Register</Link>}
          {isAuthenticated && <span>{user.name} ({user.role})</span>}
          {isAuthenticated && (
            <button className="btn btn-outline" onClick={handleLogout}>
              Logout
            </button>
          )}
        </nav>
      </div>
    </header>
  );
}

export default Navbar;
