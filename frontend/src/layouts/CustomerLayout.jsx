import { Outlet } from 'react-router-dom';

import Sidebar from '../components/Sidebar/Sidebar';

const items = [
  { to: '/customer', label: 'Dashboard', end: true },
  { to: '/customer/history', label: 'Ride History' },
  { to: '/customer/profile', label: 'Profile' },
];

function CustomerLayout() {
  return (
    <section className="layout">
      <Sidebar items={items} />
      <main>
        <Outlet />
      </main>
    </section>
  );
}

export default CustomerLayout;
