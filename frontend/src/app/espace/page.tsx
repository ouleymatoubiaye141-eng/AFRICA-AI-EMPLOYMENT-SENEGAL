"use client";

import { useState } from "react";
import AppNavigation from "@/components/app-navigation";
import { Bookmark, UserRound } from "lucide-react";

export default function EspacePage() {
  const [objectif, setObjectif] = useState(() =>
    typeof window === "undefined"
      ? ""
      : localStorage.getItem("africa-ai-objective") || ""
  );

  function save() {
    localStorage.setItem("africa-ai-objective", objectif);
  }

  return (
    <div className="min-h-screen">
      <AppNavigation />
      <main className="main-content ml-[260px] p-8">
        <div className="mx-auto max-w-4xl">
          <p className="text-xs font-bold uppercase tracking-[2px] text-emerald-700">Mon espace</p>
          <h1 className="mt-2 text-3xl font-bold text-[#102A43]">Mon objectif professionnel</h1>
          <div className="dashboard-card mt-6 p-6">
            <label className="mb-3 flex items-center gap-2 font-bold"><UserRound size={20} /> Objectif personnel</label>
            <textarea className="min-h-32 w-full rounded-xl border border-slate-200 p-4" value={objectif} onChange={(event) => setObjectif(event.target.value)} placeholder="Ex. : devenir analyste de données..." />
            <button onClick={save} className="mt-4 flex items-center gap-2 rounded-xl bg-[#087F5B] px-5 py-3 font-bold text-white"><Bookmark size={18} /> Enregistrer sur cet appareil</button>
          </div>
        </div>
      </main>
    </div>
  );
}
