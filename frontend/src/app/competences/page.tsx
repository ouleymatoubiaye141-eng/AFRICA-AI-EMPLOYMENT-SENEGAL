"use client";

import { useEffect, useState } from "react";
import AppNavigation from "@/components/app-navigation";
import { BrainCircuit, Loader2, Search } from "lucide-react";

const API_URL = process.env.NEXT_PUBLIC_API_URL || "http://127.0.0.1:8000";

type Skill = { competence: string; importance: number | null; niveau: number | null };

export default function CompetencesPage() {
  const [jobs, setJobs] = useState<string[]>([]);
  const [selected, setSelected] = useState("");
  const [skills, setSkills] = useState<Skill[]>([]);
  const [owned, setOwned] = useState<string[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    fetch(`${API_URL}/api/competences/metiers`)
      .then((response) => {
        if (!response.ok) throw new Error("Liste des métiers indisponible.");
        return response.json();
      })
      .then((result) => setJobs(result.data || []))
      .catch((err) => setError(err.message))
      .finally(() => setLoading(false));
  }, []);

  async function loadSkills(job: string) {
    setSelected(job);
    setError("");
    setLoading(true);
    try {
      const response = await fetch(`${API_URL}/api/competences?metier=${encodeURIComponent(job)}`);
      if (!response.ok) throw new Error("Compétences indisponibles pour ce métier.");
      const result = await response.json();
      setSkills(result.data || []);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Erreur de chargement.");
      setSkills([]);
    } finally {
      setLoading(false);
    }
  }

  function toggleSkill(name: string) {
    setOwned((current) => current.includes(name) ? current.filter((item) => item !== name) : [...current, name]);
  }

  return (
    <div className="min-h-screen">
      <AppNavigation />
      <main className="main-content ml-[260px] p-8">
        <div className="mx-auto max-w-6xl">
          <header className="mb-8">
            <p className="text-xs font-bold uppercase tracking-[2px] text-emerald-700">Analyse des compétences</p>
            <h1 className="mt-2 text-3xl font-bold text-[#102A43]">Comparer mon profil à un métier</h1>
            <p className="mt-2 text-slate-600">Les valeurs ci-dessous proviennent d&apos;O*NET : elles sont une référence internationale, pas une mesure directe du marché sénégalais.</p>
          </header>

          <div className="dashboard-card mb-6 p-5">
            <label className="mb-2 block text-sm font-bold text-[#102A43]">Sélectionner un métier</label>
            <div className="relative">
              <Search className="absolute left-3 top-3 text-slate-400" size={18} />
              <select className="w-full rounded-xl border border-slate-200 py-3 pl-10 pr-4" value={selected} onChange={(event) => loadSkills(event.target.value)}>
                <option value="">Choisir une profession</option>
                {jobs.map((job) => <option key={job} value={job}>{job}</option>)}
              </select>
            </div>
          </div>

          {loading && <div className="dashboard-card flex items-center gap-3 p-6"><Loader2 className="animate-spin" /> Chargement...</div>}
          {error && <div className="rounded-xl border border-amber-200 bg-amber-50 p-4 text-amber-800">{error}</div>}

          {selected && !loading && !error && (
            <div className="dashboard-card overflow-hidden">
              <div className="border-b border-slate-100 p-5">
                <h2 className="flex items-center gap-2 font-bold text-[#102A43]"><BrainCircuit size={20} /> {selected}</h2>
                <p className="mt-1 text-sm text-slate-500">Sélectionnez les compétences que vous maîtrisez déjà.</p>
              </div>
              <div className="divide-y divide-slate-100">
                {skills.map((skill) => {
                  const mastered = owned.includes(skill.competence);
                  return (
                    <button key={skill.competence} type="button" onClick={() => toggleSkill(skill.competence)} className="grid w-full grid-cols-1 gap-3 p-5 text-left hover:bg-slate-50 md:grid-cols-[1fr_180px_180px_130px]">
                      <span className="font-semibold">{skill.competence}</span>
                      <span><span className="text-xs text-slate-500">Importance</span><b className="ml-2">{skill.importance ?? "—"} / 5</b></span>
                      <span><span className="text-xs text-slate-500">Niveau</span><b className="ml-2">{skill.niveau ?? "—"} / 7</b></span>
                      <span className={mastered ? "font-bold text-emerald-700" : "text-slate-500"}>{mastered ? "Déjà maîtrisée" : "À développer"}</span>
                    </button>
                  );
                })}
              </div>
            </div>
          )}
        </div>
      </main>
    </div>
  );
}
