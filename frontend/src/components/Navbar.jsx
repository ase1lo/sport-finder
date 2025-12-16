import { Link } from "react-router-dom";

export default function Navbar() {
  const isAuth = !!localStorage.getItem("access");

  const logout = () => {
    localStorage.clear();
    window.location.href = "/";
  };

  return (
    <header style={{ background: "#111827" }}>
      <div
        style={{
          maxWidth: 1200,
          margin: "0 auto",
          padding: "16px 24px",
          display: "flex",
          alignItems: "center",
          color: "white"
        }}
      >
        <Link to="/" style={{ color: "white", fontWeight: 700 }}>
          SportFinder
        </Link>

        <div style={{ marginLeft: "auto", display: "flex", gap: 16 }}>
          {isAuth ? (
            <>
              <Link to="/events/create" style={{ color: "white" }}>
                Создать
              </Link>
              <button onClick={logout}>Выйти</button>
            </>
          ) : (
            <>
              <Link to="/login" style={{ color: "white" }}>Вход</Link>
              <Link to="/register" style={{ color: "white" }}>Регистрация</Link>
            </>
          )}
        </div>
      </div>
    </header>
  );
}
