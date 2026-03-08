import { useAuth } from '../hooks/useAuth';

function Profile() {
  const { user } = useAuth();

  return (
    <div className="page">
      <section className="card" style={{ maxWidth: 520 }}>
        <h2 style={{ marginTop: 0 }}>Profile</h2>
        <p><strong>Name:</strong> {user?.name}</p>
        <p><strong>Email:</strong> {user?.email}</p>
        <p><strong>Phone:</strong> {user?.phone}</p>
        <p><strong>Role:</strong> {user?.role}</p>
      </section>
    </div>
  );
}

export default Profile;
