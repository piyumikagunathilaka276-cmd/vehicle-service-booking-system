import { create } from "zustand";
import api from "./api";

export type Booking = {
  id: string;
  booking_reference: string;
  customer_name: string;
  customer_email: string;
  customer_phone: string;
  vehicle_registration_number: string;
  chassis_number: string;
  vehicle_make: string;
  vehicle_model: string;
  manufacturing_year: number;
  mileage: number;
  booking_status: string;
  booking_date: string;
  remarks?: string;
  is_deleted: boolean;
};

type BookingStore = {
  bookings: Booking[];
  loading: boolean;
  search: string;
  setSearch: (value: string) => void;
  fetchBookings: () => Promise<void>;
  searchBookings: () => Promise<void>;
  createBooking: (data: Omit<Booking, "id" | "is_deleted">) => Promise<void>;
  archiveBooking: (id: string) => Promise<void>;
};

export const useBookingStore = create<BookingStore>((set, get) => ({
  bookings: [],
  loading: false,
  search: "",

  setSearch: (value) => set({ search: value }),

  fetchBookings: async () => {
    set({ loading: true });
    const response = await api.get("/bookings/");
    set({ bookings: response.data, loading: false });
  },

  searchBookings: async () => {
    const searchText = get().search;

    if (!searchText.trim()) {
      await get().fetchBookings();
      return;
    }

    set({ loading: true });
    const response = await api.get(`/bookings/search?q=${searchText}`);
    set({ bookings: response.data, loading: false });
  },

  createBooking: async (data) => {
    await api.post("/bookings/", data);
    await get().fetchBookings();
  },

  archiveBooking: async (id) => {
    await api.patch(`/bookings/${id}/archive`);
    await get().fetchBookings();
  },
}));