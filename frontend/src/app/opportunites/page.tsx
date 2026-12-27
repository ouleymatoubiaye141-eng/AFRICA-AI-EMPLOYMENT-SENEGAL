"use client";

import { useEffect, useState } from "react";
import AppNavigation from "@/components/app-navigation";
import { ExternalLink, Loader2 } from "lucide-react";

const API_URL = process.env.NEXT_PUBLIC_API_URL || "http://127.0.0.1:8000";

type Source = { nom: string; url: string; type: string };

export default function OpportunitesPage() {
  const [sources, setSources] = useState<Source[]>([]);
  const [message, setMessage] = useState("");
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetch(`${API_URL}/api/opportunites`)
      .then((response) => response.json())
      .then((result) => {
        setSources(result.sources_verifiables || []);
        setMessage(result.message || "");
      })
      .finally(() => setLoading(false));
  }, []);

  return (
    <div className="min-h-screen">
      <AppNavigation />
      <main className="main-content ml-[260px] p-8">
        <div className="mx-auto max-w-5xl">
          <p className="text-xs font-bold uppercase tracking-[2px] text-emerald-700">Opportunités professionnelles</p>
          <h1 className="mt-2 text-3xl font-bold text-[#102A43]">Emplois, stages et formations</h1>
          {loading ? (
            <div className="dashboard-card mt-6 flex items-center gap-3 p-6"><Loader2 className="animate-spin" /> Chargement...</div>
          ) : (
            <>
              <div className="mt-6 rounded-xl border border-slate-200 bg-white p-5 text-slate-700">{message}</div>
              <div className="mt-6 grid gap-4 md:grid-cols-2">
                {sources.map((source) => (
                  <a key={source.url} href={source.url} target="_blank" rel="noreferrer" className="dashboard-card p-5 transition hover:-translate-y-1">
                    <div className="flex items-start justify-between gap-4">
                      <div><p className="text-xs font-bold uppercase text-emerald-700">{source.type}</p><h2 className="mt-2 font-bold text-[#102A43]">{source.nom}</h2></div>
                      <ExternalLink size={18} className="text-slate-400" />
                    </div>
                  </a>
                ))}
              </div>
            </>
          )}
        </div>
      </main>
    </div>
  );
}
