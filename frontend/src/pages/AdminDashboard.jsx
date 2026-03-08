import { useEffect, useState } from 'react';

import StatsCard from '../components/StatsCard/StatsCard';
import api from '../services/api';

function AdminDashboard() {
  const [stats, setStats] = useState(null);
  const [drivers, setDrivers] = useState([]);
  const [rides, setRides] = useState([]);
  const [promotions, setPromotions] = useState([]);
  const [pricing, setPricing] = useState([]);

  const [newPromo, setNewPromo] = useState({ title: '', description: '' });
  const [newPrice, setNewPrice] = useState({ ride_type: '', price: '' });

  const load = async () => {
    const [statsRes, driversRes, ridesRes, promotionsRes, pricingRes] = await Promise.all([
      api.get('/admin/stats'),
      api.get('/admin/drivers'),
      api.get('/admin/rides'),
      api.get('/promotions'),
      api.get('/pricing'),
    ]);
    setStats(statsRes.data);
    setDrivers(driversRes.data);
    setRides(ridesRes.data);
    setPromotions(promotionsRes.data);
    setPricing(pricingRes.data);
  };

  useEffect(() => {
    load();
  }, []);

  const createPromo = async (e) => {
    e.preventDefault();
    await api.post('/promotions', { ...newPromo, active: true });
    setNewPromo({ title: '', description: '' });
    load();
  };

  const createPrice = async (e) => {
    e.preventDefault();
    await api.post('/pricing', { ...newPrice, price: Number(newPrice.price), active: true });
    setNewPrice({ ride_type: '', price: '' });
    load();
  };

  return (
    <div className="page">
      <h2 style={{ marginTop: 0 }}>Admin Control Panel</h2>
      {stats && (
        <div className="grid-3" style={{ marginBottom: '1rem' }}>
          <StatsCard label="Total Rides" value={stats.total_rides} />
          <StatsCard label="Active Drivers" value={stats.active_drivers} />
          <StatsCard label="Revenue Estimate" value={`$${stats.total_revenue_estimate.toFixed(2)}`} />
        </div>
      )}

      <div className="grid-2">
        <section className="card">
          <h3 style={{ marginTop: 0 }}>Driver Management</h3>
          <p>Total driver profiles: {drivers.length}</p>
          <ul>
            {drivers.map((d) => (
              <li key={d.id}>{d.vehicle_number} ({d.status})</li>
            ))}
          </ul>
        </section>

        <section className="card">
          <h3 style={{ marginTop: 0 }}>Ride Monitoring</h3>
          <p>Recent rides: {rides.length}</p>
          <ul>
            {rides.slice(0, 8).map((r) => (
              <li key={r.id}>#{r.id} - {r.status} - ${r.price}</li>
            ))}
          </ul>
        </section>

        <section className="card">
          <h3 style={{ marginTop: 0 }}>Promotions Manager</h3>
          <form onSubmit={createPromo}>
            <input placeholder="Title" value={newPromo.title} onChange={(e) => setNewPromo({ ...newPromo, title: e.target.value })} required style={{ width: '100%', marginBottom: '0.6rem', padding: '0.65rem' }} />
            <textarea placeholder="Description" value={newPromo.description} onChange={(e) => setNewPromo({ ...newPromo, description: e.target.value })} required style={{ width: '100%', marginBottom: '0.6rem', padding: '0.65rem' }} />
            <button className="btn btn-primary" type="submit">Add promotion</button>
          </form>
          <ul>
            {promotions.map((p) => (
              <li key={p.id}>{p.title}</li>
            ))}
          </ul>
        </section>

        <section className="card">
          <h3 style={{ marginTop: 0 }}>Pricing Editor</h3>
          <form onSubmit={createPrice}>
            <input placeholder="Ride type" value={newPrice.ride_type} onChange={(e) => setNewPrice({ ...newPrice, ride_type: e.target.value })} required style={{ width: '100%', marginBottom: '0.6rem', padding: '0.65rem' }} />
            <input placeholder="Price" type="number" step="0.01" value={newPrice.price} onChange={(e) => setNewPrice({ ...newPrice, price: e.target.value })} required style={{ width: '100%', marginBottom: '0.6rem', padding: '0.65rem' }} />
            <button className="btn btn-primary" type="submit">Add pricing</button>
          </form>
          <ul>
            {pricing.map((p) => (
              <li key={p.id}>{p.ride_type} - ${p.price}</li>
            ))}
          </ul>
        </section>
      </div>
    </div>
  );
}

export default AdminDashboard;
