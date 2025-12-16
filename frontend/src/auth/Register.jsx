import { useState } from "react";
import api from "../api/axios";
import { useNavigate } from "react-router-dom";

export default function Register() {
  const [form, setForm] = useState({
    username: "",
    email: "",
    password: "",
    role: "player",
  });
  const navigate = useNavigate();

  const submit = async (e) => {
    e.preventDefault();
    await api.post("auth/register/", form);
    navigate("/login");
  };

  return (
    <form onSubmit={submit}>
      <h2>Регистрация</h2>
      <input
        placeholder="Username"
        onChange={(e) => setForm({ ...form, username: e.target.value })}
      />
      <input
        placeholder="Email"
        onChange={(e) => setForm({ ...form, email: e.target.value })}
      />
      <input
        placeholder="Password"
        type="password"
        onChange={(e) => setForm({ ...form, password: e.target.value })}
      />

      <select
        onChange={(e) => setForm({ ...form, role: e.target.value })}
      >
        <option value="player">Игрок</option>
        <option value="organizer">Организатор</option>
      </select>

      <button>Создать аккаунт</button>
    </form>
  );
}
