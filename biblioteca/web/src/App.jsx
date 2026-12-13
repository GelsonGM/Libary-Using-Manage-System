import {
  ArrowLeftRight,
  BookOpen,
  BookPlus,
  Clock,
  LayoutDashboard,
  Library,
  UserPlus,
} from "lucide-react";
import { useState } from "react";
import "./App.css";
import Atrasos from "./Atrasos";
import Catalogo from "./Catalogo";
import Dashboard from "./Dashboard";
import Operacoes from "./Operacoes";
import RegistarItem from "./RegistarItem";
import RegistarLeitor from "./RegistarLeitor";

const paginas = [
  { id: "dashboard", nome: "Dashboard", Icone: LayoutDashboard },
  { id: "catalogo", nome: "Catálogo", Icone: BookOpen },
  { id: "operacoes", nome: "Emprestar e devolver", Icone: ArrowLeftRight },
  { id: "atrasos", nome: "Atrasos", Icone: Clock },
  { id: "novo-item", nome: "Registar item", Icone: BookPlus },
  { id: "novo-leitor", nome: "Registar leitor", Icone: UserPlus },
];

export default function App() {
  const [pagina, setPagina] = useState("dashboard");
  // sobe sempre que algo muda, para as outras páginas voltarem a carregar
  const [versao, setVersao] = useState(0);
  const aoAlterar = () => setVersao((v) => v + 1);

  const atual = paginas.find((p) => p.id === pagina);

  return (
    <div className="app">
      <header className="topo">
        <div className="marca">
          <Library size={28} />
          <span>Biblioteca</span>
        </div>
        <span className="boas-vindas">Bem-vindo, Bibliotecário</span>
      </header>

      <div className="corpo">
        <aside className="lateral">
          <nav>
            {paginas.map(({ id, nome, Icone }) => (
              <button
                key={id}
                type="button"
                className={`menu ${pagina === id ? "activo" : ""}`}
                onClick={() => setPagina(id)}
              >
                <Icone size={18} />
                {nome}
              </button>
            ))}
          </nav>
        </aside>

        <main className="conteudo">
          <div className="cabecalho">
            <atual.Icone size={30} />
            <h1>{atual.nome}</h1>
          </div>

          {pagina === "dashboard" && <Dashboard versao={versao} />}
          {pagina === "catalogo" && <Catalogo versao={versao} />}
          {pagina === "operacoes" && (
            <Operacoes versao={versao} aoAlterar={aoAlterar} />
          )}
          {pagina === "atrasos" && <Atrasos versao={versao} />}
          {pagina === "novo-item" && <RegistarItem aoAlterar={aoAlterar} />}
          {pagina === "novo-leitor" && <RegistarLeitor aoAlterar={aoAlterar} />}
        </main>
      </div>
    </div>
  );
}