import { Outlet } from 'react-router-dom';

import Sidebar from '../components/Sidebar/Sidebar';

const items = [
  { to: '/driver', label: 'Dashboard', end: true },
  { to: '/driver/history', label: 'Ride History' },
  { to: '/driver/profile', label: 'Profile' },
];

function DriverLayout() {
  return (
    <section className="layout">
      <Sidebar items={items} />
      <main>
        <Outlet />
      </main>
    </section>
  );
}

export default DriverLayout;
