import { StrictMode, useEffect, useState } from "react";
import { createRoot } from "react-dom/client";
import {
  BrowserRouter,
  Routes,
  Route,
  Navigate,
  Outlet,
  useNavigate,
} from "react-router-dom";
import Layout from "./components/Layout";
import AuthPage from "./pages/AuthPage";
import Dashboard from "./pages/Dashboard";
import Graph from "./pages/Graph";
import Planner from "./pages/Planner";
import Practice from "./pages/Practice";
import Progress from "./pages/Progress";
import Educator from "./pages/Educator";
import Preferences from "./pages/Preferences";
import "./index.css";
//login imports
import { GoogleOAuthProvider } from "@react-oauth/google"
import { api, getRole, getToken, saveSession } from "./api";
// import { ForgotPassword, ResetPassword } from "./page"; remove comment after these pages are added

function RequireAuth() {
  // null = still checking, true= valid session, false = not logged in
  const [ok, setOk]= useState<boolean | null> (getToken() ? null :false);

  useEffect(() => {
    if (!getToken()) return;
    api("/auth/me").then(
      () => setOk(true),
      () => {
        sessionStorage.clear(); //bad or expired token
        setOk(false);
      },
    );
  }, []);

  if (ok === null) return <p>Loading...</p>;
  return ok ? <Outlet /> : <Navigate to="/login" replace />;
}

const API = "http://127.0.0.1:8000";

function Login() {
  const navigate = useNavigate();
  const finishLogin = (out: { access_token: string; role: string}) => {
    saveSession(out); //sessionStorage:"token" and "role"
    navigate(out.role === "teacher" ? "/educator" : "/", { replace:true });
  };
  return (
    <AuthPage 
      onGoogle={async (credential)=>{
        try{
          const res =await fetch(`${API}/auth/google`,{
            method: "POST",
            headers: {"Content-Type": "application/json"},
            body:JSON.stringify({ credential }),
          });
          const out = await res.json();
          if(!res.ok){
            alert(typeof out.detail === "string" ? out.detail :
              JSON.stringify(out.detail));
          } else {
            finishLogin(out);
          }
        } catch {
          alert(" Cannot reach the backend. Is it running ?");
        }
      }}

      onSubmit={async (_mode, data) => {
        const signingUp = Boolean(data.name);
        try {
          const res = await fetch(`${API}/auth/${signingUp ? "register" : "login"}`, {
            method: "POST",
            headers: signingUp ? { "Content-Type": "application/json" } : undefined,
            body: signingUp
              ? JSON.stringify(data)
              : new URLSearchParams({ username: data.email, password: data.password }),
          });
          const out = await res.json();
          if (!res.ok) {
            alert(typeof out.detail === "string" ? out.detail : JSON.stringify(out.detail));
          } else if (signingUp) {
            alert(out.message);
          } else {
            finishLogin(out);
          }
        } catch {
          alert("Cannot reach the backend. Is it running?");
        }
      }}
    />
  );
}

function VerifyEmail() {
  const [message, setMessage] = useState("Verifying...");
  useEffect(() => {
    const token = new URLSearchParams(window.location.search).get("token");
    fetch(`${API}/auth/verify_email`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ token }),
    })
      .then((r) => r.json())
      .then((out) => setMessage(out.message ?? String(out.detail)))
      .catch(() => setMessage("Cannot reach the backend."));
  }, []);
  return <p>{message} <a href="/login">Go to sign in</a></p>;
}

createRoot(document.getElementById("root")!).render(
  <StrictMode>
    <GoogleOAuthProvider clientId={import.meta.env.VITE_GOOGLE_CLIENT_ID ?? ""}>
      <BrowserRouter>
        <Routes>
          <Route path="verify-email" element={<VerifyEmail />} />
          {/* <Route path= "forgot-password" element={<ForgotPassword />}/>
           <Route path= "reset-password" element={<ResetPassword />}/> */}
          <Route path="login" element={<Login />} />
          <Route element={<RequireAuth />}>
            <Route element={<Layout />}>
              <Route index element={<Dashboard />} />
              <Route path="graph" element={<Graph />} />
              <Route path="planner" element={<Planner />} />
              <Route path="practice" element={<Practice />} />
              <Route path="progress" element={<Progress />} />
              <Route path="educator" element={<Educator />} />
              <Route path="preferences" element={<Preferences />} />
            </Route>
          </Route>
        </Routes>
      </BrowserRouter>
    </GoogleOAuthProvider>
  </StrictMode>,
);
