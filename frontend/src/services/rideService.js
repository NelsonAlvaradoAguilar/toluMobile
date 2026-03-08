import api from './api';

export const getRides = async () => (await api.get('/rides')).data;
export const requestRide = async (payload) => (await api.post('/rides/request', payload)).data;
export const acceptRide = async (id) => (await api.patch(`/rides/${id}/accept`)).data;
export const completeRide = async (id) => (await api.patch(`/rides/${id}/complete`)).data;
export const cancelRide = async (id) => (await api.patch(`/rides/${id}/cancel`)).data;
export const getPricing = async () => (await api.get('/pricing')).data;
export const getPromotions = async () => (await api.get('/promotions')).data;
