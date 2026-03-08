import { useCallback, useEffect, useState } from 'react';

import { getRides } from '../services/rideService';

export function useRides() {
  const [rides, setRides] = useState([]);
  const [loading, setLoading] = useState(true);

  const refreshRides = useCallback(async () => {
    setLoading(true);
    try {
      const data = await getRides();
      setRides(data);
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    refreshRides();
  }, [refreshRides]);

  return { rides, loading, refreshRides };
}
