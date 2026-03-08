import RideList from '../components/RideList/RideList';
import { useRides } from '../hooks/useRides';

function RideHistory() {
  const { rides, loading } = useRides();

  if (loading) {
    return <div className="page">Loading rides...</div>;
  }

  return (
    <div className="page">
      <h2 style={{ marginTop: 0 }}>Ride History</h2>
      <RideList rides={rides} />
    </div>
  );
}

export default RideHistory;
