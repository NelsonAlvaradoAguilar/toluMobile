function StatsCard({ label, value }) {
  return (
    <div className="card">
      <div style={{ color: '#6b7280', fontWeight: 600, fontSize: '0.9rem' }}>{label}</div>
      <div style={{ fontSize: '1.4rem', fontWeight: 700, marginTop: '0.3rem' }}>{value}</div>
    </div>
  );
}

export default StatsCard;
