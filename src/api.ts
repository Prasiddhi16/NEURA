// src/api.ts

const BASE = import.meta.env.VITE_API_URL ?? "http://localhost:8000";

export const getToken = () => sessionStorage.getItem("token");
export const getRole =() => sessionStorage.getItem("role");
export function saveSession( s: {access_token:string; role: string}){
    sessionStorage.setItem("token", s.access_token);
    sessionStorage.setItem("role", s.role);
}

export const logout = () => {
    sessionStorage.clear();
    window.location.assign("/login");
};

//Used for every backend call. Passing a plain object to send JSON
export async function api<T>(path: string, body?: object, method = body ? "POST" : "GET"): Promise<T>{
    const form = body instanceof URLSearchParams;
    const token = getToken();
    const res = await fetch(BASE+path, {
        method, 
        headers:{
            ...(body && !form ? {"Content-Type":"application/json"} : {}),
            ...(token ? { Authorization: `Bearer ${token}` } : {}),
        },
        body: form ? body : body && JSON.stringify(body),
    });
    const data = await res.json().catch(()=>({}));
    if (!res.ok){
        if(res.status === 401 && token) logout(); // session expired
        const d = data.detail;
        throw new Error(typeof d=="string" ? d: (d?.[0]?.msg ?? "Something went wrong"));
    }
    return data as T;
}
