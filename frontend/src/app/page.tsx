"use client";

import { useEffect, useState } from "react";
import {
  Activity,
  ArrowUpRight,
  BriefcaseBusiness,
  ChartNoAxesCombined,
  CircleHelp,
  Database,
  GraduationCap,
  LayoutDashboard,
  Menu,
  Search,
  ShieldCheck,
  Sparkles,
  Users,
} from "lucide-react";

import {
  ResponsiveContainer,
  BarChart,
  Bar,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  PieChart,
  Pie,
  Cell,
} from "recharts";

const API_URL =
  process.env.NEXT_PUBLIC_API_URL || "http://127.0.0.1:8000";

type Row = Record<string, string | number | null | undefined>;


const PROFESSION_TRANSLATIONS: Record<string, string> = {
  "Data Entry Keyers": "Agents de saisie de données",
  "Word Processors and Typists": "Opérateurs de traitement de texte et dactylographes",
  "Credit Authorizers, Checkers, and Clerks": "Agents d'autorisation de crédit, vérificateurs et employés administratifs",
  "Billing and Posting Clerks": "Employés de facturation et de comptabilisation",
  "Brokerage Clerks": "Employés des opérations de courtage",
  "New Accounts Clerks": "Employés chargés de l'ouverture de nouveaux comptes",
  "Loan Interviewers and Clerks": "Agents d'entretien et employés administratifs chargés des dossiers de prêts",
  "Insurance Claims and Policy Processing Clerks": "Agents de traitement des sinistres et des contrats d'assurance",
  "Order Clerks": "Employés chargés du traitement des commandes",
  "Office and Administrative Support Workers, All Other": "Autres employés du soutien administratif et de bureau",
};

function translateProfession(title: unknown) {
  const original = String(title ?? "");
  return PROFESSION_TRANSLATIONS[original] ?? original;
}

function translateCategory(category: unknown) {
  return String(category ?? "—")
    .replace("Exposed: Gradient", "Exposition : gradient")
    .replace("Minimal Exposure", "Exposition minimale")
    .replace("Not Exposed", "Non exposé");
}

const COLORS = [
  "#087F5B",
  "#39A982",
  "#83C9AC",
  "#E4B45B",
  "#D98569",
  "#A9B7C7",
];

function nationalValue(rows: Row[]) {
  const row = rows.find((item) => {
    const dimension = String(item.dimension ?? "").toLowerCase();
    const modalite = String(item.modalite ?? "").toLowerCase();

    return dimension === "national" || modalite === "ensemble";
  });

  if (!row) return null;

  const value = Number(row.valeur ?? row.value);
  return Number.isFinite(value) ? value : null;
}

function percent(value: number | null) {
  return value === null ? "—" : `${value.toFixed(1)} %`;
}

