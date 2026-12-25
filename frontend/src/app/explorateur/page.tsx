"use client";

import { useEffect, useMemo, useState } from "react";
import Link from "next/link";
import {
  ArrowLeft,
  Search,
  BriefcaseBusiness,
  Filter,
  ChevronLeft,
  ChevronRight,
  Loader2,
  RefreshCw,
} from "lucide-react";

type Language = "fr" | "en";

type Profession = {
  Title: string;
  "O*NET-SOC Code": string;
  ISCO_08: string | null;
  ISCO_08_unique: string | null;
  exposition_moyenne_oit: number | null;
  ecart_type_oit: number | null;
  categorie_exposition_oit: string | null;
  statut_correspondance: string | null;
};

type ProfessionTranslation = {
  "O*NET-SOC Code": string;
  Title: string;
  Title_FR: string;
};

const API_URL =
  process.env.NEXT_PUBLIC_API_URL || "http://127.0.0.1:8000";

const CATEGORIES = [
  "Not Exposed",
  "Minimal Exposure",
  "Exposed: Gradient 1",
  "Exposed: Gradient 2",
  "Exposed: Gradient 3",
  "Exposed: Gradient 4",
];

const TEXTS = {
  fr: {
    backHome: "Retour à l'accueil",
    title: "Explorateur des métiers",
    subtitle: "Explorez les professions et leur exposition potentielle à l'IA.",
    introductionLabel: "Analyse des professions",
    introductionTitle: "Découvrez les métiers face à l'intelligence artificielle",
    introductionDescription:
      "Recherchez une profession, consultez son score moyen d'exposition à l'IA et explorez sa catégorie d'exposition.",
    availableProfessions: "Professions disponibles",
    searchResults: "Résultats de la recherche",
    filters: "Recherche et filtres",
    searchProfession: "Rechercher un métier",
    searchPlaceholder: "Ex. : Saisie de données...",
    category: "Catégorie d'exposition",
    allCategories: "Toutes les catégories",
    score: "Score d'exposition",
    reset: "Réinitialiser les filtres",
    professionList: "Liste des professions",
    dataDescription: "Résultats issus de la base d'analyse des professions.",
    result: "résultat(s)",
    loading: "Chargement des professions...",
    retry: "Réessayer",
    noProfession: "Aucune profession trouvée",
    modifySearch: "Modifiez vos critères de recherche.",
    profession: "Profession",
    onetCode: "Code O*NET",
    iscoCode: "Code ISCO-08",
    oitScore: "Score OIT",
    page: "Page",
    of: "sur",
    methodologyTitle: "À propos des scores d'exposition",
    methodology:
      "L'exposition d'une profession à l'intelligence artificielle ne signifie pas nécessairement sa disparition. Elle indique un potentiel de transformation des tâches et des compétences. Ces résultats constituent des indications d'exposition et non des prévisions certaines de suppression d'emplois au Sénégal.",
    notReported: "Non renseigné",
    categoryTranslations: {
      "Not Exposed": "Non exposé",
      "Minimal Exposure": "Exposition minimale",
      "Exposed: Gradient 1": "Exposition : gradient 1",
      "Exposed: Gradient 2": "Exposition : gradient 2",
      "Exposed: Gradient 3": "Exposition : gradient 3",
      "Exposed: Gradient 4": "Exposition : gradient 4",
    },
  },
  en: {
    backHome: "Back to home",
    title: "Occupation Explorer",
    subtitle:
      "Explore occupations and their potential exposure to artificial intelligence.",
    introductionLabel: "Occupational analysis",
    introductionTitle:
      "Discover occupations in the age of artificial intelligence",
    introductionDescription:
      "Search for an occupation, view its average AI exposure score and explore its exposure category.",
    availableProfessions: "Available occupations",
    searchResults: "Search results",
    filters: "Search and filters",
    searchProfession: "Search for an occupation",
    searchPlaceholder: "E.g.: Data Entry...",
    category: "Exposure category",
    allCategories: "All categories",
    score: "Exposure score",
    reset: "Reset filters",
    professionList: "Occupation list",
    dataDescription: "Results from the occupational analysis database.",
    result: "result(s)",
    loading: "Loading occupations...",
    retry: "Try again",
    noProfession: "No occupation found",
    modifySearch: "Modify your search criteria.",
    profession: "Occupation",
    onetCode: "O*NET code",
    iscoCode: "ISCO-08 code",
    oitScore: "ILO score",
    page: "Page",
    of: "of",
    methodologyTitle: "About exposure scores",
    methodology:
      "Exposure of an occupation to artificial intelligence does not necessarily mean that the occupation will disappear. It indicates the potential transformation of tasks and skills. These results are exposure indicators, not certain predictions of job losses in Senegal.",
    notReported: "Not reported",
    categoryTranslations: {
      "Not Exposed": "Not exposed",
      "Minimal Exposure": "Minimal exposure",
      "Exposed: Gradient 1": "Exposure: gradient 1",
      "Exposed: Gradient 2": "Exposure: gradient 2",
      "Exposed: Gradient 3": "Exposure: gradient 3",
      "Exposed: Gradient 4": "Exposure: gradient 4",
    },
  },
};

