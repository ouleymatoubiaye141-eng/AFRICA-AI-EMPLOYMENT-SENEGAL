"use client";

import { useState } from "react";
import AppNavigation from "@/components/app-navigation";
import { AlertTriangle, Loader2, Sparkles } from "lucide-react";

const API_URL = process.env.NEXT_PUBLIC_API_URL || "http://127.0.0.1:8000";

export default function SimulateurPage() {
  const [metier, setMetier] = useState("");
  const [result, setResult] = useState<Record<string, unknown> | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  async function run(event: React.FormEvent) {
    event.preventDefault();
    setLoading(true);
    setError("");
    setResult(null);
    try {
      const response = await fetch(`${API_URL}/api/simulateur?metier=${encodeURIComponent(metier)}`);
      if (!response.ok) throw new Error("Métier introuvable dans le référentiel d'exposition.");
      setResult(await response.json());
    } catch (err) {
      setError(err instanceof Error ? err.message : "Erreur de chargement.");
    } finally {
      setLoading(false);
    }
  }

  const exposition = result?.exposition as Record<string, unknown> | undefined;

  return (
    <div className="min-h-screen">
      <AppNavigation />
      <main className="main-content ml-[260px] p-8">
        <div className="mx-auto max-w-5xl">
          <p className="text-xs font-bold uppercase tracking-[2px] text-emerald-700">Avenir des métiers</p>
          <h1 className="mt-2 text-3xl font-bold text-[#102A43]">Simulateur d&apos;exposition à l&apos;IA</h1>
          <div className="mt-3 flex gap-3 rounded-xl border border-amber-200 bg-amber-50 p-4 text-sm text-amber-900">
            <AlertTriangle className="shrink-0" size={20} />
            Un score d&apos;exposition ne représente pas une probabilité de perte d&apos;emploi.
          </div>

          <form onSubmit={run} className="dashboard-card mt-6 flex flex-col gap-3 p-5 md:flex-row">
            <input className="flex-1 rounded-xl border border-slate-200 px-4 py-3" value={metier} onChange={(event) => setMetier(event.target.value)} placeholder="Ex. : Data Entry Keyers" minLength={2} required />
            <button className="rounded-xl bg-[#087F5B] px-5 py-3 font-bold text-white" type="submit">Analyser</button>
          </form>

          {loading && <div className="dashboard-card mt-6 flex items-center gap-3 p-6"><Loader2 className="animate-spin" /> Analyse en cours...</div>}
          {error && <div className="mt-6 rounded-xl border border-red-200 bg-red-50 p-4 text-red-700">{error}</div>}
          {result && (
            <div className="mt-6 grid gap-6 md:grid-cols-2">
              <section className="dashboard-card p-6">
                <h2 className="flex items-center gap-2 font-bold"><Sparkles size={20} /> Résultat OIT</h2>
                <p className="mt-4 text-4xl font-bold text-[#087F5B]">{String(exposition?.exposition_moyenne_oit ?? "Non renseigné")}</p>
                <p className="mt-2 text-slate-600">{String(exposition?.categorie_exposition_oit ?? "Catégorie indisponible")}</p>
                <p className="mt-4 text-sm leading-6 text-slate-600">{String(result.interpretation)}</p>
              </section>
              <section className="dashboard-card p-6">
                <h2 className="font-bold">Stratégies d&apos;adaptation</h2>
                <ul className="mt-4 list-disc space-y-2 pl-5 text-slate-600">
                  {(result.strategies as string[]).map((strategy) => <li key={strategy}>{strategy}</li>)}
                </ul>
              </section>
            </div>
          )}
        </div>
      </main>
    </div>
  );
}
