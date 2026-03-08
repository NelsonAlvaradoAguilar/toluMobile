import { Link } from 'react-router-dom';

function Home() {
  return (
    <div className="container page">
      <section className="card" style={{ padding: '2rem' }}>
        <h1 style={{ marginTop: 0 }}>TukTuk Ride Hailing Platform</h1>
        <p>
          Coordination-first ride platform for small cities and tourist zones, with fixed pricing and cash payments.
        </p>
        <div className="actions">
          <Link className="btn btn-primary" to="/register">Create account</Link>
          <Link className="btn btn-outline" to="/login">Sign in</Link>
        </div>
      </section>
    </div>
  );
}

export default Home;
