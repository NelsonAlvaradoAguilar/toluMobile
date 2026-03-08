import RideCard from '../RideCard/RideCard';

function RideList({ rides, actions }) {
  if (!rides.length) {
    return <div className="card">No rides found.</div>;
  }

  return (
    <div style={{ display: 'grid', gap: '0.8rem' }}>
      {rides.map((ride) => (
        <RideCard key={ride.id} ride={ride} actions={actions ? actions(ride) : []} />
      ))}
    </div>
  );
}

export default RideList;
