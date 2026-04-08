export const metadata = {
  title: "AgentOps Dashboard",
  description: "AI workflow monitoring dashboard",
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body style={{ fontFamily: "Inter, Arial, sans-serif", margin: 0, background: "#0b1020", color: "#e5e7eb" }}>
        {children}
      </body>
    </html>
  );
}
