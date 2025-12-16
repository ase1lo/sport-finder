import { useEffect, useState } from "react";
import api from "../api/axios";

export default function CreateEvent() {
  const [sports, setSports] = useState([]);

  const [form, setForm] = useState({
    title: "",
    description: "",
    sport: "",
    city: "",
    address: "",
    start_time: "",
    end_time: "",
    capacity: "",
    price: ""
  });

  useEffect(() => {
    api.get("sports/").then(res => setSports(res.data));
  }, []);

  const handleChange = e => {
    setForm({ ...form, [e.target.name]: e.target.value });
  };

  const createEvent = async () => {
    try {
      await api.post("events/", {
        ...form,
        price: form.price || 0,
        is_public: true
      });
      window.location.href = "/";
    } catch (e) {
      console.error(e.response?.data);
      alert("Ошибка создания мероприятия");
    }
  };

  return (
    <div className="container">
      <h2>Создание мероприятия</h2>

      <input name="title" placeholder="Название" onChange={handleChange} />
      <textarea name="description" placeholder="Описание" onChange={handleChange} />

      <select name="sport" onChange={handleChange}>
        <option value="">Вид спорта</option>
        {sports.map(s => (
          <option key={s.id} value={s.id}>{s.name}</option>
        ))}
      </select>

      <input name="city" placeholder="Город" onChange={handleChange} />
      <input name="address" placeholder="Адрес" onChange={handleChange} />

      <label>Начало</label>
      <input type="datetime-local" name="start_time" onChange={handleChange} />

      <label>Окончание</label>
      <input type="datetime-local" name="end_time" onChange={handleChange} />

      <input name="capacity" placeholder="Количество мест" onChange={handleChange} />
      <input name="price" placeholder="Цена (0 — бесплатно)" onChange={handleChange} />

      <button onClick={createEvent}>Создать мероприятие</button>
    </div>
  );
}
