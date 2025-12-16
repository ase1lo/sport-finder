import { useState } from "react";
import api from "../api/axios";

export default function Login() {
  const [username, setUsername] = useState("");
  const [password, setPassword] = useState("");

  const login = async () => {
    const res = await api.post("auth/login/", {
      username,
      password
    });
    localStorage.setItem("access", res.data.access);
    localStorage.setItem("refresh", res.data.refresh);
    window.location.href = "/";
  };

  return (
    <div className="container">
      <h2>Вход</h2>

      <input placeholder="Логин" onChange={e => setUsername(e.target.value)} />
      <input type="password" placeholder="Пароль" onChange={e => setPassword(e.target.value)} />

      <button onClick={login}>Войти</button>
    </div>
  );
}
