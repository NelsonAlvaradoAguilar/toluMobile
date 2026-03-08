function RideCard({ ride, actions = [] }) {
  return (
    <div className="card">
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
        <strong>Ride #{ride.id}</strong>
        <span className="badge">{ride.status}</span>
      </div>
      <p style={{ marginBottom: '0.3rem' }}><strong>Pickup:</strong> {ride.pickup_location}</p>
      <p style={{ marginTop: 0, marginBottom: '0.3rem' }}><strong>Dropoff:</strong> {ride.dropoff_location}</p>
      <p style={{ marginTop: 0 }}><strong>Price:</strong> ${ride.price}</p>
      {actions.length > 0 && (
        <div className="actions">
          {actions.map((action) => (
            <button
              key={action.label}
              className={action.variant === 'outline' ? 'btn btn-outline' : 'btn btn-primary'}
              onClick={() => action.onClick(ride.id)}
            >
              {action.label}
            </button>
          ))}
        </div>
      )}
    </div>
  );
}

export default RideCard;
