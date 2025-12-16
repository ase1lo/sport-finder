import { useEffect, useState } from "react";
import { useParams } from "react-router-dom";
import api from "../api/axios";

export default function EventDetail() {
  const { id } = useParams();
  const [event, setEvent] = useState(null);

  useEffect(() => {
    api.get(`events/${id}/`).then(res => setEvent(res.data));
  }, [id]);

  const register = async () => {
    await api.post(`events/${id}/register/`);
    alert("Вы записались на мероприятие");
  };

  if (!event) return <p>Загрузка...</p>;

  return (
    <div className="container">
      <h2>{event.title}</h2>
      <p>{event.description}</p>
      <p>Спорт: {event.sport?.name}</p>

      <button onClick={register}>
        Записаться
      </button>
    </div>
  );
}
