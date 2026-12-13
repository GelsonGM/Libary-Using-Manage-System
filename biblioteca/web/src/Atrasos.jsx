import { useEffect, useState } from "react";
import { listarAtrasados } from "./api";

export default function Atrasos({ versao }) {
  const [atrasados, setAtrasados] = useState([]);
  const [erro, setErro] = useState("");

  useEffect(() => {
    let ativo = true;
    listarAtrasados()
      .then((dados) => {
        if (ativo) {
          setAtrasados(dados);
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

  return (
    <section>
      {erro && <p className="erro">{erro}</p>}
      {!erro && atrasados.length === 0 && (
        <p className="vazio">Não há empréstimos em atraso.</p>
      )}

      {!erro && atrasados.length > 0 && (
        <div className="rolagem">
          <table className="tabela">
            <thead>
              <tr>
                <th>#</th>
                <th>Item</th>
                <th>Leitor</th>
                <th>Previsto</th>
                <th>Dias de atraso</th>
              </tr>
            </thead>
            <tbody>
              {atrasados.map((a, i) => (
                <tr key={i}>
                  <td>
                    <span className="num">{i + 1}</span>
                  </td>
                  <td>
                    <strong>{a.titulo}</strong>
                  </td>
                  <td>{a.leitor}</td>
                  <td>{a.data_prevista}</td>
                  <td className="atrasado">{a.dias_atraso}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </section>
  );
}
