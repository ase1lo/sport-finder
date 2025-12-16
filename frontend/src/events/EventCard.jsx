export default function EventCard({ event }) {
  return (
    <div style={{
      border: "1px solid #ccc",
      padding: "12px",
      marginBottom: "10px",
      borderRadius: "6px"
    }}>
      <h3>{event.title}</h3>
      <p><b>Город:</b> {event.city}</p>
      <p><b>Спорт:</b> {event.sport}</p>
      <p>{event.description}</p>
    </div>
  );
}