export default function Home() {
  const [emploi, setEmploi] = useState<Row[]>([]);
  const [chomage, setChomage] = useState<Row[]>([]);
  const [neet, setNeet] = useState<Row[]>([]);
  const [exposition, setExposition] = useState<Row[]>([]);
  const [professions, setProfessions] = useState<Row[]>([]);
  const [total, setTotal] = useState(0);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");
  const [search, setSearch] = useState("");
  const [mobileMenu, setMobileMenu] = useState(false);

  useEffect(() => {
    async function loadData() {
      try {
        setLoading(true);
        setError("");

        const routes = [
          "emploi",
          "chomage",
          "neet",
          "exposition",
          "top-professions",
          "professions",
        ];

        const responses = await Promise.all(
          routes.map((route) =>
            fetch(`${API_URL}/api/${route}`, { cache: "no-store" }),
          ),
        );

        const failed = responses.find((response) => !response.ok);
        if (failed) {
          throw new Error(`Erreur API : ${failed.status}`);
        }

        const [
          emploiData,
          chomageData,
          neetData,
          expositionData,
          topData,
          professionData,
        ] = await Promise.all(responses.map((response) => response.json()));

        setEmploi(emploiData);
        setChomage(chomageData);
        setNeet(neetData);
        setExposition(expositionData);
        setProfessions(topData);
        setTotal(professionData.total ?? 0);
      } catch (err) {
        setError(
          err instanceof Error ? err.message : "Erreur de connexion au serveur.",
        );
      } finally {
        setLoading(false);
      }
    }

    loadData();
  }, []);

  const navigation = [
    { label: "Vue générale", icon: LayoutDashboard, href: "#accueil" },
    { label: "Marché de l'emploi", icon: BriefcaseBusiness, href: "#emploi" },
    { label: "Exposition à l'IA", icon: Sparkles, href: "#exposition" },
    { label: "Explorateur des métiers", icon: Search, href: "/explorateur" },
    { label: "Méthodologie", icon: GraduationCap, href: "#methodologie" },
  ];

  const metrics = [
    {
      label: "Taux d'emploi",
      value: percent(nationalValue(emploi)),
      description: "Population en emploi",
      icon: BriefcaseBusiness,
      color: "#087F5B",
      bg: "#E8F5EE",
    },
    {
      label: "Taux de chômage",
      value: percent(nationalValue(chomage)),
      description: "Population active",
      icon: Users,
      color: "#D18A32",
      bg: "#FFF5E6",
    },
    {
      label: "Taux de NEET",
      value: percent(nationalValue(neet)),
      description: "Jeunes ni en emploi ni en formation",
      icon: GraduationCap,
      color: "#7C65B5",
      bg: "#F1EDFA",
    },
    {
      label: "Professions analysées",
      value: total ? total.toLocaleString("fr-FR") : "—",
      description: "Référentiel professionnel",
      icon: Database,
      color: "#3975B8",
      bg: "#EAF2FB",
    },
  ];

  const employmentChart = emploi
    .filter(
      (item) => String(item.dimension).toLowerCase() !== "national",
    )
    .map((item) => ({
      name: String(item.modalite ?? ""),
      value: Number(item.valeur ?? 0),
    }))
    .filter((item) => Number.isFinite(item.value));

  const exposureData = exposition.map((item) => ({
    name: String(item.Categorie ?? "Non renseigné"),
    value: Number(item.Pourcentage ?? 0),
  }));

  const filteredProfessions = professions.filter((item) =>
    String(item.Title ?? "").toLowerCase().includes(search.toLowerCase()),
  );

  return (
    <div className="min-h-screen bg-[#F5F7FB]">
      <aside className="sidebar fixed inset-y-0 left-0 z-30 flex w-[260px] flex-col border-r border-slate-100 bg-white px-5 py-7">
        <a href="#accueil" className="mb-10 flex items-center gap-3">
          <div className="flex h-11 w-11 items-center justify-center rounded-2xl bg-[#102A43] text-white">
            <ChartNoAxesCombined size={23} />
          </div>
          <div>
            <p className="text-[15px] font-extrabold text-[#102A43]">AFRICA AI</p>
            <p className="text-[11px] font-semibold tracking-[2px] text-[#087F5B]">
              EMPLOYMENT
            </p>
          </div>
        </a>

        <p className="mb-3 px-3 text-[10px] font-bold uppercase tracking-[2px] text-slate-400">
          Menu principal
        </p>

        <nav className="flex flex-col gap-2">
          {navigation.map((item, index) => {
            const Icon = item.icon;
            return (
              <a
                key={item.label}
                href={item.href}
                className={`sidebar-link ${index === 0 ? "active" : ""}`}
              >
                <Icon size={18} />
                {item.label}
              </a>
            );
          })}
        </nav>

        <div className="mt-auto rounded-2xl bg-[#102A43] p-5 text-white">
          <div className="mb-3 flex h-9 w-9 items-center justify-center rounded-xl bg-white/10">
            <ShieldCheck size={19} />
          </div>
          <p className="text-sm font-semibold">Données & recherche</p>
          <p className="mt-2 text-xs leading-5 text-slate-300">
            Une plateforme d'analyse statistique consacrée à l'avenir de
            l'emploi au Sénégal.
          </p>
          <p className="mt-4 text-[10px] font-medium uppercase tracking-wider text-emerald-300">
            Sénégal · 2026
          </p>
        </div>
      </aside>

      <main className="main-content ml-[260px] px-9 py-7">
        <header className="mb-9 flex items-center justify-between gap-4">
          <div className="flex items-center gap-3">
            <button
              onClick={() => setMobileMenu(!mobileMenu)}
              className="rounded-xl border border-slate-200 bg-white p-2 md:hidden"
              aria-label="Ouvrir le menu"
            >
              <Menu size={20} />
            </button>
            <div>
              <p className="text-xs font-medium text-slate-400">
                AFRICA AI EMPLOYMENT / SÉNÉGAL
              </p>
              <h1 className="mt-1 text-xl font-bold text-[#102A43]">
                Tableau de bord
              </h1>
            </div>
          </div>

          <div className="flex items-center gap-3">
            <div className="hidden items-center gap-2 rounded-xl border border-slate-200 bg-white px-3 py-2 text-xs text-slate-500 sm:flex">
              <Activity size={15} className="text-[#087F5B]" />
              Analyse statistique
            </div>
            <div className="flex h-10 w-10 items-center justify-center rounded-xl bg-[#E7F3ED] text-sm font-bold text-[#087F5B]">
              SN
            </div>
          </div>
        </header>

        {mobileMenu && (
          <div className="mb-6 rounded-2xl border border-slate-100 bg-white p-3 md:hidden">
            {navigation.map((item) => {
              const Icon = item.icon;
              return (
                <a
                  key={item.label}
                  href={item.href}
                  onClick={() => setMobileMenu(false)}
                  className="sidebar-link"
                >
                  <Icon size={18} />
                  {item.label}
                </a>
              );
            })}
          </div>
        )}

        <section
          id="accueil"
          className="relative mb-7 overflow-hidden rounded-[24px] bg-[#102A43] px-7 py-9 text-white md:px-10 md:py-11"
        >
          <div className="pointer-events-none absolute -right-10 -top-24 h-72 w-72 rounded-full border-[45px] border-white/[0.04]" />
          <div className="pointer-events-none absolute -bottom-32 right-44 h-64 w-64 rounded-full bg-[#087F5B]/20 blur-3xl" />

          <div className="relative z-10 max-w-2xl">
            <div className="mb-5 inline-flex items-center gap-2 rounded-full border border-white/15 bg-white/10 px-3 py-1.5 text-[11px] font-medium text-emerald-200">
              <Sparkles size={13} />
              INTELLIGENCE ARTIFICIELLE & MARCHÉ DU TRAVAIL
            </div>
            <h2 className="text-3xl font-bold leading-tight tracking-tight md:text-[40px]">
              Comprendre l'avenir
              <br />
              <span className="text-emerald-300">de l'emploi au Sénégal.</span>
            </h2>
            <p className="mt-4 max-w-xl text-sm leading-7 text-slate-300">
              Explorez les indicateurs du marché du travail et découvrez
              comment l'intelligence artificielle pourrait transformer les
              métiers et les compétences professionnelles.
            </p>
            <a
              href="#exposition"
              className="mt-7 inline-flex items-center gap-2 rounded-xl bg-[#087F5B] px-5 py-3 text-sm font-semibold text-white transition hover:bg-emerald-600"
            >
              Explorer les analyses
              <ArrowUpRight size={17} />
            </a>
          </div>
        </section>

        {error && (
          <div className="mb-6 rounded-xl border border-red-200 bg-red-50 p-4 text-sm text-red-700">
            <p className="font-semibold">Connexion aux données impossible</p>
            <p className="mt-1">{error}</p>
            <p className="mt-2 text-xs">
              Vérifie que FastAPI fonctionne sur le port 8000.
            </p>
          </div>
        )}

        <div className="mb-5 flex flex-wrap items-end justify-between gap-3">
          <div>
            <p className="text-[11px] font-bold uppercase tracking-[2px] text-[#087F5B]">
              Indicateurs nationaux
            </p>
            <h2 className="mt-1 text-xl font-bold text-[#102A43]">
              La situation de l'emploi
            </h2>
            <p className="mt-1 text-xs text-slate-400">
              Données du deuxième trimestre 2026
            </p>
          </div>
          <span className="rounded-lg bg-white px-3 py-2 text-xs font-medium text-slate-500 shadow-sm">
            Source : ANSD
          </span>
        </div>

        <section id="emploi" className="mb-8 grid grid-cols-1 gap-4 sm:grid-cols-2 xl:grid-cols-4">
          {metrics.map((metric) => {
            const Icon = metric.icon;
            return (
              <article
                key={metric.label}
                className="dashboard-card p-5 transition duration-200 hover:-translate-y-1 hover:shadow-lg"
              >
                <div className="flex items-start justify-between">
                  <div>
                    <p className="text-xs font-medium text-slate-500">{metric.label}</p>
                    <p className="metric-value mt-3 text-3xl font-bold text-[#102A43]">
                      {loading ? "..." : metric.value}
                    </p>
                  </div>
                  <div
                    className="flex h-11 w-11 items-center justify-center rounded-xl"
                    style={{ backgroundColor: metric.bg, color: metric.color }}
                  >
                    <Icon size={21} />
                  </div>
                </div>
                <p className="mt-4 text-[11px] text-slate-400">
                  {metric.description}
                </p>
              </article>
            );
          })}
        </section>

        <section id="exposition" className="mb-8 grid grid-cols-1 gap-5 xl:grid-cols-5">
          <article className="dashboard-card p-5 xl:col-span-3">
            <div className="mb-5">
              <p className="text-[11px] font-bold uppercase tracking-wider text-[#087F5B]">
                Marché du travail
              </p>
              <h3 className="mt-1 text-base font-bold text-[#102A43]">
                Taux d'emploi par groupe
              </h3>
              <p className="mt-1 text-xs text-slate-400">
                Comparaison selon les dimensions disponibles.
              </p>
            </div>

            {loading ? (
              <div className="flex h-[280px] items-center justify-center text-sm text-slate-400">
                Chargement des données...
              </div>
            ) : employmentChart.length ? (
              <ResponsiveContainer width="100%" height={280}>
                <BarChart data={employmentChart} margin={{ top: 10, right: 10, left: -20 }}>
                  <CartesianGrid strokeDasharray="3 3" vertical={false} stroke="#EDF1F5" />
                  <XAxis dataKey="name" tick={{ fontSize: 11, fill: "#718096" }} axisLine={false} tickLine={false} />
                  <YAxis tick={{ fontSize: 11, fill: "#718096" }} axisLine={false} tickLine={false} unit="%" />
                  <Tooltip formatter={(value) => [`${value}%`, "Taux d'emploi"]} />
                  <Bar dataKey="value" fill="#087F5B" radius={[6, 6, 0, 0]} maxBarSize={48} />
                </BarChart>
              </ResponsiveContainer>
            ) : (
              <div className="flex h-[280px] items-center justify-center text-sm text-slate-400">
                Aucune donnée disponible.
              </div>
            )}
          </article>

          <article className="dashboard-card p-5 xl:col-span-2">
            <div className="mb-3">
              <p className="text-[11px] font-bold uppercase tracking-wider text-[#087F5B]">
                Intelligence artificielle
              </p>
              <h3 className="mt-1 text-base font-bold text-[#102A43]">
                Répartition de l'exposition
              </h3>
              <p className="mt-1 text-xs text-slate-400">
                Catégories issues de l'analyse OIT.
              </p>
            </div>

            {loading ? (
              <div className="flex h-[220px] items-center justify-center text-sm text-slate-400">
                Chargement...
              </div>
            ) : exposureData.length ? (
              <>
                <ResponsiveContainer width="100%" height={220}>
                  <PieChart>
                    <Pie
                      data={exposureData}
                      dataKey="value"
                      nameKey="name"
                      cx="50%"
                      cy="50%"
                      innerRadius={57}
                      outerRadius={88}
                      paddingAngle={3}
                    >
                      {exposureData.map((entry, index) => (
                        <Cell key={entry.name} fill={COLORS[index % COLORS.length]} />
                      ))}
                    </Pie>
                    <Tooltip formatter={(value) => [`${value}%`, "Part"]} />
                  </PieChart>
                </ResponsiveContainer>
                <div className="space-y-2">
                  {exposureData.map((item, index) => (
                    <div key={item.name} className="flex items-center justify-between gap-2 text-xs">
                      <span className="flex items-center gap-2 text-slate-500">
                        <span
                          className="h-2.5 w-2.5 rounded-full"
                          style={{ backgroundColor: COLORS[index % COLORS.length] }}
                        />
                        {item.name}
                      </span>
                      <span className="font-semibold text-[#102A43]">
                        {item.value.toFixed(2)} %
                      </span>
                    </div>
                  ))}
                </div>
              </>
            ) : (
              <div className="flex h-[220px] items-center justify-center text-sm text-slate-400">
                Aucune donnée disponible.
              </div>
            )}
          </article>
        </section>

        <section id="professions" className="dashboard-card mb-8 p-5 md:p-6">
          <div className="mb-5 flex flex-wrap items-center justify-between gap-3">
            <div>
              <p className="text-[11px] font-bold uppercase tracking-wider text-[#087F5B]">
                Analyse des professions
              </p>
              <h3 className="mt-1 text-base font-bold text-[#102A43]">
                Professions les plus exposées
              </h3>
              <p className="mt-1 text-xs text-slate-400">
                Classement issu du fichier d'analyse OIT.
              </p>
            </div>
            <div className="flex items-center gap-2 rounded-xl border border-slate-200 px-3 py-2">
              <Search size={15} className="text-slate-400" />
              <input
                value={search}
                onChange={(event) => setSearch(event.target.value)}
                placeholder="Rechercher un métier..."
                className="w-36 bg-transparent text-xs outline-none sm:w-48"
              />
            </div>
          </div>

          <div className="overflow-x-auto">
            <table className="w-full min-w-[540px] text-left text-sm">
              <thead>
                <tr className="border-b border-slate-100 text-[10px] uppercase tracking-wider text-slate-400">
                  <th className="px-3 py-3 font-semibold">Profession (intitulé en français)</th>
                  <th className="px-3 py-3 font-semibold">Code ISCO</th>
                  <th className="px-3 py-3 font-semibold">Score OIT</th>
                  <th className="px-3 py-3 font-semibold">Catégorie</th>
                </tr>
              </thead>
              <tbody>
                {loading ? (
                  <tr>
                    <td colSpan={4} className="px-3 py-8 text-center text-slate-400">
                      Chargement...
                    </td>
                  </tr>
                ) : filteredProfessions.length ? (
                  filteredProfessions.map((profession, index) => (
                    <tr
                      key={`${profession.Title}-${index}`}
                      className="border-b border-slate-50 transition hover:bg-slate-50"
                    >
                      <td className="px-3 py-4 font-semibold text-[#102A43]">
                        {translateProfession(profession.Title)}
                      </td>
                      <td className="px-3 py-4 text-xs text-slate-500">
                        {String(profession.ISCO_08_unique ?? "—")}
                      </td>
                      <td className="px-3 py-4 font-bold text-[#087F5B]">
                        {Number.isFinite(Number(profession.exposition_moyenne_oit))
                          ? Number(profession.exposition_moyenne_oit).toFixed(2)
                          : "—"}
                      </td>
                      <td className="px-3 py-4">
                        <span className="rounded-full bg-[#EAF5F0] px-2.5 py-1 text-[10px] font-semibold text-[#087F5B]">
                          {translateCategory(profession.categorie_exposition_oit)}
                        </span>
                      </td>
                    </tr>
                  ))
                ) : (
                  <tr>
                    <td colSpan={4} className="px-3 py-8 text-center text-slate-400">
                      Aucune profession trouvée.
                    </td>
                  </tr>
                )}
              </tbody>
            </table>
          </div>
        </section>

        <section id="methodologie" className="mb-8 rounded-2xl border border-amber-100 bg-[#FFFBF2] p-5">
          <div className="flex items-start gap-3">
            <div className="rounded-xl bg-amber-100 p-2 text-amber-700">
              <CircleHelp size={20} />
            </div>
            <div>
              <h3 className="text-sm font-bold text-[#76511B]">
                Comment interpréter les résultats ?
              </h3>
              <p className="mt-2 text-xs leading-6 text-[#806B49]">
                L'exposition d'une profession à l'intelligence artificielle ne
                signifie pas nécessairement sa disparition. Elle indique un
                potentiel de transformation des tâches et des compétences.
                Les scores d'exposition ne représentent pas le pourcentage de
                travailleurs qui perdront leur emploi. Les correspondances entre
                les référentiels professionnels internationaux et le contexte
                sénégalais comportent également des limites.
              </p>
            </div>
          </div>
        </section>

        <footer className="flex flex-wrap items-center justify-between gap-3 border-t border-slate-200 py-6 text-[11px] text-slate-400">
          <p>© 2026 AFRICA AI EMPLOYMENT — SÉNÉGAL</p>
          <p className="flex items-center gap-2">
            <ShieldCheck size={14} className="text-[#087F5B]" />
            Plateforme de recherche statistique
          </p>
        </footer>
      </main>
    </div>
  );
}
