import { Link } from "react-router-dom";

export default function EventCard({ event }) {
  return (
    <div className="container">
      <h3>{event.title}</h3>

      <p>{event.description?.slice(0, 80)}...</p>

      <div className="badges">
        <span className="badge">{event.sport?.name}</span>
        <span className="badge">{event.city}</span>
      </div>

      <p>
        📅 {new Date(event.start_time).toLocaleDateString()}
      </p>

      <p>
        💰 {event.price === "0.00" ? "Бесплатно" : `${event.price} ₽`}
      </p>

      <Link to={`/events/${event.id}`}>
        <button>Подробнее</button>
      </Link>
    </div>
  );
}
