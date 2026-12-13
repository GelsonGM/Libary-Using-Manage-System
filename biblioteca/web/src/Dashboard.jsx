import { ArrowLeftRight, BookOpen, Library, Users } from "lucide-react";
import { useEffect, useState } from "react";
import { listarEmprestimosAbertos, listarItens, listarLeitores } from "./api";

export default function Dashboard({ versao }) {
  const [itens, setItens] = useState([]);
  const [leitores, setLeitores] = useState([]);
  const [emprestimos, setEmprestimos] = useState([]);
  const [erro, setErro] = useState("");

  useEffect(() => {
    let ativo = true;
    Promise.all([listarItens(), listarLeitores(), listarEmprestimosAbertos()])
      .then(([i, l, e]) => {
        if (ativo) {
          setItens(i);
          setLeitores(l);
          setEmprestimos(e);
          setErro("");
        }
      })
      .catch((e) => {
        if (ativo) setErro(e.message);
      });
    return () => {
      ativo = false;
    };
  }, [versao]);

  const emprestados = itens.filter((i) => !i.disponivel).length;

  const cartoes = [
    {
      nome: "Total de itens",
      valor: itens.length,
      classe: "c-total",
      Icone: Library,
    },
    {
      nome: "Emprestados",
      valor: emprestados,
      classe: "c-emprestados",
      Icone: ArrowLeftRight,
    },
    {
      nome: "Disponíveis",
      valor: itens.length - emprestados,
      classe: "c-disponiveis",
      Icone: BookOpen,
    },
    {
      nome: "Leitores",
      valor: leitores.length,
      classe: "c-leitores",
      Icone: Users,
    },
  ];

  if (erro) return <p className="erro">{erro}</p>;

  return (
    <>
      <div className="cartoes">
        {cartoes.map(({ nome, valor, classe, Icone }) => (
          <div key={nome} className={`cartao-stat ${classe}`}>
            <span className="nome">{nome}</span>
            <span className="valor">{valor}</span>
            <Icone size={42} />
          </div>
        ))}
      </div>

      <h2 className="titulo-seccao">Empréstimos actuais</h2>

      {emprestimos.length === 0 ? (
        <p className="vazio">Não há empréstimos em aberto.</p>
      ) : (
        <div className="rolagem">
          <table className="tabela">
            <thead>
              <tr>
                <th>#</th>
                <th>Título</th>
                <th>Tipo</th>
                <th>Leitor</th>
                <th>Emprestado em</th>
                <th>Devolver até</th>
              </tr>
            </thead>
            <tbody>
              {emprestimos.map((e, i) => (
                <tr key={i}>
                  <td>
                    <span className="num">{i + 1}</span>
                  </td>
                  <td>
                    <strong>{e.titulo}</strong>
                  </td>
                  <td>
                    <span className={`selo tipo-${e.tipo.toLowerCase()}`}>
                      {e.tipo}
                    </span>
                  </td>
                  <td>{e.leitor}</td>
                  <td>{e.data_emprestimo}</td>
                  <td className={e.em_atraso ? "atrasado" : ""}>
                    {e.data_prevista}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </>
  );
}