function getCategoryStyle(category: string | null) {
  if (category === "Not Exposed") {
    return "bg-slate-100 text-slate-700";
  }

  if (category === "Minimal Exposure") {
    return "bg-emerald-100 text-emerald-700";
  }

  if (category?.includes("Gradient 1")) {
    return "bg-yellow-100 text-yellow-800";
  }

  if (category?.includes("Gradient 2")) {
    return "bg-orange-100 text-orange-800";
  }

  if (category?.includes("Gradient 3")) {
    return "bg-rose-100 text-rose-700";
  }

  if (category?.includes("Gradient 4")) {
    return "bg-red-100 text-red-700";
  }

  return "bg-slate-100 text-slate-700";
}

export default function ExplorateurPage() {
  const [professions, setProfessions] = useState<Profession[]>([]);
  const [translations, setTranslations] = useState<Record<string, string>>(
    {}
  );

  const [language, setLanguage] = useState<Language>("fr");
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  const [search, setSearch] = useState("");
  const [category, setCategory] = useState("Toutes les catégories");
  const [scoreMin, setScoreMin] = useState(0);
  const [scoreMax, setScoreMax] = useState(1);
  const [currentPage, setCurrentPage] = useState(1);

  const itemsPerPage = 20;
  const t = TEXTS[language];

  async function loadProfessions() {
    try {
      setLoading(true);
      setError("");

      const response = await fetch(`${API_URL}/api/professions`);

      if (!response.ok) {
        throw new Error("Impossible de récupérer les professions.");
      }

      const result = await response.json();
      setProfessions(result.data || []);

      // Chargement des traductions françaises
      try {
        const translationsResponse = await fetch(
          `${API_URL}/api/professions-traductions`
        );

        if (translationsResponse.ok) {
          const translationsData: ProfessionTranslation[] =
            await translationsResponse.json();

          const translationMap: Record<string, string> = {};

          translationsData.forEach((item) => {
            const code = item["O*NET-SOC Code"];
            const titleFr = item.Title_FR?.trim();

            if (code && titleFr) {
              translationMap[code] = titleFr;
            }
          });

          setTranslations(translationMap);
        } else {
          console.warn("Le fichier de traduction n'est pas disponible.");
        }
      } catch (translationError) {
        console.error(
          "Erreur de chargement des traductions :",
          translationError
        );
      }
    } catch (err) {
      setError(
        err instanceof Error ? err.message : "Une erreur est survenue."
      );
    } finally {
      setLoading(false);
    }
  }

  useEffect(() => {
    loadProfessions();
  }, []);

  function getProfessionTitle(profession: Profession) {
    if (language === "fr") {
      return (
        translations[profession["O*NET-SOC Code"]] || profession.Title
      );
    }

    return profession.Title;
  }

  function translateCategory(categoryName: string | null) {
    if (!categoryName) {
      return t.notReported;
    }

    return (
      t.categoryTranslations[
        categoryName as keyof typeof t.categoryTranslations
      ] || categoryName
    );
  }

  const filteredProfessions = useMemo(() => {
    return professions.filter((profession) => {
      const searchText = search.trim().toLowerCase();

      const englishTitle = profession.Title?.toLowerCase() || "";
      const frenchTitle = (
        translations[profession["O*NET-SOC Code"]] || ""
      ).toLowerCase();

      const matchesSearch =
        !searchText ||
        englishTitle.includes(searchText) ||
        frenchTitle.includes(searchText);

      const matchesCategory =
        category === "Toutes les catégories" ||
        profession.categorie_exposition_oit === category;

      const score = Number(profession.exposition_moyenne_oit);

      const matchesScore =
        profession.exposition_moyenne_oit !== null &&
        Number.isFinite(score) &&
        score >= scoreMin &&
        score <= scoreMax;

      return matchesSearch && matchesCategory && matchesScore;
    });
  }, [
    professions,
    translations,
    search,
    category,
    scoreMin,
    scoreMax,
  ]);

  const totalPages = Math.max(
    1,
    Math.ceil(filteredProfessions.length / itemsPerPage)
  );

  const paginatedProfessions = filteredProfessions.slice(
    (currentPage - 1) * itemsPerPage,
    currentPage * itemsPerPage
  );

  useEffect(() => {
    setCurrentPage(1);
  }, [search, category, scoreMin, scoreMax, language]);

  return (
    <main className="min-h-screen bg-[#F4F7FA] text-[#102A43]">
      {/* En-tête */}
      <header className="border-b border-slate-200 bg-white">
        <div className="mx-auto flex max-w-7xl items-center justify-between px-6 py-5">
          <div>
            <Link
              href="/"
              className="mb-3 inline-flex items-center gap-2 text-sm font-medium text-slate-500 transition hover:text-[#087F5B]"
            >
              <ArrowLeft size={17} />
              {t.backHome}
            </Link>

            <h1 className="text-2xl font-bold tracking-tight">{t.title}</h1>

            <p className="mt-1 text-sm text-slate-500">{t.subtitle}</p>
          </div>

          <div className="flex items-center gap-3">
            {/* Sélecteur de langue */}
            <div className="flex rounded-xl border border-slate-200 bg-slate-50 p-1">
              <button
                onClick={() => setLanguage("fr")}
                aria-pressed={language === "fr"}
                className={`rounded-lg px-3 py-2 text-sm font-semibold transition ${
                  language === "fr"
                    ? "bg-[#087F5B] text-white"
                    : "text-slate-500 hover:bg-white"
                }`}
              >
                FR
              </button>

              <button
                onClick={() => setLanguage("en")}
                aria-pressed={language === "en"}
                className={`rounded-lg px-3 py-2 text-sm font-semibold transition ${
                  language === "en"
                    ? "bg-[#087F5B] text-white"
                    : "text-slate-500 hover:bg-white"
                }`}
              >
                EN
              </button>
            </div>

            <div className="hidden items-center gap-2 rounded-xl bg-emerald-50 px-4 py-3 text-sm font-semibold text-[#087F5B] sm:flex">
              <BriefcaseBusiness size={20} />
              {professions.length} {t.availableProfessions.toLowerCase()}
            </div>
          </div>
        </div>
      </header>

      <div className="mx-auto max-w-7xl px-6 py-8">
        {/* Introduction */}
        <section className="mb-8 rounded-2xl bg-[#102A43] p-7 text-white shadow-sm">
          <div className="max-w-3xl">
            <span className="mb-3 inline-block rounded-full bg-white/10 px-3 py-1 text-xs font-semibold uppercase tracking-wider text-emerald-300">
              {t.introductionLabel}
            </span>

            <h2 className="text-2xl font-bold md:text-3xl">
              {t.introductionTitle}
            </h2>

            <p className="mt-3 text-sm leading-7 text-slate-300">
              {t.introductionDescription}
            </p>
          </div>
        </section>

        {/* Statistiques */}
        <section className="mb-6 grid gap-4 sm:grid-cols-2">
          <div className="rounded-2xl border border-slate-200 bg-white p-5 shadow-sm">
            <div className="flex items-center justify-between">
              <p className="text-sm font-medium text-slate-500">
                {t.availableProfessions}
              </p>
              <BriefcaseBusiness className="text-[#087F5B]" size={22} />
            </div>

            <p className="mt-3 text-3xl font-bold">{professions.length}</p>
          </div>

          <div className="rounded-2xl border border-slate-200 bg-white p-5 shadow-sm">
            <div className="flex items-center justify-between">
              <p className="text-sm font-medium text-slate-500">
                {t.searchResults}
              </p>
              <Search className="text-[#087F5B]" size={22} />
            </div>

            <p className="mt-3 text-3xl font-bold">
              {filteredProfessions.length}
            </p>
          </div>
        </section>

        {/* Filtres */}
        <section className="mb-6 rounded-2xl border border-slate-200 bg-white p-6 shadow-sm">
          <div className="mb-5 flex items-center gap-2">
            <Filter size={20} className="text-[#087F5B]" />
            <h3 className="font-bold">{t.filters}</h3>
          </div>

          <div className="grid gap-5 lg:grid-cols-3">
            {/* Recherche */}
            <div>
              <label className="mb-2 block text-sm font-semibold">
                {t.searchProfession}
              </label>

              <div className="relative">
                <Search
                  size={18}
                  className="absolute left-3 top-1/2 -translate-y-1/2 text-slate-400"
                />

                <input
                  type="text"
                  value={search}
                  onChange={(e) => setSearch(e.target.value)}
                  placeholder={t.searchPlaceholder}
                  className="w-full rounded-xl border border-slate-200 bg-slate-50 py-3 pl-10 pr-4 text-sm outline-none transition focus:border-[#087F5B] focus:ring-2 focus:ring-emerald-100"
                />
              </div>
            </div>

            {/* Catégorie */}
            <div>
              <label className="mb-2 block text-sm font-semibold">
                {t.category}
              </label>

              <select
                value={category}
                onChange={(e) => setCategory(e.target.value)}
                className="w-full rounded-xl border border-slate-200 bg-slate-50 px-4 py-3 text-sm outline-none focus:border-[#087F5B]"
              >
                <option value="Toutes les catégories">
                  {t.allCategories}
                </option>

                {CATEGORIES.map((item) => (
                  <option key={item} value={item}>
                    {translateCategory(item)}
                  </option>
                ))}
              </select>
            </div>

            {/* Score */}
            <div>
              <label className="mb-2 block text-sm font-semibold">
                {t.score}
              </label>

              <div className="flex items-center gap-3">
                <input
                  type="number"
                  min="0"
                  max="1"
                  step="0.05"
                  value={scoreMin}
                  onChange={(e) =>
                    setScoreMin(
                      Math.min(1, Math.max(0, Number(e.target.value)))
                    )
                  }
                  className="w-full rounded-xl border border-slate-200 bg-slate-50 px-3 py-3 text-sm outline-none focus:border-[#087F5B]"
                />

                <span className="text-slate-400">
                  {language === "fr" ? "à" : "to"}
                </span>

                <input
                  type="number"
                  min="0"
                  max="1"
                  step="0.05"
                  value={scoreMax}
                  onChange={(e) =>
                    setScoreMax(
                      Math.min(1, Math.max(0, Number(e.target.value)))
                    )
                  }
                  className="w-full rounded-xl border border-slate-200 bg-slate-50 px-3 py-3 text-sm outline-none focus:border-[#087F5B]"
                />
              </div>
            </div>
          </div>

          <button
            onClick={() => {
              setSearch("");
              setCategory("Toutes les catégories");
              setScoreMin(0);
              setScoreMax(1);
            }}
            className="mt-5 inline-flex items-center gap-2 text-sm font-semibold text-[#087F5B] hover:underline"
          >
            <RefreshCw size={15} />
            {t.reset}
          </button>
        </section>

        {/* Tableau des professions */}
        <section className="overflow-hidden rounded-2xl border border-slate-200 bg-white shadow-sm">
          <div className="flex flex-wrap items-center justify-between gap-3 border-b border-slate-100 p-5">
            <div>
              <h3 className="font-bold">{t.professionList}</h3>
              <p className="mt-1 text-xs text-slate-500">
                {t.dataDescription}
              </p>
            </div>

            <span className="rounded-lg bg-emerald-50 px-3 py-2 text-sm font-semibold text-[#087F5B]">
              {filteredProfessions.length} {t.result}
            </span>
          </div>

          {loading ? (
            <div className="flex flex-col items-center justify-center py-20">
              <Loader2
                className="mb-3 animate-spin text-[#087F5B]"
                size={32}
              />
              <p className="text-sm text-slate-500">{t.loading}</p>
            </div>
          ) : error ? (
            <div className="p-10 text-center">
              <p className="mb-4 text-sm text-red-600">{error}</p>

              <button
                onClick={loadProfessions}
                className="rounded-xl bg-[#087F5B] px-5 py-3 text-sm font-semibold text-white hover:bg-emerald-800"
              >
                {t.retry}
              </button>
            </div>
          ) : paginatedProfessions.length === 0 ? (
            <div className="py-16 text-center">
              <Search className="mx-auto mb-3 text-slate-300" size={35} />
              <p className="font-semibold">{t.noProfession}</p>
              <p className="mt-1 text-sm text-slate-500">
                {t.modifySearch}
              </p>
            </div>
          ) : (
            <>
              <div className="overflow-x-auto">
                <table className="w-full text-left text-sm">
                  <thead className="bg-slate-50 text-xs uppercase tracking-wider text-slate-500">
                    <tr>
                      <th className="px-5 py-4">{t.profession}</th>
                      <th className="px-5 py-4">{t.onetCode}</th>
                      <th className="px-5 py-4">{t.iscoCode}</th>
                      <th className="px-5 py-4">{t.oitScore}</th>
                      <th className="px-5 py-4">{t.category}</th>
                    </tr>
                  </thead>

                  <tbody className="divide-y divide-slate-100">
                    {paginatedProfessions.map((profession, index) => (
                      <tr
                        key={`${profession["O*NET-SOC Code"]}-${index}`}
                        className="transition hover:bg-slate-50"
                      >
                        <td className="px-5 py-4 font-semibold text-[#102A43]">
                          {getProfessionTitle(profession)}
                        </td>

                        <td className="px-5 py-4 text-slate-500">
                          {profession["O*NET-SOC Code"] || "—"}
                        </td>

                        <td className="px-5 py-4 text-slate-500">
                          {profession.ISCO_08_unique ||
                            profession.ISCO_08 ||
                            "—"}
                        </td>

                        <td className="px-5 py-4 font-semibold">
                          {profession.exposition_moyenne_oit !== null
                            ? Number(
                                profession.exposition_moyenne_oit
                              ).toFixed(2)
                            : "—"}
                        </td>

                        <td className="px-5 py-4">
                          <span
                            className={`inline-block whitespace-nowrap rounded-full px-3 py-1.5 text-xs font-semibold ${getCategoryStyle(
                              profession.categorie_exposition_oit
                            )}`}
                          >
                            {translateCategory(
                              profession.categorie_exposition_oit
                            )}
                          </span>
                        </td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>

              {/* Pagination */}
              <div className="flex flex-wrap items-center justify-between gap-4 border-t border-slate-100 px-5 py-4">
                <p className="text-sm text-slate-500">
                  {t.page} {currentPage} {t.of} {totalPages}
                </p>

                <div className="flex items-center gap-2">
                  <button
                    onClick={() =>
                      setCurrentPage((page) => Math.max(1, page - 1))
                    }
                    disabled={currentPage === 1}
                    aria-label="Previous page"
                    className="rounded-lg border border-slate-200 p-2 transition hover:bg-slate-50 disabled:cursor-not-allowed disabled:opacity-40"
                  >
                    <ChevronLeft size={18} />
                  </button>

                  <span className="px-2 text-sm font-semibold">
                    {currentPage}
                  </span>

                  <button
                    onClick={() =>
                      setCurrentPage((page) =>
                        Math.min(totalPages, page + 1)
                      )
                    }
                    disabled={currentPage === totalPages}
                    aria-label="Next page"
                    className="rounded-lg border border-slate-200 p-2 transition hover:bg-slate-50 disabled:cursor-not-allowed disabled:opacity-40"
                  >
                    <ChevronRight size={18} />
                  </button>
                </div>
              </div>
            </>
          )}
        </section>

        {/* Note méthodologique */}
        <section className="mt-6 rounded-xl border border-amber-200 bg-amber-50 p-5">
          <h3 className="mb-2 text-sm font-bold text-amber-900">
            {t.methodologyTitle}
          </h3>

          <p className="text-sm leading-6 text-amber-900/80">
            {t.methodology}
          </p>
        </section>

        {/* Retour à l'accueil */}
        <div className="mt-8 text-center">
          <Link
            href="/"
            className="inline-flex items-center gap-2 text-sm font-semibold text-[#087F5B] hover:underline"
          >
            <ArrowLeft size={16} />
            {t.backHome}
          </Link>
        </div>
      </div>
    </main>
  );
}
