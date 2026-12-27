"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import {
  LayoutDashboard,
  Search,
  BrainCircuit,
  BriefcaseBusiness,
  MessageSquareText,
  UserRound,
  ChartNoAxesCombined,
  GraduationCap,
} from "lucide-react";

const navigation = [
  { label: "Vue générale", href: "/", icon: LayoutDashboard },
  { label: "Diagnostic", href: "/diagnostic", icon: BrainCircuit },
  { label: "Explorateur des métiers", href: "/explorateur", icon: Search },
  { label: "Compétences & métiers", href: "/competences", icon: BrainCircuit },
  { label: "Parcours d'apprentissage", href: "/apprentissage", icon: GraduationCap },
  { label: "Simulateur IA", href: "/simulateur", icon: BriefcaseBusiness },
  { label: "Opportunités", href: "/opportunites", icon: ChartNoAxesCombined },
  { label: "Assistant intelligent", href: "/assistant", icon: MessageSquareText },
  { label: "Espace personnel", href: "/espace", icon: UserRound },
];

export default function AppNavigation() {
  const pathname = usePathname();

  return (
    <>
    <aside className="sidebar fixed inset-y-0 left-0 z-30 hidden h-screen w-[260px] flex-col overflow-y-auto border-r border-slate-200 bg-white px-5 py-7 md:flex">
      <Link href="/" className="mb-10 flex items-center gap-3">
        <div className="flex h-11 w-11 items-center justify-center rounded-2xl bg-[#102A43] text-white">
          <ChartNoAxesCombined size={23} />
        </div>

        <div>
          <p className="text-[15px] font-extrabold text-[#102A43]">
            AFRICA AI
          </p>
          <p className="text-[11px] font-semibold tracking-[2px] text-[#087F5B]">
            EMPLOYMENT
          </p>
        </div>
      </Link>

      <p className="mb-3 px-3 text-[10px] font-bold uppercase tracking-[2px] text-slate-400">
        Plateforme
      </p>

      <nav className="flex flex-col gap-2">
        {navigation.map((item) => {
          const Icon = item.icon;

          const active =
            item.href === "/"
              ? pathname === "/"
              : pathname === item.href ||
                pathname.startsWith(`${item.href}/`);

          return (
            <Link
              key={item.href}
              href={item.href}
              className={`sidebar-link ${active ? "active" : ""}`}
            >
              <Icon size={18} />
              {item.label}
            </Link>
          );
        })}
      </nav>

      <div className="mt-auto rounded-2xl bg-[#102A43] p-5 text-white">
        <p className="text-sm font-semibold">Intelligence & emploi</p>

        <p className="mt-2 text-xs leading-5 text-slate-300">
          Comprendre les transformations du marché du travail au Sénégal.
        </p>

        <p className="mt-4 text-[10px] font-medium uppercase tracking-wider text-emerald-300">
          Sénégal · Version 2
        </p>
      </div>
    </aside>
    <nav className="fixed bottom-0 left-0 right-0 z-40 grid grid-cols-5 border-t border-slate-200 bg-white px-1 py-2 md:hidden">
      {navigation.slice(0, 5).map((item) => {
        const Icon = item.icon;
        const active = item.href === "/" ? pathname === "/" : pathname === item.href || pathname.startsWith(`${item.href}/`);
        return (
          <Link key={item.href} href={item.href} className={`flex min-w-0 flex-col items-center gap-1 text-[9px] ${active ? "text-emerald-700" : "text-slate-500"}`}>
            <Icon size={17} />
            <span className="truncate">{item.label.split(" ")[0]}</span>
          </Link>
        );
      })}
    </nav>
    </>
  );
}