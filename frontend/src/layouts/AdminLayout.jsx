import { Outlet } from 'react-router-dom';

import Sidebar from '../components/Sidebar/Sidebar';

const items = [
  { to: '/admin', label: 'Dashboard', end: true },
  { to: '/admin/profile', label: 'Profile' },
];

function AdminLayout() {
  return (
    <section className="layout">
      <Sidebar items={items} />
      <main>
        <Outlet />
      </main>
    </section>
  );
}

export default AdminLayout;
