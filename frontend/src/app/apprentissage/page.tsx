"use client";

import { useState } from "react";
import AppNavigation from "@/components/app-navigation";
import { ExternalLink, Loader2 } from "lucide-react";

const API_URL = process.env.NEXT_PUBLIC_API_URL || "http://127.0.0.1:8000";

export default function ApprentissagePage() {
  const [metier, setMetier] = useState("");
  const [duree, setDuree] = useState(30);
  const [plan, setPlan] = useState<Record<string, unknown> | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  async function run(event: React.FormEvent) {
    event.preventDefault();
    setLoading(true);
    setError("");
    setPlan(null);
    try {
      const response = await fetch(`${API_URL}/api/apprentissage?metier=${encodeURIComponent(metier)}&duree=${duree}`);
      if (!response.ok) throw new Error("Ce métier n'a pas été trouvé dans O*NET.");
      setPlan(await response.json());
    } catch (err) {
      setError(err instanceof Error ? err.message : "Erreur de chargement.");
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="min-h-screen">
      <AppNavigation />
      <main className="main-content ml-[260px] p-8">
        <div className="mx-auto max-w-5xl">
          <p className="text-xs font-bold uppercase tracking-[2px] text-emerald-700">Parcours d&apos;apprentissage</p>
          <h1 className="mt-2 text-3xl font-bold text-[#102A43]">Construire une progression vérifiable</h1>
          <form onSubmit={run} className="dashboard-card mt-6 grid gap-4 p-5 md:grid-cols-[1fr_180px_auto]">
            <input required minLength={2} className="rounded-xl border border-slate-200 px-4 py-3" value={metier} onChange={(event) => setMetier(event.target.value)} placeholder="Ex. : Chief Executives" />
            <select className="rounded-xl border border-slate-200 px-4 py-3" value={duree} onChange={(event) => setDuree(Number(event.target.value))}><option value={30}>30 jours</option><option value={60}>60 jours</option><option value={90}>90 jours</option></select>
            <button className="rounded-xl bg-[#087F5B] px-5 py-3 font-bold text-white" type="submit">Générer</button>
          </form>
          {loading && <div className="dashboard-card mt-6 flex items-center gap-3 p-6"><Loader2 className="animate-spin" /> Construction du parcours...</div>}
          {error && <div className="mt-6 rounded-xl border border-red-200 bg-red-50 p-4 text-red-700">{error}</div>}
          {plan && (
            <>
              <div className="mt-6 grid gap-4 md:grid-cols-2">
                {(plan.data as Array<Record<string, unknown>>).map((item) => (
                  <article key={String(item.competence)} className="dashboard-card p-5">
                    <p className="text-xs font-bold uppercase text-emerald-700">Semaine {String(item.semaine)}</p>
                    <h2 className="mt-2 font-bold text-[#102A43]">{String(item.competence)}</h2>
                    <p className="mt-3 text-sm text-slate-600">{String(item.objectif)}</p>
                    <p className="mt-2 text-xs text-slate-500">Importance : {String(item.importance ?? "—")} · Niveau : {String(item.niveau_reference ?? "—")}</p>
                  </article>
                ))}
              </div>
              <div className="mt-6 flex flex-wrap gap-3">
                {(plan.ressources_generiques as Array<Record<string, string>>).map((resource) => (
                  <a key={resource.url} href={resource.url} target="_blank" rel="noreferrer" className="dashboard-card flex items-center gap-2 px-4 py-3 text-sm font-bold text-[#102A43]">{resource.nom}<ExternalLink size={16} /></a>
                ))}
              </div>
            </>
          )}
        </div>
      </main>
    </div>
  );
}
