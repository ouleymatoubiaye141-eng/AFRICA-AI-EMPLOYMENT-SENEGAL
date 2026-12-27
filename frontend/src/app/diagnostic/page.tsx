"use client";

import { useState } from "react";
import AppNavigation from "@/components/app-navigation";
import { Loader2, Sparkles } from "lucide-react";

const API_URL = (
  process.env.NEXT_PUBLIC_API_URL ||
  (process.env.NODE_ENV === "development" ? "http://127.0.0.1:8000" : "")
).replace(/\/+$/, "");

export default function DiagnosticPage() {
  const [niveau, setNiveau] = useState("");
  const [filiere, setFiliere] = useState("");
  const [competences, setCompetences] = useState("");
  const [experience, setExperience] = useState("");
  const [interets, setInterets] = useState("");
  const [objectif, setObjectif] = useState("");
  const [result, setResult] = useState<Record<string, unknown> | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  async function run(event: React.FormEvent) {
    event.preventDefault();
    setLoading(true);
    setError("");
    setResult(null);
    try {
      if (!API_URL) {
        throw new Error(
          "NEXT_PUBLIC_API_URL n'est pas configurée pour ce déploiement.",
        );
      }

      const response = await fetch(`${API_URL}/api/diagnostic`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          niveau_etudes: niveau,
          filiere,
          competences: competences.split(",").map((item) => item.trim()).filter(Boolean),
          experiences: experience,
          centres_interet: interets.split(",").map((item) => item.trim()).filter(Boolean),
          objectif,
        }),
      });
      if (!response.ok) {
        let detail = "";
        try {
          const body = await response.json();
          detail = typeof body.detail === "string" ? body.detail : "";
        } catch {
          detail = "";
        }
        throw new Error(
          detail
            ? `L'API a répondu HTTP ${response.status} : ${detail}`
            : `L'API a répondu HTTP ${response.status}.`,
        );
      }
      setResult(await response.json());
    } catch (err) {
      if (err instanceof TypeError) {
        setError(
          `Impossible de joindre ${API_URL}/api/diagnostic. Vérifie que le backend V2 est déployé et que son CORS autorise ${window.location.origin}.`,
        );
      } else {
        setError(err instanceof Error ? err.message : "Erreur inconnue du diagnostic.");
      }
    } finally {
      setLoading(false);
    }
  }

  const recommendations = (result?.data || []) as Array<Record<string, unknown>>;

  return (
    <div className="min-h-screen">
      <AppNavigation />
      <main className="main-content ml-[260px] p-8">
        <div className="mx-auto max-w-6xl">
          <p className="text-xs font-bold uppercase tracking-[2px] text-emerald-700">Diagnostic personnalisé</p>
          <h1 className="mt-2 text-3xl font-bold text-[#102A43]">Découvrir mon profil professionnel</h1>
          <form onSubmit={run} className="dashboard-card mt-6 grid gap-4 p-6 md:grid-cols-2">
            <label className="text-sm font-bold">Niveau d&apos;études<input required minLength={2} className="mt-2 w-full rounded-xl border border-slate-200 px-4 py-3 font-normal" value={niveau} onChange={(event) => setNiveau(event.target.value)} /></label>
            <label className="text-sm font-bold">Filière<input required minLength={2} className="mt-2 w-full rounded-xl border border-slate-200 px-4 py-3 font-normal" value={filiere} onChange={(event) => setFiliere(event.target.value)} /></label>
            <label className="text-sm font-bold">Compétences (séparées par des virgules)<input className="mt-2 w-full rounded-xl border border-slate-200 px-4 py-3 font-normal" value={competences} onChange={(event) => setCompetences(event.target.value)} /></label>
            <label className="text-sm font-bold">Centres d&apos;intérêt<input className="mt-2 w-full rounded-xl border border-slate-200 px-4 py-3 font-normal" value={interets} onChange={(event) => setInterets(event.target.value)} /></label>
            <label className="text-sm font-bold md:col-span-2">Expériences<textarea className="mt-2 min-h-20 w-full rounded-xl border border-slate-200 px-4 py-3 font-normal" value={experience} onChange={(event) => setExperience(event.target.value)} /></label>
            <label className="text-sm font-bold md:col-span-2">Objectif professionnel<textarea className="mt-2 min-h-20 w-full rounded-xl border border-slate-200 px-4 py-3 font-normal" value={objectif} onChange={(event) => setObjectif(event.target.value)} /></label>
            <button className="rounded-xl bg-[#087F5B] px-5 py-3 font-bold text-white md:col-span-2" type="submit">Obtenir mes recommandations</button>
          </form>
          {loading && <div className="dashboard-card mt-6 flex items-center gap-3 p-6"><Loader2 className="animate-spin" /> Analyse du profil...</div>}
          {error && <div className="mt-6 rounded-xl border border-red-200 bg-red-50 p-4 text-red-700">{error}</div>}
          {result && (
            <section className="mt-6">
              <p className="mb-4 text-sm text-slate-600">{String(result.avertissement)}</p>
              <div className="grid gap-4 md:grid-cols-2">
                {recommendations.map((item) => (
                  <article key={String(item.Title)} className="dashboard-card p-5">
                    <div className="flex items-start justify-between gap-3"><h2 className="font-bold text-[#102A43]">{String(item.Title)}</h2><Sparkles className="text-emerald-600" size={18} /></div>
                    <p className="mt-3 text-sm text-slate-600">{(item.raisons as string[]).join(" · ")}</p>
                    <p className="mt-3 text-xs text-slate-500">Correspondance calculée : {String(item.score)} / Exposition OIT : {String(item.exposition_moyenne_oit ?? "—")}</p>
                  </article>
                ))}
              </div>
            </section>
          )}
        </div>
      </main>
    </div>
  );
}
