import { useMemo } from 'react';

import RideList from '../components/RideList/RideList';
import StatsCard from '../components/StatsCard/StatsCard';
import { useRides } from '../hooks/useRides';
import { acceptRide, completeRide } from '../services/rideService';

function DriverDashboard() {
  const { rides, refreshRides } = useRides();

  const incoming = useMemo(() => rides.filter((r) => ['pending', 'accepted'].includes(r.status)), [rides]);
  const totalCompleted = useMemo(() => rides.filter((r) => r.status === 'completed').length, [rides]);
  const monthlyEarnings = useMemo(
    () => rides.filter((r) => r.status === 'completed').reduce((sum, ride) => sum + Number(ride.price), 0),
    [rides]
  );

  const handleAccept = async (id) => {
    await acceptRide(id);
    refreshRides();
  };

  const handleComplete = async (id) => {
    await completeRide(id);
    refreshRides();
  };

  return (
    <div className="page">
      <div className="grid-3" style={{ marginBottom: '1rem' }}>
        <StatsCard label="Total Completed" value={totalCompleted} />
        <StatsCard label="Monthly Earnings" value={`$${monthlyEarnings.toFixed(2)}`} />
        <StatsCard label="Incoming Requests" value={incoming.length} />
      </div>

      <h2>Incoming Ride Requests</h2>
      <RideList
        rides={incoming}
        actions={(ride) => [
          ...(ride.status === 'pending' ? [{ label: 'Accept', onClick: handleAccept }] : []),
          ...(ride.status !== 'completed' ? [{ label: 'Complete', onClick: handleComplete }] : []),
        ]}
      />
    </div>
  );
}

export default DriverDashboard;
