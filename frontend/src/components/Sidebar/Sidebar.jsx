import { NavLink } from 'react-router-dom';

function Sidebar({ items }) {
  return (
    <aside className="card" style={{ height: 'fit-content' }}>
      <div style={{ fontWeight: 700, marginBottom: '0.8rem' }}>Navigation</div>
      <div style={{ display: 'grid', gap: '0.5rem' }}>
        {items.map((item) => (
          <NavLink
            key={item.to}
            to={item.to}
            end={item.end}
            style={({ isActive }) => ({
              padding: '0.5rem 0.7rem',
              borderRadius: '8px',
              background: isActive ? '#fff7ed' : 'transparent',
              color: isActive ? '#9a3412' : '#1f2937',
              fontWeight: 600,
            })}
          >
            {item.label}
          </NavLink>
        ))}
      </div>
    </aside>
  );
}

export default Sidebar;
