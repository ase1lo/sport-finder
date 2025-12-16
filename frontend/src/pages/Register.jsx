import { useState } from "react";
import api from "../api/axios";

export default function Register() {
  const [username, setUsername] = useState("");
  const [password, setPassword] = useState("");

  const register = async () => {
    await api.post("auth/register/", {
      username,
      password
    });
    window.location.href = "/login";
  };

  return (
    <div className="container">
      <h2>Регистрация</h2>

      <input placeholder="Логин" onChange={e => setUsername(e.target.value)} />
      <input type="password" placeholder="Пароль" onChange={e => setPassword(e.target.value)} />

      <button onClick={register}>Зарегистрироваться</button>
    </div>
  );
}
