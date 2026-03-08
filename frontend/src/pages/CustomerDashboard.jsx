import { useEffect, useState } from 'react';

import PromotionCard from '../components/PromotionCard/PromotionCard';
import RideList from '../components/RideList/RideList';
import { useRides } from '../hooks/useRides';
import { getPricing, getPromotions, requestRide } from '../services/rideService';

function CustomerDashboard() {
  const { rides, refreshRides } = useRides();
  const [pricing, setPricing] = useState([]);
  const [promotions, setPromotions] = useState([]);
  const [form, setForm] = useState({ pickup_location: '', dropoff_location: '', pricing_id: '' });

  useEffect(() => {
    getPricing().then(setPricing);
    getPromotions().then(setPromotions);
  }, []);

  const createRide = async (e) => {
    e.preventDefault();
    await requestRide({ ...form, pricing_id: Number(form.pricing_id) });
    setForm({ pickup_location: '', dropoff_location: '', pricing_id: '' });
    refreshRides();
  };

  return (
    <div className="page">
      <div className="grid-2" style={{ marginBottom: '1rem' }}>
        <section className="card">
          <h2 style={{ marginTop: 0 }}>Request Ride</h2>
          <p>Phone: <a href="tel:+10000000000">+1 000 000 0000</a></p>
          <p>WhatsApp: <a href="https://wa.me/10000000000" target="_blank" rel="noreferrer">Message dispatcher</a></p>
          <form onSubmit={createRide}>
            <input placeholder="Pickup" value={form.pickup_location} onChange={(e) => setForm({ ...form, pickup_location: e.target.value })} required style={{ width: '100%', marginBottom: '0.6rem', padding: '0.65rem' }} />
            <input placeholder="Dropoff" value={form.dropoff_location} onChange={(e) => setForm({ ...form, dropoff_location: e.target.value })} required style={{ width: '100%', marginBottom: '0.6rem', padding: '0.65rem' }} />
            <select value={form.pricing_id} onChange={(e) => setForm({ ...form, pricing_id: e.target.value })} required style={{ width: '100%', marginBottom: '0.8rem', padding: '0.65rem' }}>
              <option value="">Select fixed fare</option>
              {pricing.filter((p) => p.active).map((p) => (
                <option key={p.id} value={p.id}>{p.ride_type} - ${p.price}</option>
              ))}
            </select>
            <button className="btn btn-primary" type="submit">Confirm Ride Request</button>
          </form>
        </section>

        <section>
          <h2 style={{ marginTop: 0 }}>Promotions</h2>
          <div style={{ display: 'grid', gap: '0.8rem' }}>
            {promotions.map((promotion) => <PromotionCard key={promotion.id} promotion={promotion} />)}
          </div>
        </section>
      </div>

      <section>
        <h2>Recent Rides</h2>
        <RideList rides={rides.slice(0, 5)} />
      </section>
    </div>
  );
}

export default CustomerDashboard;
