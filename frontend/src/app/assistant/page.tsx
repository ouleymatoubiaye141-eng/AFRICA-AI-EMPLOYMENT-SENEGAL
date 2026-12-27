"use client";

import { useState } from "react";
import AppNavigation from "@/components/app-navigation";
import { MessageSquareText, Send } from "lucide-react";

const answers: Record<string, string> = {
  compétences: "Commencez par identifier vos compétences dans la page Compétences, puis comparez leur Importance et leur Niveau aux références O*NET.",
  formation: "Choisissez un métier et utilisez un parcours de 30, 60 ou 90 jours. Fixez un objectif mesurable, une ressource vérifiable et une démonstration pratique.",
  emploi: "Consultez la rubrique Opportunités pour accéder à des portails vérifiables. Le projet n'invente aucune annonce.",
  ia: "Un score d'exposition décrit une transformation potentielle des tâches, pas une probabilité de perdre votre emploi.",
};

export default function AssistantPage() {
  const [question, setQuestion] = useState("");
  const [answer, setAnswer] = useState("");

  function respond(event: React.FormEvent) {
    event.preventDefault();
    const key = Object.keys(answers).find((word) => question.toLowerCase().includes(word));
    setAnswer(key ? answers[key] : "Décrivez votre objectif, votre niveau d'études ou le métier qui vous intéresse pour être orienté vers les sections utiles de la plateforme.");
  }

  return (
    <div className="min-h-screen">
      <AppNavigation />
      <main className="main-content ml-[260px] p-8">
        <div className="mx-auto max-w-4xl">
          <p className="text-xs font-bold uppercase tracking-[2px] text-emerald-700">Assistant intelligent</p>
          <h1 className="mt-2 text-3xl font-bold text-[#102A43]">Besoin d&apos;une orientation ?</h1>
          <div className="dashboard-card mt-6 p-6">
            <div className="mb-5 flex items-center gap-3 border-b border-slate-100 pb-5">
              <div className="rounded-xl bg-emerald-50 p-3 text-emerald-700"><MessageSquareText /></div>
              <p className="text-sm text-slate-600">Assistant pédagogique disponible sans données externes ni clé API.</p>
            </div>
            {answer && <div className="mb-5 rounded-xl bg-slate-50 p-4 leading-7 text-slate-700">{answer}</div>}
            <form onSubmit={respond} className="flex gap-3">
              <input className="flex-1 rounded-xl border border-slate-200 px-4 py-3" value={question} onChange={(event) => setQuestion(event.target.value)} placeholder="Ex. : Comment développer mes compétences ?" required />
              <button className="rounded-xl bg-[#102A43] p-3 text-white" aria-label="Envoyer"><Send size={20} /></button>
            </form>
          </div>
        </div>
      </main>
    </div>
  );
}
