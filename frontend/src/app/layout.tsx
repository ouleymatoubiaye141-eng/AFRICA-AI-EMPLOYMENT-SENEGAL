import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "AFRICA AI EMPLOYMENT | Sénégal",
  description:
    "Plateforme d'analyse de l'emploi et de l'exposition des métiers à l'intelligence artificielle au Sénégal.",
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="fr">
      <body>{children}</body>
    </html>
  );
}
