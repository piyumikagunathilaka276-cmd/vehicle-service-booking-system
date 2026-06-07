import { useEffect, useState } from "react";
import type { FormEvent } from "react";
import { useBookingStore } from "./store";

function App() {
  const {
    bookings,
    loading,
    search,
    setSearch,
    fetchBookings,
    searchBookings,
    createBooking,
    archiveBooking,
  } = useBookingStore();

  const [formData, setFormData] = useState({
    booking_reference: "",
    customer_name: "",
    customer_email: "",
    customer_phone: "",
    vehicle_registration_number: "",
    chassis_number: "",
    vehicle_make: "",
    vehicle_model: "",
    manufacturing_year: 2020,
    mileage: 0,
    booking_status: "PENDING",
    booking_date: "",
    remarks: "",
  });

  useEffect(() => {
    fetchBookings();
  }, [fetchBookings]);

  const handleChange = (
    event: React.ChangeEvent<HTMLInputElement | HTMLSelectElement | HTMLTextAreaElement>
  ) => {
    const { name, value } = event.target;

    setFormData({
      ...formData,
      [name]:
        name === "manufacturing_year" || name === "mileage"
          ? Number(value)
          : value,
    });
  };

  const handleSubmit = async (event: FormEvent) => {
    event.preventDefault();

    await createBooking(formData);

    setFormData({
      booking_reference: "",
      customer_name: "",
      customer_email: "",
      customer_phone: "",
      vehicle_registration_number: "",
      chassis_number: "",
      vehicle_make: "",
      vehicle_model: "",
      manufacturing_year: 2020,
      mileage: 0,
      booking_status: "PENDING",
      booking_date: "",
      remarks: "",
    });
  };

  return (
    <div className="min-h-screen bg-gray-100 p-4">
      <div className="mx-auto max-w-6xl">
        <h1 className="mb-6 text-3xl font-bold text-gray-800">
          Vehicle Service Booking System
        </h1>

        <div className="mb-6 rounded-lg bg-white p-4 shadow">
          <h2 className="mb-4 text-xl font-semibold">Create Booking</h2>

          <form onSubmit={handleSubmit} className="grid gap-3 md:grid-cols-2">
            <input className="border p-2" name="booking_reference" placeholder="Booking Reference" value={formData.booking_reference} onChange={handleChange} required />
            <input className="border p-2" name="customer_name" placeholder="Customer Name" value={formData.customer_name} onChange={handleChange} required />
            <input className="border p-2" name="customer_email" placeholder="Customer Email" value={formData.customer_email} onChange={handleChange} required />
            <input className="border p-2" name="customer_phone" placeholder="Customer Phone" value={formData.customer_phone} onChange={handleChange} required />
            <input className="border p-2" name="vehicle_registration_number" placeholder="Vehicle Registration Number" value={formData.vehicle_registration_number} onChange={handleChange} required />
            <input className="border p-2" name="chassis_number" placeholder="Chassis Number" value={formData.chassis_number} onChange={handleChange} required />
            <input className="border p-2" name="vehicle_make" placeholder="Vehicle Make" value={formData.vehicle_make} onChange={handleChange} required />
            <input className="border p-2" name="vehicle_model" placeholder="Vehicle Model" value={formData.vehicle_model} onChange={handleChange} required />
            <input className="border p-2" type="number" name="manufacturing_year" placeholder="Manufacturing Year" value={formData.manufacturing_year} onChange={handleChange} required />
            <input className="border p-2" type="number" name="mileage" placeholder="Mileage" value={formData.mileage} onChange={handleChange} required />

            <select className="border p-2" name="booking_status" value={formData.booking_status} onChange={handleChange}>
              <option value="PENDING">PENDING</option>
              <option value="CONFIRMED">CONFIRMED</option>
              <option value="IN_PROGRESS">IN_PROGRESS</option>
              <option value="COMPLETED">COMPLETED</option>
              <option value="CANCELLED">CANCELLED</option>
            </select>

            <input className="border p-2" type="datetime-local" name="booking_date" value={formData.booking_date} onChange={handleChange} required />

            <textarea className="border p-2 md:col-span-2" name="remarks" placeholder="Remarks" value={formData.remarks} onChange={handleChange} />

            <button className="rounded bg-blue-600 px-4 py-2 text-white md:col-span-2">
              Create Booking
            </button>
          </form>
        </div>

        <div className="mb-6 rounded-lg bg-white p-4 shadow">
          <h2 className="mb-4 text-xl font-semibold">Search Bookings</h2>

          <div className="flex gap-2">
            <input
              className="w-full border p-2"
              placeholder="Search by reference, vehicle number, chassis number, or customer name"
              value={search}
              onChange={(e) => setSearch(e.target.value)}
            />

            <button
              onClick={searchBookings}
              className="rounded bg-gray-800 px-4 py-2 text-white"
            >
              Search
            </button>

            <button
              onClick={fetchBookings}
              className="rounded bg-gray-500 px-4 py-2 text-white"
            >
              Reset
            </button>
          </div>
        </div>

        <div className="rounded-lg bg-white p-4 shadow">
          <h2 className="mb-4 text-xl font-semibold">Active Bookings</h2>

          {loading ? (
            <p>Loading...</p>
          ) : (
            <div className="overflow-x-auto">
              <table className="w-full border text-left">
                <thead className="bg-gray-200">
                  <tr>
                    <th className="border p-2">Reference</th>
                    <th className="border p-2">Customer</th>
                    <th className="border p-2">Vehicle No</th>
                    <th className="border p-2">Make</th>
                    <th className="border p-2">Status</th>
                    <th className="border p-2">Date</th>
                    <th className="border p-2">Action</th>
                  </tr>
                </thead>

                <tbody>
                  {bookings.map((booking) => (
                    <tr key={booking.id}>
                      <td className="border p-2">{booking.booking_reference}</td>
                      <td className="border p-2">{booking.customer_name}</td>
                      <td className="border p-2">{booking.vehicle_registration_number}</td>
                      <td className="border p-2">{booking.vehicle_make}</td>
                      <td className="border p-2">{booking.booking_status}</td>
                      <td className="border p-2">
                        {new Date(booking.booking_date).toLocaleDateString()}
                      </td>
                      <td className="border p-2">
                        <button
                          onClick={() => archiveBooking(booking.id)}
                          className="rounded bg-red-600 px-3 py-1 text-white"
                        >
                          Archive
                        </button>
                      </td>
                    </tr>
                  ))}

                  {bookings.length === 0 && (
                    <tr>
                      <td className="border p-3 text-center" colSpan={7}>
                        No bookings found
                      </td>
                    </tr>
                  )}
                </tbody>
              </table>
            </div>
          )}
        </div>
      </div>
    </div>
  );
}

export default App;