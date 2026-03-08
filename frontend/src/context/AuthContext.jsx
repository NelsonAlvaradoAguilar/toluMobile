import { createContext, useEffect, useMemo, useState } from 'react';

import { fetchMe, login as loginRequest, logout as logoutRequest, register as registerRequest } from '../services/authService';

export const AuthContext = createContext(null);

export function AuthProvider({ children }) {
  const [user, setUser] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const token = localStorage.getItem('access_token');
    if (!token) {
      setLoading(false);
      return;
    }

    fetchMe()
      .then(setUser)
      .catch(() => logoutRequest())
      .finally(() => setLoading(false));
  }, []);

  const value = useMemo(
    () => ({
      user,
      loading,
      isAuthenticated: Boolean(user),
      login: async (email, password) => {
        await loginRequest(email, password);
        const me = await fetchMe();
        setUser(me);
        return me;
      },
      register: async (payload) => {
        await registerRequest(payload);
      },
      logout: () => {
        logoutRequest();
        setUser(null);
      },
    }),
    [user, loading]
  );

  return <AuthContext.Provider value={value}>{children}</AuthContext.Provider>;
}
