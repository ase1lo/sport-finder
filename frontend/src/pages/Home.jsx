import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import api from "../api/axios";

export default function Home() {
  const [events, setEvents] = useState([]);
  const [sports, setSports] = useState([]);
  const [activeSport, setActiveSport] = useState(null);
  const [loading, setLoading] = useState(true);

  const loadEvents = async (sportId = null) => {
    setLoading(true);
    try {
      const url = sportId ? `events/?sport=${sportId}` : "events/";
      const res = await api.get(url);
      setEvents(res.data);
    } catch (e) {
      console.error(e);
    }
    setLoading(false);
  };

  useEffect(() => {
    api.get("sports/").then(res => setSports(res.data));
    loadEvents();
  }, []);

  return (
    <div className="container">
      <h1 style={{ marginBottom: 16 }}>🏆 Спортивные мероприятия</h1>

      {/* Фильтры */}
      <div style={{ display: "flex", gap: 10, marginBottom: 24 }}>
        <button
          onClick={() => {
            setActiveSport(null);
            loadEvents();
          }}
          style={{
            padding: "8px 16px",
            background: activeSport === null ? "#111827" : "#e5e7eb",
            color: activeSport === null ? "white" : "#111827",
            borderRadius: 8,
            border: "none"
          }}
        >
          Все
        </button>

        {sports.map(sport => (
          <button
            key={sport.id}
            onClick={() => {
              setActiveSport(sport.id);
              loadEvents(sport.id);
            }}
            style={{
              padding: "8px 16px",
              background: activeSport === sport.id ? "#111827" : "#e5e7eb",
              color: activeSport === sport.id ? "white" : "#111827",
              borderRadius: 8,
              border: "none"
            }}
          >
            {sport.name}
          </button>
        ))}
      </div>

      {/* Список */}
      {loading ? (
        <p>Загрузка...</p>
      ) : events.length === 0 ? (
        <p>Мероприятия не найдены</p>
      ) : (
        <div
          style={{
            display: "grid",
            gridTemplateColumns: "repeat(auto-fill, minmax(280px, 1fr))",
            gap: 20
          }}
        >
          {events.map(event => (
            <div
              key={event.id}
              style={{
                background: "white",
                padding: 16,
                borderRadius: 12,
                boxShadow: "0 10px 20px rgba(0,0,0,0.05)"
              }}
            >
              <h3>{event.title}</h3>
              <p>📍 {event.city}</p>
              <p>📅 {new Date(event.start_time).toLocaleString()}</p>
              <p>💰 {event.price ? `${event.price} ₽` : "Бесплатно"}</p>

              <Link to={`/events/${event.id}`}>
                <button style={{ marginTop: 10 }}>Подробнее</button>
              </Link>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}
